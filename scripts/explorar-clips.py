#!/usr/bin/env python3
"""Prepara un índice privado y fotogramas de orientación para revisar una carpeta."""
import argparse
import json
import math
import os
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path


VIDEO = {'.mp4', '.mov', '.m4v', '.mkv', '.webm', '.avi', '.mts', '.m2ts',
         '.mpg', '.mpeg', '.3gp', '.mxf', '.ts', '.insv'}
AUDIO = {'.wav', '.m4a', '.aac', '.mp3', '.flac', '.ogg', '.aiff', '.opus'}
PHOTO = {'.jpg', '.jpeg', '.png', '.webp', '.heic', '.heif', '.avif', '.tiff'}


def probe(path):
    result = subprocess.run([
        'ffprobe', '-v', 'error', '-show_entries',
        'format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,color_transfer',
        '-of', 'json', str(path)
    ], capture_output=True, check=True, timeout=60)
    data = json.loads(result.stdout)
    duration = float(data.get('format', {}).get('duration', 0))
    return data.get('streams', []), duration if math.isfinite(duration) and duration > 0 else None


def sample_frames(path, duration, output, count):
    frames = []
    for index in range(count):
        seconds = round(duration * (index + 0.5) / count, 6)
        image = output / f'{index + 1}.jpg'
        frame = {'requested_seconds': seconds}
        try:
            subprocess.run([
                'ffmpeg', '-nostdin', '-v', 'error', '-ss', str(seconds), '-i', str(path),
                '-map', '0:V:0', '-frames:v', '1', '-an', '-vf',
                'scale=480:480:force_original_aspect_ratio=decrease', '-update', '1', str(image)
            ], capture_output=True, check=True, timeout=60)
            if image.is_file() and image.stat().st_size:
                frame['image'] = image.relative_to(output.parent).as_posix()
            else:
                frame['error'] = 'Sin imagen en el instante solicitado'
        except (OSError, subprocess.SubprocessError) as error:
            frame['error'] = type(error).__name__
        frames.append(frame)
    return frames


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--muestras', type=int, default=5,
                        help='Fotogramas por video. Usar 0 para inventariar únicamente.')
    args = parser.parse_args()
    root = args.folder.expanduser().resolve()
    if not root.is_dir() or args.muestras < 0:
        parser.error('Indica una carpeta accesible y un número de muestras mayor o igual a cero.')

    available = {name: bool(shutil.which(name)) for name in ('ffprobe', 'ffmpeg')}
    report = {'status': 'borrador', 'created_at': datetime.now(timezone.utc).isoformat(),
              'available': available, 'media': [], 'skipped': [], 'errors': []}
    output = Path(tempfile.mkdtemp(prefix='al-destino-'))

    def record_error(error):
        report['errors'].append({'path': os.path.relpath(error.filename, root), 'error': str(error)})

    for directory, folders, files in os.walk(root, onerror=record_error):
        current = Path(directory)
        folders[:] = sorted(name for name in folders if current / name != output)
        for name in sorted(files):
            path = current / name
            relative = path.relative_to(root).as_posix()
            suffix = path.suffix.lower()
            if path.is_symlink() or suffix not in VIDEO | AUDIO | PHOTO:
                report['skipped'].append(relative)
                continue
            kind = 'video' if suffix in VIDEO else 'audio' if suffix in AUDIO else 'image'
            item = {'path_reference': relative, 'kind': kind}
            report['media'].append(item)
            try:
                item['size_bytes'] = path.stat().st_size
                if not available['ffprobe']:
                    item['pending'] = 'Metadata y muestras pendientes por falta de ffprobe'
                    continue
                streams, duration = probe(path)
                item.update(streams=streams, duration_seconds=duration)
                if kind == 'video' and args.muestras:
                    if not duration or not available['ffmpeg']:
                        item['pending'] = 'Comprobar duración y disponibilidad de FFmpeg'
                        continue
                    target = output / str(len(report['media']))
                    target.mkdir()
                    item['frames'] = sample_frames(path, duration, target, args.muestras)
            except (OSError, subprocess.SubprocessError, ValueError) as error:
                item['error'] = type(error).__name__

    index = output / 'inventario.local.json'
    index.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(index)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Localiza tramos del mismo original usados en varios planes de un episodio."""

import argparse
import json
import math
from collections import defaultdict
from itertools import combinations
from pathlib import Path


def read_plan(path):
    plan = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(plan, dict) or not isinstance(plan.get("episode_id"), str) or not plan["episode_id"]:
        raise ValueError(f"{path.name} requiere episode_id")
    selections = {}
    for item in plan["selections"]:
        key = item["id"]
        if not key or key in selections:
            raise ValueError(f"{path.name} contiene un ID de selección vacío o repetido")
        selections[key] = item

    timeline = plan.get("timeline") or []
    if timeline:
        used = list(dict.fromkeys(clip["selection_id"] for clip in timeline))
    else:
        used = list(selections)
    if not used:
        raise ValueError(f"{path.name} aún carece de selecciones comparables")

    intervals = defaultdict(list)
    for key in used:
        if key not in selections:
            raise ValueError(f"{path.name} hace referencia a una selección ausente ({key})")
        item = selections[key]
        start = item["source_in_seconds"]
        end = item["source_out_seconds"]
        if not all(type(t) in (int, float) and math.isfinite(t) for t in (start, end)):
            raise ValueError(f"{path.name} requiere tiempos de origen numéricos en {key}")
        if not isinstance(item["media_id"], str) or not item["media_id"] or not 0 <= start < end:
            raise ValueError(f"{path.name} requiere un medio y un intervalo válido en {key}")
        intervals[item["media_id"]].append((start, end, key))
    return plan["episode_id"], intervals, "timeline" if timeline else "selecciones candidatas"


def compare(paths):
    plans = {path: read_plan(path) for path in paths}
    if len({episode for episode, _, _ in plans.values()}) != 1:
        raise ValueError("Usa planes del mismo episodio con el mismo inventario de medios")
    for index, (path, (_, _, scope)) in enumerate(plans.items(), start=1):
        print(f"Plan {index} · {path.name} · {scope}")
    matches = 0
    intervals = [by_media for _, by_media, _ in plans.values()]
    for (i, first), (j, second) in combinations(enumerate(intervals, start=1), 2):
        for media in sorted(first.keys() & second.keys()):
            for start_a, end_a, id_a in first[media]:
                for start_b, end_b, id_b in second[media]:
                    start, end = max(start_a, start_b), min(end_a, end_b)
                    if start < end:
                        matches += 1
                        print(f"{media} · {start}–{end} s · plan {i} ({id_a}) y plan {j} ({id_b})")
    print(f"{matches} coincidencias de intervalos de origen para revisar.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("planes", type=Path, nargs="+")
    args = parser.parse_args()
    try:
        paths = [path.resolve() for path in args.planes]
        if len(paths) < 2 or len(set(paths)) != len(paths):
            parser.error("Indica dos o más planes distintos")
        compare(paths)
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.error(f"Revisa los planes de entrada. {error}")

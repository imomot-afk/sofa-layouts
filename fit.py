"""Проверка внешнего габарита. Python 3, без зависимостей."""
import csv
from argparse import ArgumentParser
from pathlib import Path
from math import isfinite

def fit(width, depth, min_width=0):
    with Path(__file__).with_name("plans.csv").open(encoding="utf-8") as f:
        for p in csv.DictReader(f):
            x = width - int(p["width_cm"])
            y = depth - int(p["depth_cm"])
            if x >= 0 and y >= 0 and int(p["width_cm"]) >= min_width:
                yield p, x, y

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("width", type=float, help="Доступная длина вдоль стены в см")
    parser.add_argument("depth", type=float, help="Доступный вылет в комнату в см")
    parser.add_argument("--min-width", default=0, type=float, help="Минимальная ширина в см, включая границу")
    args = parser.parse_args()
    if not isfinite(args.min_width) or args.min_width < 0:
        parser.error("Минимальная ширина должна быть неотрицательным числом.")
    if not all(isfinite(x) and x > 0 for x in (args.width, args.depth)):
        parser.error("Нужны два положительных числа в сантиметрах.")
    matches = list(fit(args.width, args.depth, args.min_width))
    for p, x, y in matches:
        print(f"{p['model']} · {p['configuration']} · {p['width_cm']} × {p['depth_cm']} см. Остаток по ширине {x:g} см, по глубине {y:g} см.")
    print(f"По габариту подходит {len(matches)}. Проверьте двери, проходы и занос отдельно.")

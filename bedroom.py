"""Проверка размеров прямого изголовья и высоты матраса. Ввод в мм."""
import argparse

def measure(wall, head, frame, side, mattress, recess):
    if any(type(x) is not int or x <= 0 for x in (wall,head,frame,side,mattress)):
        raise ValueError("Размеры должны быть положительными целыми числами")
    if type(recess) is not int or not 0 <= recess < min(side,mattress):
        raise ValueError("Проверьте заглубление матраса")
    return (wall-head, (head-frame)/2, side-recess, side-recess+mattress)

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("wall","head","frame","side","mattress","recess"):
        parser.add_argument(key,type=int)
    try:
        values=measure(**vars(parser.parse_args()))
    except ValueError as exc:
        parser.error(str(exc))
    for label,v in zip(("Остаток по стене", "Выступ с каждой стороны при центровке",
                         "Уровень опоры от пола", "Верх матраса от пола"),values):
        print(f"{label} {v:g} мм")
    if values[0] < 0:
        print("Изголовье шире проёма")

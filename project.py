"""Проверка размеров по проекту мебели. Все размеры в миллиметрах."""
from argparse import ArgumentParser

def measure(kind, values):
    if len(values) != 2 or any(x<=0 for x in values):
        raise ValueError("Нужны два положительных размера в мм")
    a,b=values
    if kind=='bed':
        if a<=b:
            raise ValueError('Уровень верха должен быть выше толщины матраса')
        return 'Уровень опоры от пола',a-b
    if kind=='wall':
        return 'Сумма МДФ и ППУ без крепежа и ткани',a+b
    if kind=='room':
        return 'Остаток до препятствия, отрицательное значение означает пересечение',a-b
    raise ValueError('Выберите bed, wall или room')

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('kind',choices=['bed','wall','room'])
    p.add_argument('mm',type=int,nargs=2)
    a=p.parse_args()
    try:
        label,value=measure(a.kind,a.mm)
    except ValueError as exc:
        p.error(str(exc))
    print(label,value,'мм')

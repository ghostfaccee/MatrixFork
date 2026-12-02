import numpy as np


def input_size() -> tuple[int, int]:
    rows = int(input('Введите число строк: '))
    cols = int(input('Введите число столбцов: '))
    if rows <= 0 or cols <= 0:
        print('Размеры должны быть больше нуля!')
        return 0, 0
    print(f'Размер сохранен: {rows}x{cols}')
    return rows, cols


def create_matrix(rows: int, cols: int) -> np.ndarray | None:
    if rows == 0 or cols == 0:
        print('Сначала задайте размер массива в пункте 1!')
        return None

    print('\nСпособы создания:')
    print('1 - Вручную')
    print('2 - Автоматически (от 0 до 100)')
    print('3 - Назад')
    choice = input('Выберите вариант: ')

    if choice == '1':
        matrix = []
        for i in range(rows):
            row = []
            for j in range(cols):
                value = int(input(f'Введите элемент [{i}][{j}]: '))
                row.append(value)
            matrix.append(row)
        print('Массив успешно создан вручную.')
        return np.array(matrix)

    if choice == '2':
        print('Массив создан автоматически.')
        return np.random.randint(0, 101, size=(rows, cols))

    if choice != '3':
        print('Неверный выбор!')
    return None


def view_matrix(arr: list) -> None:
    print('Ваш массив:')
    print(arr)


def prod_below_diag(arr: list) -> None:
    rows, cols = arr.shape
    prod = 1
    has_elements = False
    for i in range(rows):
        for j in range(cols):
            if i > j:
                prod *= arr[i][j]
                has_elements = True
    if has_elements:
        print(f'Произведение ниже диагонали: {prod}')
    else:
        print('Нет элементов ниже диагонали')


def rows_with_10(arr: list) -> None:
    rows = arr.shape[0]
    lines = []
    for i in range(rows):
        if 10 in arr[i]:
            lines.append(i + 1)
    if lines:
        print(f'Номера строк, где есть число 10: {lines}')
    else:
        print('Числа 10 нет ни в одной строке.')


def swap_first_last(arr: list) -> None:
    rows = arr.shape[0]
    if rows < 2:
        print('Невозможно поменять строки (меньше 2 строк).')
    else:
        arr[[0, -1]] = arr[[-1, 0]]
        print('Первая и последняя строки успешно поменяны местами!')
        print(arr)


def max_sum_row(arr: list) -> None:
    rows = arr.shape[0]
    sums = []
    for i in range(rows):
        sums.append(sum(arr[i]))
    max_val = max(sums)
    max_idx = sums.index(max_val)
    print(f'Строка с наибольшей суммой: №{max_idx + 1} (Сумма: {max_val})')


def min_of_max(arr: list) -> None:
    rows, cols = arr.shape
    row_maxes = []
    for i in range(rows):
        row_maxes.append(max(arr[i]))
    min_value = min(row_maxes)
    print(f'Минимальный среди максимальных элементов строк: {min_value}')
    for i in range(rows):
        for j in range(cols):
            if arr[i][j] == min_value:
                print(f'Найдено на позиции: строка {i + 1}, столбец {j + 1}')


func = [
    prod_below_diag,
    rows_with_10,
    swap_first_last,
    max_sum_row,
    min_of_max,
]


def function_menu(arr: list) -> None:
    while True:
        print('\nФункции:')
        print('1. Произведение ниже главной диагонали ')
        print('2. Строки, где есть элемент 10 ')
        print('3. Поменять первую и последнюю строки ')
        print('4. Строка с максимальной суммой ')
        print('5. Мин среди макс по строкам ')
        print('6. Назад. В главное меню')
        choice = int(input('Пункт: '))
        if choice == 6:
            break
        func[choice - 6](arr)


def main() -> None:
    rows = 0
    cols = 0

    while True:
        print('\n--- ГЛАВНОЕ МЕНЮ ---')
        print('1. Ввод размера массива')
        print('2. Создание массива')
        print('3. Просмотр созданного массива')
        print('4. Выполнение функций')
        print('5. Выход')

        choice = input('Выберите пункт: ').strip()

        if choice == '1':
            rows, cols = input_size()
        elif choice == '2':
            new_arr = create_matrix(rows, cols)
            if new_arr is not None:
                arr = new_arr
        elif choice == '3':
            view_matrix(arr)
        elif choice == '4':
            function_menu(arr)
        elif choice == '5':
            print('Выход из программы...')
            break
        else:
            print('Неверный пункт!')


if __name__ == '__main__':
    main()

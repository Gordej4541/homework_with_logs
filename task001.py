from loguru import logger

logger.add("log.log")

def bubble(data):
    logger.info(f"Пользователь ввел массив: {data}")
    N = len(data)
    logger.info(f"Найдена длина массива: {N}")

    if N == 1:
        logger.error("Пользователь отправил массив с одним значением")
    logger.info("Начинается сортировка")
    c = 0

    for i in range(0, N-1):
        for j in range(0, N - 1 -i):
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]
                c += 1
                logger.info(f"{data[j+1]} по индексу {j} -> {data[j]} по индексу {j+1}")

    logger.success(f"Массив отсортирован -> {data}")
    logger.info(f"Было сделано {c} действий")
    return data

data = list(map(int, input("Введите массив чисел через пробел -> ").split()))
print(bubble(data))
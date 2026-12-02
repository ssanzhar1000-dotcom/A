def max_subarray(arr):
    # Инициализируем переменные первым элементом массива
    max_sum = arr[0]
    current_sum = arr[0]

    # Индексы для отслеживания границ
    start = 0
    end = 0
    temp_start = 0  # Временный индекс начала текущего подмассива

    # Проходим по массиву один раз, начиная со второго элемента (индекс 1)
    for i in range(1, len(arr)):
        # Если текущая сумма ушла в минус, выгоднее начать новый подмассив с arr[i]
        if current_sum < 0:
            current_sum = arr[i]
            temp_start = i
        else:
            current_sum += arr[i]

        # Если нашли новую максимальную сумму, обновляем рекорд и фиксируем индексы
        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i

    return max_sum, arr[start:end + 1], start, end


# Проверка на примере из задания
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
total_sum, subarray, start_idx, end_idx = max_subarray(nums)

print(f"Максимальная сумма: {total_sum}")
print(f"Подмассив: {subarray}")
print(f"Индексы: с {start_idx} по {end_idx}")

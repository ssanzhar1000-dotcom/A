def max_subarray(arr):
    try:
        # Проверяем, что передан список или кортеж
        if not isinstance(arr, (list, tuple)):
            raise TypeError("Ожидался список или кортеж чисел.")
        
        # Проверяем, что массив не пустой
        if not arr:
            raise ValueError("Передан пустой массив.")
            
        # Проверяем, что все элементы являются числами (int или float, но не bool)
        if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in arr):
            raise TypeError("Все элементы массива должны быть числами.")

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

    except (TypeError, ValueError) as e:
        print(f"Ошибка входных данных: {e}")
        return None
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")
        return None


# Проверка на примере из задания
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
result = max_subarray(nums)

# Распаковываем результат только если функция отработала без ошибок
if result is not None:
    total_sum, subarray, start_idx, end_idx = result
    print(f"Максимальная сумма: {total_sum}")
    print(f"Подмассив: {subarray}")
    print(f"Индексы: с {start_idx} по {end_idx}")

# Примеры срабатывания обработчика исключений:
max_subarray([])                # Ошибка: Передан пустой массив.
max_subarray([-2, "текст", 4])  # Ошибка: Все элементы массива должны быть числами.
max_subarray(12345)             # Ошибка: Ожидался список или кортеж чисел.

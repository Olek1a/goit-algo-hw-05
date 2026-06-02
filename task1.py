def caching_fibonacci():
    # Створюємо порожній словник для кешу.
    # Завдяки замиканню, внутрішня функція fibonacci буде мати доступ до нього
    # навіть після завершення роботи caching_fibonacci.
    cache = {}

    def fibonacci(n):
        # Базові випадки за визначенням послідовності Фібоначчі згідно з умовою
        if n <= 0:
            return 0
        if n == 1:
            return 1
        
        # Перевірка: чи є результат уже в кеші?
        if n in cache:
            return cache[n]
        
        # Якщо в кеші немає, рахуємо рекурсивно і зберігаємо
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    # Повертаємо внутрішню функцію як інструмент
    return fibonacci

# Приклад використання
fib = caching_fibonacci()

print(fib(10))  # Виведе 55
print(fib(15))  # Виведе 610
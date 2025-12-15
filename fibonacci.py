def fibonacci(n):
    if not isinstance(n, int):
        raise TypeError("Індекс n повинен бути цілим числом.")
        
    if n < 0:
        raise ValueError("Індекс n не може бути від'ємним.")
    
    if n == 0:
        return 0
    if n == 1:
        return 1
        
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
        
    return b

def main():
    try:
        n_input = input("Введіть індекс n для обчислення числа Фібоначчі (F_n): ")
        
        try:
            n = int(n_input)
        except ValueError:
            print("Помилка: Введене значення не є цілим числом.")
            return

        result = fibonacci(n)
        print(f"F_{n} = {result}")

    except ValueError as e:
        print(f"Помилка даних: {e}")
    except TypeError as e:
        print(f"Помилка типу: {e}")
    except Exception as e:
        print(f"Непередбачена помилка: {e}")

if __name__ == "__main__":
    main()
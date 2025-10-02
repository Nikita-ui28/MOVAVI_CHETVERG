##def uppercase_decorator(func):
##    def wrapper(*args, **kwargs):
##        result = func(*args, **kwargs)
##        if isinstance(result, str):
##            return result.upper()
##        else:
##            return resuld
##    return(funk)


##def log_function_call(func):
##    def wrapper(*args, **kwargs):
##        print(func.__name__, )
##        print(*args, **kwargs)
##        return func(*args, **kwargs)
##    return wrapper


##def check_zero_division(func):
##    def wrapper(a, b):
##        if b == 0:
##            return "Деление на ноль невозможно"
##        return func(a, b)
##    return wrapper


def save_result(func):
    def wrapper(a, b, operation='+'):
        result = func(a, b, operation)
        with open('calculator_results.txt', 'a', encoding='utf-8') as file:
            file.write(f"{a} {operation} {b} = {result}\n")
        return result
    return wrapper
@save_result
def calculate(a, b, operation='+'):
    """
        Получает на вход два числа и операцию.
        Возвращает результат указанной операции с передаными числами.
    """
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    elif operation == '/':
        if b == 0:
            return "ОШИБКА: Деление на ноль."
        return a / b
    elif operation == '**':
        return a ** b
    else:
        print('Указанная операция не распознана.')
        return None
calculate(1,2)
calculate(2,2,"-")
calculate(3,2,"**")

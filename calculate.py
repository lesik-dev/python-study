def calculate(a:float, b:float, operation:str) -> float:
    try:
        if operation == "+":
            return a + b
        elif operation == "-":
            return a - b
        elif operation == "*":
            return a * b
        elif operation == "/":
            return a / b
        elif operation == "%":
            return a % b
        else:
            return "Неправильна операція"
        
    except ZeroDivisionError:
        return "На нуль ділити не можна!"
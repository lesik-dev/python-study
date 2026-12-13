from calculate import calculate

print("0(стоп) -- закінчує програму")
while True:
    try:
        a = float(input("Введи перше число: "))
        if a == 0:
            break
        op = input("Введи операцію(+ - * /): ").strip()
        if op not in ("+","-","*","/"):
            print("Помилка вибору операції!")
            continue
        b = float(input("Введи друге число: "))
        
        print("=" * 15, "Результат", "=" * 15)
        print(calculate(a, b, op))
        print("\n\n")
    
    except ValueError:
        print("Помилка вводу!")
        continue

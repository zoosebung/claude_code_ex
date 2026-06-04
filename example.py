def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a / b

def calculator():
    print("=== 계산기 ===")
    print("1. 더하기")
    print("2. 빼기")
    print("3. 곱하기")
    print("4. 나누기")
    print("0. 종료")

    while True:
        choice = input("\n연산을 선택하세요: ")

        if choice == "0":
            print("종료합니다.")
            break

        if choice not in ("1", "2", "3", "4"):
            print("올바른 번호를 선택하세요.")
            continue

        a = float(input("첫 번째 숫자: "))
        b = float(input("두 번째 숫자: "))

        if choice == "1":
            print(f"결과: {a} + {b} = {add(a, b)}")
        elif choice == "2":
            print(f"결과: {a} - {b} = {subtract(a, b)}")
        elif choice == "3":
            print(f"결과: {a} * {b} = {multiply(a, b)}")
        elif choice == "4":
            try:
                print(f"결과: {a} / {b} = {divide(a, b)}")
            except ValueError as e:
                print(f"오류: {e}")

if __name__ == "__main__":
    calculator()

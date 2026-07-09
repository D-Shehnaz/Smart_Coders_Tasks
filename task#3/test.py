from Calculator import add, divide, square_root

print(add(10, 20))

try:
    print(divide(10, 0))
except Exception as e:
    print(e)

try:
    print(square_root(-9))
except Exception as e:
    print(e)
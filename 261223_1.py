num = int(input("3자리 2진수 입력: "))
a = num//100
b = num//10%10
c = num%10
result = a*(2**2) + b*(2**1) + c*(2**0)
print("10진수 변환: ", result)

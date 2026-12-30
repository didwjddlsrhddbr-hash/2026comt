import random

age = int(input())

if age >= 16:
    print('야간 대여 가능')
    print(random.choice(['앞(당첨, 대여료 무료)', '뒤(꽝, 대여료 1000원)']))
    
if age <= 9:
    print('야간 대여 불가')
    
if 9 < age < 16:
    isP = input('보호자 동반 여부 o/x')
    if isP == 'o':
        print('야간 대여 가능')
    
    else:
        print('야간 대여 불가')

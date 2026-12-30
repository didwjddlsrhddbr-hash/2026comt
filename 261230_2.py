import random

coin = int(input('시작하려면 500원을 투입하세요.'))

while coin != 500:
    coin = int(input('시작하려면 500원을 투입하세요.'))
    
hit = 0
homerun = 0

for i in range(1,6):
    
    p = random.randint(1,9)
    s = int(input(f'{i}회 스윙 위치(1~9)를 입력하세요.'))
    
    while s < 1 or s > 9:
        s = int(input(f'{i}회 스윙 위치(1~9)를 입력하세요.'))
        
    if p == s:
        a = '홈런'
        homerun = homerun + 1
        
    elif p-s==1 or p-s==-1:
        a = '안타'
        hit = hit + 1
        
    else:
        a = '헛스윙'
        
    print(f'투구 위치는 {p}이고 스윙 위치는 {s}이다. {a}이다.')
    
print(f'게임 종료 안타 개수는 {hit}개이고 홈런 개수는 {homerun}개이다.')

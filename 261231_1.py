# on_time 정시 제출 여부 True/False
# late_min 늦었으면 몇 분인지(정수) 정시 제출이면 0 입력
# has_comment 주석을 통한 본인 생각 작성 여부(True/False)
# penalty 감점

# 평가 기준
# 기본 점수 10점
# 지각 제출 -1점
# 30분 이상 지각 시 추가 -1점
# 주석을 통한 본인 생각 미작성 -2점
# penalty만큼 감점

def sumbit_assignment(on_time, late_min, has_comment, penalty):
    a = 0
    b = 0
    c = 0
    
    if on_time == False:
        a = -1
    
    if late_min >= 30:
        b = -1
        
    if has_comment == False:
        c = -2
        
    result = 10 - penalty + a + b + c
    
    if result >= 8:
        return 'A'
        
    if 6 <= result < 8:
        return 'B'
        
    if 4 <= result < 6:
        return 'C'
        
    if 2 <= result < 4:
        return 'D'
        
    if result < 2:
        return 'F'
        
print(sumbit_assignment(True, 0, True, 2))

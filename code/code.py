# 1. 변수와 자료형
system_no = "A1001"  # str: 시스템에 등록된 번호
ai_no = input("AI가 판독한 번호: ")  # str: 입력받은 판독 번호
confidence = float(input("판독 신뢰도(%): "))  # float: 판독 신뢰도

# 2. 두 번호 비교 및 f-string 출력
is_match = ai_no == system_no  # bool: True 또는 False
print(f"번호 일치 여부: {is_match}")

# 3. 조건문과 논리 연산자
if is_match and confidence >= 95:
    print("정상 → 다음 공정으로 이동")
else:
    print("확인 필요 → 작업자 호출")
import random

def up_down_game():
    print("🎮 1부터 100 사이의 Up Down 게임을 시작합니다!")
    print("총 5번의 기회가 주어집니다. 파이팅!\n")

    # 1. 1부터 100 사이의 랜덤한 숫자 생성
    answer = random.randint(1, 100)
    max_attempts = 5

    # 2. 5번의 기회 동안 반복
    for attempt in range(1, max_attempts + 1):
        try:
            # 사용자에게 숫자 입력 받기
            guess = int(input(f"[{attempt}/{max_attempts}] 숫자를 입력하세요: "))
            
            # 3. 정답 확인 및 Up/Down 힌트 제공
            if guess == answer:
                print(f"🎉 정답입니다! {attempt}번 만에 맞히셨네요. 축하합니다!")
                return  # 정답을 맞히면 함수(게임) 종료
            
            elif guess < answer:
                print("🔺 UP! 더 큰 숫자입니다.\n")
            
            else:
                print("🔻 DOWN! 더 작은 숫자입니다.\n")
                
        except ValueError:
            # 숫자가 아닌 문자를 입력했을 때의 예외 처리
            print("⚠️ 잘못된 입력입니다. 숫자로만 입력해 주세요.\n")

    # 4. 5번의 반복이 모두 끝났음에도 함수가 종료되지 않았다면 실패한 것
    print(f"💀 아쉽습니다. 5번의 기회를 모두 사용하셨습니다.")
    print(f"정답은 {answer}였습니다. 다음에 다시 도전해 보세요!")

# 게임 실행
if __name__ == "__main__":
    up_down_game()
import datetime
import webbrowser

MEMO_FILE = "memo.txt"

def show_menu():
    print("\n=== JARVIS Mini ===")
    print("1. 인사")
    print("2. 현재 시간")
    print("3. 메모 저장")
    print("4. 메모 보기")
    print("5. 계산기")
    print("6. 웹 검색")
    print("7. 종료")

def greeting():
    print("안녕하세요. 무엇을 도와드릴까요?")

def show_time():
    now = datetime.datetime.now()
    print("현재 시간:", now.strftime("%Y-%m-%d %H:%M:%S"))

def save_memo():
    memo = input("저장할 메모를 입력하세요: ")
    with open(MEMO_FILE, "a", encoding="utf-8") as file:
        file.write(memo + "\n")
    print("메모가 저장되었습니다.")

def read_memo():
    try:
        with open(MEMO_FILE, "r", encoding="utf-8") as file:
            memos = file.readlines()
        if len(memos) == 0:
            print("저장된 메모가 없습니다.")
        else:
            print("\n저장된 메모")
            for i, memo in enumerate(memos, 1):
                print(f"{i}. {memo.strip()}")
    except FileNotFoundError:
        print("저장된 메모가 없습니다.")

def calculator():
    expression = input("계산식을 입력하세요: ")
    try:
        result = eval(expression)
        print("결과:", result)
    except:
        print("계산식을 다시 확인하세요.")

def web_search():
    keyword = input("검색어를 입력하세요: ")
    url = "https://www.google.com/search?q=" + keyword
    webbrowser.open(url)
    print("웹 검색을 실행했습니다.")

def run_jarvis():
    while True:
        show_menu()
        choice = input("메뉴 선택 >> ")

        if choice == "1":
            greeting()
        elif choice == "2":
            show_time()
        elif choice == "3":
            save_memo()
        elif choice == "4":
            read_memo()
        elif choice == "5":
            calculator()
        elif choice == "6":
            web_search()
        elif choice == "7":
            print("JARVIS Mini를 종료합니다.")
            break
        else:
            print("다시 입력하세요.")

run_jarvis()
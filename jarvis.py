import datetime
import webbrowser
import os
import time
import ast
import operator

MEMO_FILE = "memo.txt"
TODO_FILE = "todo.txt"
LOG_FILE = "log.txt"

allowed_operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.Mod: operator.mod
}

def print_intro():
    print("=" * 45)
    print("JARVIS Mini v3")
    print("Python 기반 개인 AI Assistant")
    print("=" * 45)
    print("도움말이 필요하면 '도움말'을 입력하세요.")

def save_log(command):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{now}] {command}\n")

def show_help():
    print("\n사용 가능한 명령어")
    print("- 안녕 / 인사")
    print("- 시간 / 날짜")
    print("- 메모 저장 / 메모 보기 / 메모 삭제")
    print("- 할일 추가 / 할일 보기 / 할일 완료")
    print("- 구글 검색 / 유튜브 검색 / 네이버 검색")
    print("- 계산")
    print("- 타이머")
    print("- 기록 보기")
    print("- 파일 목록")
    print("- 폴더 열기")
    print("- 종료")

def greeting():
    print("안녕하세요. 무엇을 도와드릴까요?")

def show_time():
    now = datetime.datetime.now()
    print("현재 시간은", now.strftime("%H시 %M분 %S초"), "입니다.")

def show_date():
    today = datetime.datetime.now()
    print("오늘 날짜는", today.strftime("%Y년 %m월 %d일"), "입니다.")

def save_memo():
    memo = input("저장할 메모를 입력하세요: ")
    if memo.strip() == "":
        print("빈 메모는 저장하지 않습니다.")
        return
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(MEMO_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{now}] {memo}\n")
    print("메모가 저장되었습니다.")

def read_memo():
    if not os.path.exists(MEMO_FILE):
        print("저장된 메모가 없습니다.")
        return
    with open(MEMO_FILE, "r", encoding="utf-8") as file:
        memos = file.readlines()
    if len(memos) == 0:
        print("저장된 메모가 없습니다.")
        return
    print("\n저장된 메모")
    for i, memo in enumerate(memos, 1):
        print(f"{i}. {memo.strip()}")

def delete_memo():
    if not os.path.exists(MEMO_FILE):
        print("삭제할 메모가 없습니다.")
        return
    with open(MEMO_FILE, "r", encoding="utf-8") as file:
        memos = file.readlines()
    if len(memos) == 0:
        print("삭제할 메모가 없습니다.")
        return
    read_memo()
    try:
        index = int(input("삭제할 메모 번호를 입력하세요: "))
        if index < 1 or index > len(memos):
            print("잘못된 번호입니다.")
            return
        deleted = memos.pop(index - 1)
        with open(MEMO_FILE, "w", encoding="utf-8") as file:
            file.writelines(memos)
        print("삭제된 메모:", deleted.strip())
    except ValueError:
        print("숫자를 입력하세요.")

def add_todo():
    todo = input("추가할 할 일을 입력하세요: ")
    if todo.strip() == "":
        print("빈 할 일은 추가하지 않습니다.")
        return
    with open(TODO_FILE, "a", encoding="utf-8") as file:
        file.write("[ ] " + todo + "\n")
    print("할 일이 추가되었습니다.")

def show_todo():
    if not os.path.exists(TODO_FILE):
        print("저장된 할 일이 없습니다.")
        return
    with open(TODO_FILE, "r", encoding="utf-8") as file:
        todos = file.readlines()
    if len(todos) == 0:
        print("저장된 할 일이 없습니다.")
        return
    print("\n할 일 목록")
    for i, todo in enumerate(todos, 1):
        print(f"{i}. {todo.strip()}")

def complete_todo():
    if not os.path.exists(TODO_FILE):
        print("완료 처리할 할 일이 없습니다.")
        return
    with open(TODO_FILE, "r", encoding="utf-8") as file:
        todos = file.readlines()
    if len(todos) == 0:
        print("완료 처리할 할 일이 없습니다.")
        return
    show_todo()
    try:
        index = int(input("완료 처리할 번호를 입력하세요: "))
        if index < 1 or index > len(todos):
            print("잘못된 번호입니다.")
            return
        if todos[index - 1].startswith("[x]"):
            print("이미 완료된 할 일입니다.")
            return
        todos[index - 1] = todos[index - 1].replace("[ ]", "[x]", 1)
        with open(TODO_FILE, "w", encoding="utf-8") as file:
            file.writelines(todos)
        print("할 일을 완료 처리했습니다.")
    except ValueError:
        print("숫자를 입력하세요.")

def google_search():
    keyword = input("구글 검색어를 입력하세요: ")
    if keyword.strip() == "":
        print("검색어가 비어 있습니다.")
        return
    url = "https://www.google.com/search?q=" + keyword
    webbrowser.open(url)
    print(f"'{keyword}' 구글 검색을 실행했습니다.")

def youtube_search():
    keyword = input("유튜브 검색어를 입력하세요: ")
    if keyword.strip() == "":
        print("검색어가 비어 있습니다.")
        return
    url = "https://www.youtube.com/results?search_query=" + keyword
    webbrowser.open(url)
    print(f"'{keyword}' 유튜브 검색을 실행했습니다.")

def naver_search():
    keyword = input("네이버 검색어를 입력하세요: ")
    if keyword.strip() == "":
        print("검색어가 비어 있습니다.")
        return
    url = "https://search.naver.com/search.naver?query=" + keyword
    webbrowser.open(url)
    print(f"'{keyword}' 네이버 검색을 실행했습니다.")

def safe_eval(node):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.BinOp):
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        operator_type = type(node.op)
        if operator_type in allowed_operators:
            return allowed_operators[operator_type](left, right)
    if isinstance(node, ast.UnaryOp):
        operand = safe_eval(node.operand)
        operator_type = type(node.op)
        if operator_type in allowed_operators:
            return allowed_operators[operator_type](operand)
    raise ValueError

def calculator():
    expression = input("계산식을 입력하세요: ")
    try:
        tree = ast.parse(expression, mode="eval")
        result = safe_eval(tree.body)
        print("결과:", result)
    except:
        print("계산식을 다시 확인하세요.")

def timer():
    try:
        seconds = int(input("타이머 시간을 초 단위로 입력하세요: "))
        if seconds <= 0:
            print("1초 이상 입력하세요.")
            return
        print(f"{seconds}초 타이머를 시작합니다.")
        time.sleep(seconds)
        print("타이머가 종료되었습니다.")
    except ValueError:
        print("숫자를 입력하세요.")

def show_log():
    if not os.path.exists(LOG_FILE):
        print("저장된 실행 기록이 없습니다.")
        return
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = file.readlines()
    if len(logs) == 0:
        print("저장된 실행 기록이 없습니다.")
        return
    print("\n실행 기록")
    for log in logs:
        print(log.strip())

def show_files():
    files = os.listdir(".")
    if len(files) == 0:
        print("현재 폴더에 파일이 없습니다.")
        return
    print("\n현재 폴더 파일 목록")
    for i, file in enumerate(files, 1):
        print(f"{i}. {file}")

def open_folder():
    folder_path = os.getcwd()
    try:
        os.startfile(folder_path)
        print("현재 프로젝트 폴더를 열었습니다.")
    except:
        print("이 운영체제에서는 폴더 열기 기능을 지원하지 않을 수 있습니다.")
        print("현재 폴더 위치:", folder_path)

def process_command(command):
    command = command.lower()
    if "도움말" in command or "help" in command:
        show_help()
    elif "안녕" in command or "인사" in command:
        greeting()
    elif "시간" in command:
        show_time()
    elif "날짜" in command or "오늘" in command:
        show_date()
    elif "메모 저장" in command or "메모 추가" in command:
        save_memo()
    elif "메모 보기" in command or "메모 읽기" in command:
        read_memo()
    elif "메모 삭제" in command:
        delete_memo()
    elif "할일 추가" in command or "할 일 추가" in command:
        add_todo()
    elif "할일 보기" in command or "할 일 보기" in command:
        show_todo()
    elif "할일 완료" in command or "할 일 완료" in command:
        complete_todo()
    elif "유튜브 검색" in command:
        youtube_search()
    elif "네이버 검색" in command:
        naver_search()
    elif "구글 검색" in command or "검색" in command:
        google_search()
    elif "계산" in command:
        calculator()
    elif "타이머" in command:
        timer()
    elif "기록" in command:
        show_log()
    elif "파일 목록" in command or "파일" in command:
        show_files()
    elif "폴더 열기" in command or "폴더" in command:
        open_folder()
    elif "종료" in command or "끝" in command or "exit" in command:
        print("JARVIS Mini를 종료합니다.")
        return False
    else:
        print("명령을 이해하지 못했습니다. '도움말'을 입력해보세요.")
    return True

def run_jarvis():
    print_intro()
    while True:
        command = input("\n명령 입력 >> ")
        if command.strip() == "":
            print("명령어를 입력하세요.")
            continue
        save_log(command)
        is_running = process_command(command)
        if not is_running:
            break

run_jarvis()
import os
from dotenv import load_dotenv

from emailer import send_email

load_dotenv()

if __name__ == "__main__":
    recipient = "gimm61714@gmail.com"
    subject = "[테스트] 비전공자의 터미널 뉴스레터 테스트 이메일"
    text_body = (
        "안녕하세요.\n\n"
        "이 메시지는 비전공자의 터미널 뉴스레터 시스템의 테스트 이메일 발송입니다.\n"
        "이제 실제 뉴스레터 전송 환경이 정상인지 확인하세요.\n\n"
        "감사합니다.\n"
        "비전공자의 터미널 - 김은혜"
    )
    html_body = (
        "<html><body>"
        "<h1>테스트 이메일입니다</h1>"
        "<p>이 메시지는 비전공자의 터미널 뉴스레터 시스템의 테스트 발송입니다.</p>"
        "<p>정상적으로 도착하면 시스템 구성이 올바른 것입니다.</p>"
        "<p>감사합니다.<br>비전공자의 터미널 - 김은혜</p>"
        "</body></html>"
    )

    try:
        send_email(subject, text_body, html_body, [recipient])
        print(f"테스트 이메일을 {recipient} 으로 성공적으로 보냈습니다.")
    except Exception as exc:
        print(f"테스트 이메일 발송 중 오류가 발생했습니다: {exc}")

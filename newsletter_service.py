import logging
import os
import time
from datetime import datetime
from pathlib import Path

import schedule
from dotenv import load_dotenv

from emailer import send_email
from newsletter_builder import build_newsletter
from rss_collector import collect_news_items
from storage import get_subscriber_emails

load_dotenv()

LOG_PATH = Path(os.getenv("LOG_PATH", "logs/newsletter_service.log"))
SCHEDULE_DAY = os.getenv("NEWS_SCHEDULE_DAY", "Wednesday")
SCHEDULE_TIME = os.getenv("NEWS_SCHEDULE_TIME", "10:00")

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
file_handler = logging.FileHandler(LOG_PATH, encoding="utf-8")
file_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
logger.addHandler(file_handler)
logger.addHandler(logging.StreamHandler())

DAY_MAP = {
    "monday": schedule.every().monday,
    "tuesday": schedule.every().tuesday,
    "wednesday": schedule.every().wednesday,
    "thursday": schedule.every().thursday,
    "friday": schedule.every().friday,
    "saturday": schedule.every().saturday,
    "sunday": schedule.every().sunday,
}


def create_and_send_newsletter() -> None:
    logger.info("뉴스레터 자동 생성 및 발송을 시작합니다.")
    try:
        subscribers = get_subscriber_emails()
        if not subscribers:
            logger.info("구독자가 없습니다. 발송을 건너뜁니다.")
            return

        news_items = collect_news_items()
        subject, text_body, html_body = build_newsletter(news_items)

        send_email(subject, text_body, html_body, subscribers)
        logger.info("뉴스레터 전송 완료: %d명", len(subscribers))
    except Exception as exc:
        logger.exception("뉴스레터 전송 중 오류가 발생했습니다: %s", exc)


def schedule_job() -> None:
    day_key = SCHEDULE_DAY.strip().lower()
    if day_key not in DAY_MAP:
        raise ValueError(f"잘못된 발송 요일입니다: {SCHEDULE_DAY}")

    DAY_MAP[day_key].at(SCHEDULE_TIME).do(create_and_send_newsletter)
    logger.info("스케줄이 등록되었습니다: %s %s", SCHEDULE_DAY, SCHEDULE_TIME)


def main() -> None:
    logger.info("뉴스레터 서비스가 시작되었습니다.")
    schedule_job()

    while True:
        schedule.run_pending()
        time.sleep(30)


if __name__ == "__main__":
    main()

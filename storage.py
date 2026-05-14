import os
import re
from urllib.parse import quote_plus

import requests

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _get_supabase_config() -> tuple[str, str, str]:
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    table = os.getenv("SUPABASE_TABLE", "subscribers")
    if not url or not key:
        raise EnvironmentError("SUPABASE_URL 또는 SUPABASE_KEY 환경 변수가 설정되지 않았습니다.")
    return url.rstrip("/"), key, table


def _validate_email(email: str) -> str:
    if not email:
        raise ValueError("이메일을 입력하세요.")
    email = email.strip()
    if not EMAIL_PATTERN.match(email):
        raise ValueError("유효한 이메일 형식이 아닙니다.")
    return email


def subscribe_email(email: str) -> None:
    email = _validate_email(email)
    url, key, table = _get_supabase_config()
    headers = {
        "apikey": key,
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    encoded_email = quote_plus(email)
    response = requests.get(f"{url}/rest/v1/{table}?email=eq.{encoded_email}&select=email", headers=headers)
    if response.status_code != 200:
        raise RuntimeError(f"구독자 조회 실패: {response.status_code} {response.text}")
    if response.json():
        raise ValueError("이미 등록된 이메일입니다.")

    response = requests.post(
        f"{url}/rest/v1/{table}",
        headers=headers,
        json={"email": email},
    )
    if response.status_code not in (200, 201, 204):
        raise RuntimeError(f"구독 등록 실패: {response.status_code} {response.text}")


def get_subscriber_emails() -> list[str]:
    url, key, table = _get_supabase_config()
    headers = {
        "apikey": key,
        "Authorization": f"Bearer {key}",
        "Accept": "application/json",
    }
    response = requests.get(f"{url}/rest/v1/{table}?select=email", headers=headers)
    if response.status_code != 200:
        raise RuntimeError(f"구독자 목록 조회 실패: {response.status_code} {response.text}")
    data = response.json()
    return [row["email"] for row in data if row.get("email")]

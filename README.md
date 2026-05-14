# 비전공자의 터미널 뉴스레터 자동 발송 시스템

이 프로젝트는 개발 학습, 자격증 준비, 커리어 성장 관련 뉴스를 자동으로 수집하고 이메일 뉴스레터 형태로 발송하는 파이썬 기반 시스템입니다.

## 주요 기능

- Google News RSS에서 자동 뉴스 수집
- 최신 7일 이내 기사 필터링 및 중복 제거
- HTML 카드형 뉴스레터 자동 생성
- Gmail SMTP로 이메일 발송
- Supabase 기반 구독자 저장 및 중복 등록 방지
- 매주 수요일 오전 10시 자동 실행
- 오류 로그 파일 기록 및 예외 처리

## 파일 구성

- `newsletter_service.py`: 뉴스 수집, 뉴스레터 생성, 이메일 발송, 스케줄 실행
- `rss_collector.py`: Google News RSS 기반 뉴스 수집 및 캐시 중복 관리
- `newsletter_builder.py`: HTML 및 텍스트 뉴스레터 생성
- `emailer.py`: Gmail SMTP 발송 구현
- `storage.py`: Supabase 구독자 등록 및 구독자 목록 조회
- `app.py`: 구독 웹 페이지 백엔드
- `index.html`: 구독 웹 페이지
- `static/app.js`: 구독 폼 처리 스크립트
- `static/style.css`: 구독 페이지 스타일
- `.env.example`: 환경 변수 예시
- `requirements.txt`: 필요한 Python 패키지
- `README.md`: 설치 및 실행 방법

## 환경 변수 설정

1. `.env.example`을 `.env`로 복사합니다.
2. 아래 값을 실제 환경에 맞게 수정합니다.

```text
GMAIL_USER=your-email@gmail.com
GMAIL_APP_PASSWORD=your-gmail-app-password
EMAIL_SENDER_NAME=비전공자의 터미널 - 김은혜
GMAIL_SMTP_HOST=smtp.gmail.com
GMAIL_SMTP_PORT=465
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-supabase-service-key
SUPABASE_TABLE=subscribers
NEWS_SCHEDULE_DAY=Wednesday
NEWS_SCHEDULE_TIME=10:00
NEWS_KEYWORDS=로드킬,생태통로,야생동물 이동통로,동물 찻길 사고
```

### Gmail SMTP 앱 비밀번호 설정

1. Gmail 계정에서 앱 비밀번호를 생성합니다.
2. `GMAIL_APP_PASSWORD`에 생성된 앱 비밀번호를 입력합니다.
3. `GMAIL_USER`에는 발신 Gmail 주소를 입력합니다.

> 이 방식은 Gmail SMTP로 이메일을 발송하며, 실제 계정 비밀번호 대신 앱 비밀번호를 사용합니다.

## Supabase 테이블 구성

Supabase에서 `subscribers` 테이블을 아래와 같이 생성합니다.

```sql
create table subscribers (
  id uuid primary key default gen_random_uuid(),
  email text unique not null,
  created_at timestamptz default now()
);
```

> Supabase에서 익명 키를 사용할 경우, 해당 테이블에 대한 insert/select 권한을 허용해야 합니다.

## 설치 방법

```powershell
python -m pip install -r requirements.txt
```

## 서비스 실행

### 구독 웹 페이지 실행

```powershell
python app.py
```

웹 브라우저에서 `http://localhost:5000`으로 접속하여 이메일을 입력하면 구독이 가능합니다.

### 뉴스레터 자동 발송 실행

```powershell
python newsletter_service.py
```

- 뉴스레터는 `NEWS_SCHEDULE_DAY`와 `NEWS_SCHEDULE_TIME`에 따라 매주 자동 발송됩니다.
- Windows에서는 이 스크립트를 백그라운드로 유지하거나 작업 스케줄러에 등록하여 실행할 수 있습니다.

## 개발 및 테스트

- `index.html`은 간단한 구독 페이지 역할을 합니다.
- `app.py`는 구독 등록 API를 제공하며, Supabase에 이메일을 저장합니다.
- `newsletter_service.py`는 구독자 목록을 조회해 실제 이메일을 발송합니다.

## 보안 안내

- `.env` 파일에는 비밀번호와 API 키가 포함되므로 절대 버전에 포함하지 마세요.
- `.gitignore`에 `.env`, `logs/`, `__pycache__/`, `*.pyc`가 포함되어 있습니다.

## 추가 참고

- 뉴스 수집 오류는 로그에 기록되며, 서비스는 중단 없이 계속 실행됩니다.
- 중복 뉴스는 링크 기준으로 필터링되며 최신 30일간 캐시로 관리됩니다.
- 발송 실패 시에도 예외가 기록되고 다음 스케줄로 복구됩니다.

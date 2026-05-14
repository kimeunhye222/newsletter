import os
from datetime import datetime
from typing import Dict, List, Tuple


def build_newsletter(news_items: List[Dict]) -> Tuple[str, str, str]:
    today = datetime.now()
    subject = f"비전공자의 터미널 주간 뉴스레터 | {today:%Y년 %m월 %d일}"
    keywords = os.getenv("NEWS_KEYWORDS", "로드킬,생태통로,야생동물 이동통로,동물 찻길 사고")

    if news_items:
        cards = "".join(
            f"""
            <article class=\"news-card\">
              <h3>{item['title']}</h3>
              <p>{item['summary'] or '간단한 요약 정보가 없습니다.'}</p>
              <p class=\"meta\">키워드: {item['keyword']} · 발행일: {datetime.fromisoformat(item['published']):%Y.%m.%d %H:%M}</p>
              <a href=\"{item['link']}\" target=\"_blank\">기사 원문 보기</a>
            </article>
            """
            for item in news_items
        )
    else:
        cards = "<div class='empty-state'>최근 7일 이내에 새로 수집된 뉴스가 없습니다.</div>"

    html_body = f"""
    <!DOCTYPE html>
    <html lang="ko">
      <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>비전공자의 터미널 주간 뉴스레터</title>
        <style>
          body {{ font-family: Apple SD Gothic Neo, Arial, sans-serif; margin: 0; padding: 0; background: #f6f8fb; color: #202124; }}
          .wrapper {{ max-width: 680px; margin: 0 auto; padding: 24px; }}
          .header {{ background: #1a73e8; color: white; padding: 24px; border-radius: 12px 12px 0 0; }}
          .header h1 {{ margin: 0 0 8px; font-size: 1.8rem; }}
          .header p {{ margin: 0; opacity: 0.92; }}
          .section {{ background: white; padding: 24px; border-bottom: 1px solid #e8eaed; }}
          .section h2 {{ margin-top: 0; color: #1f618d; }}
          .news-card {{ border: 1px solid #e8eaed; border-radius: 12px; padding: 18px; margin-bottom: 18px; background: #ffffff; }}
          .news-card h3 {{ margin-top: 0; font-size: 1.1rem; }}
          .news-card p {{ margin: 8px 0; line-height: 1.6; }}
          .news-card .meta {{ color: #5f6368; font-size: 0.9rem; }}
          .news-card a {{ color: #1a73e8; text-decoration: none; font-weight: 600; }}
          .footer {{ padding: 24px; color: #5f6368; font-size: 0.9rem; }}
          .keyword-list {{ color: #202124; font-weight: 600; }}
          .empty-state {{ padding: 24px; border: 1px dashed #cfd8dc; border-radius: 10px; text-align: center; color: #616161; }}
        </style>
      </head>
      <body>
        <div class="wrapper">
          <div class="header">
            <h1>비전공자의 터미널 - 김은혜</h1>
            <p>매주 수요일 오전 10시에 자동 발송되는 뉴스레터입니다. 개발 학습, 자격증 준비, 커리어 성장에 필요한 핵심 뉴스를 정리합니다.</p>
          </div>

          <div class="section">
            <h2>이번 주 주요 뉴스</h2>
            <p class="keyword-list">수집 키워드: {keywords}</p>
            {cards}
          </div>

          <div class="footer">
            <p>이번 뉴스레터는 Google News RSS에서 수집한 최신 기사를 기반으로 자동 생성됩니다.</p>
            <p>뉴스레터 자동 실행 안정성을 위해 오류 발생 시에도 서비스가 계속 유지되도록 설계되었습니다.</p>
          </div>
        </div>
      </body>
    </html>
    """

    text_lines = [
        "비전공자의 터미널 주간 뉴스레터",
        f"발행일: {today:%Y년 %m월 %d일}",
        "",
        "수집 키워드: " + keywords,
        "",
    ]

    if news_items:
        for item in news_items:
            text_lines.extend(
                [
                    f"제목: {item['title']}",
                    f"발행일: {datetime.fromisoformat(item['published']):%Y.%m.%d %H:%M}",
                    f"키워드: {item['keyword']}",
                    f"요약: {item['summary'] or '요약 정보 없음'}",
                    f"링크: {item['link']}",
                    "",
                ]
            )
    else:
        text_lines.append("최근 7일 이내에 새로 수집된 뉴스가 없습니다.")

    return subject, "\n".join(text_lines), html_body

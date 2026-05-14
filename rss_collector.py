import json
import logging
import os
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List
from urllib.parse import quote_plus

import feedparser

DEFAULT_CACHE_PATH = Path(os.getenv("CACHE_PATH", "data/news_cache.json"))
DEFAULT_KEYWORDS = [
    "로드킬",
    "생태통로",
    "야생동물 이동통로",
    "동물 찻길 사고",
]

logger = logging.getLogger(__name__)


def _parse_published(entry) -> datetime:
    published = None
    if getattr(entry, "published_parsed", None):
        published = datetime.fromtimestamp(time.mktime(entry.published_parsed))
    elif getattr(entry, "updated_parsed", None):
        published = datetime.fromtimestamp(time.mktime(entry.updated_parsed))
    return published or datetime.now()


def _load_cache(path: Path) -> Dict:
    if not path.exists():
        return {"seen": []}
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as exc:
        logger.warning("뉴스 캐시를 읽을 수 없습니다. 새로 만듭니다: %s", exc)
        return {"seen": []}


def _save_cache(cache: Dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)


def _get_keywords() -> List[str]:
    env_value = os.getenv("NEWS_KEYWORDS", "")
    if env_value:
        return [keyword.strip() for keyword in env_value.split(",") if keyword.strip()]
    return DEFAULT_KEYWORDS


def _fetch_feed(keyword: str) -> List[Dict]:
    query = quote_plus(keyword)
    url = f"https://news.google.com/rss/search?q={query}&hl=ko&gl=KR&ceid=KR:ko"
    feed = feedparser.parse(url)
    if feed.bozo and getattr(feed, "bozo_exception", None):
        raise RuntimeError(f"RSS 파싱 오류: {feed.bozo_exception}")

    items = []
    for entry in feed.entries:
        published = _parse_published(entry)
        items.append(
            {
                "title": entry.get("title", "[제목 없음]"),
                "link": entry.get("link", ""),
                "published": published.isoformat(),
                "summary": entry.get("summary", ""),
                "keyword": keyword,
            }
        )
    return items


def collect_news_items() -> List[Dict]:
    cache_path = Path(os.getenv("CACHE_PATH", DEFAULT_CACHE_PATH))
    cache = _load_cache(cache_path)
    seen_links = {entry["link"] for entry in cache.get("seen", []) if entry.get("link")}
    recent_threshold = datetime.now() - timedelta(days=7)
    new_items: List[Dict] = []
    keywords = _get_keywords()

    for keyword in keywords:
        try:
            feed_items = _fetch_feed(keyword)
        except Exception as exc:
            logger.warning("키워드 '%s' 뉴스 수집 실패: %s", keyword, exc)
            continue

        for item in feed_items:
            if not item["link"]:
                continue
            item_date = datetime.fromisoformat(item["published"])
            if item_date < recent_threshold:
                continue
            if item["link"] in seen_links:
                continue

            new_items.append(item)
            seen_links.add(item["link"])
            cache.setdefault("seen", []).append(
                {
                    "link": item["link"],
                    "keyword": keyword,
                    "published": item["published"],
                    "cached_at": datetime.now().isoformat(),
                }
            )

    cache["seen"] = [
        entry
        for entry in cache.get("seen", [])
        if datetime.fromisoformat(entry.get("cached_at", entry.get("published", datetime.now().isoformat())))
        >= datetime.now() - timedelta(days=30)
    ]
    _save_cache(cache, cache_path)

    return sorted(new_items, key=lambda item: item["published"], reverse=True)

"""research/metrics.json → report/index.html (데이터를 파일 안에 넣은 단일 HTML)

  python research/analyze.py   # 숫자 다시 계산
  python report/build.py       # 대시보드 다시 만들기
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
m = json.loads((ROOT / "research" / "metrics.json").read_text(encoding="utf-8"))

# 대시보드에 필요한 것만 추림 (검색 결과 원문 목록 등은 제외)
data = {
    "generated_at": m["generated_at"],
    "dedup": m["dedup"],
    "post_date_range": m["post_date_range"],
    "channels": m["channels"],
    "concentration": m["instagram_concentration"],
    "tags": {k: m["tags_keywords"][k] for k in
             ("hashtag_top10_all", "hashtag_top10_excl_seed", "keyword_top10", "keyword_pairs_top10")},
    "top_posts": [{k: p[k] for k in ("channel", "url", "likes", "comments", "posted_kst")} for p in m["top_posts"]],
    "timing": m["timing"],
    "search": {"n": m["search_mix"]["n"], "share": m["search_mix"]["share_total"],
               "by_query": m["search_mix"]["by_query"]},
    "trends": {k: m["trends"][k] for k in ("terms", "range", "weeks_used", "change", "weekly", "dropped_partial")},
    "youtube": {k: m["youtube"][k] for k in
                ("videos", "comments_total", "published_range", "duration_bins", "by_keyword")},
    "comment_types": {k: {"n": v["n"], "pct": v["pct"], "videos": v["videos"]}
                      for k, v in m["youtube"]["comment_types"].items()},
}

tpl = (Path(__file__).parent / "template.html").read_text(encoding="utf-8")
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
out = Path(__file__).parent / "index.html"
out.write_text(tpl.replace("/*__DATA__*/null", blob), encoding="utf-8")
print(f"저장: {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")

#!/usr/bin/env python3
"""
Web ôn tập cấp tốc - Các công nghệ ảo hóa (CTK46MMT)
Flask app: xem ý chính, ẩn/hiện, flashcard, quiz tự kiểm tra
"""

from flask import Flask, render_template, request, jsonify, session
import random
from data import QUESTIONS, SECTIONS
from blanks import get_blanks, get_quiz_items, BLANKS
from gon_quiz import get_gon_quiz_items, GON_TOPICS, GON_BLANKS

app = Flask(__name__)
app.secret_key = "on-tap-ao-hoa-ctk46-2026"

# Thêm chương G (Ôn siêu gọn) vào dict hiển thị
SECTIONS_ALL = dict(SECTIONS)
SECTIONS_ALL["G"] = {
    "name": "Ôn siêu gọn (then chốt)",
    "range": "13 ý × 4 bước",
    "color": "#e11d48",
}

def get_by_section(section=None):
    if section and section in SECTIONS:
        return [q for q in QUESTIONS if q["section"] == section]
    return QUESTIONS

def get_question(qid):
    for q in QUESTIONS:
        if q["id"] == qid:
            return q
    return None

@app.route("/")
def index():
    stats = {s: len([q for q in QUESTIONS if q["section"] == s]) for s in SECTIONS}
    return render_template("index.html", sections=SECTIONS, stats=stats, total=len(QUESTIONS))

@app.route("/gon")
def gon():
    """Trang ôn siêu gọn – tóm tắt then chốt toàn bộ kiến thức."""
    return render_template("gon.html")

@app.route("/section/<section>")
def section_view(section):
    if section not in SECTIONS:
        return "Không tìm thấy phần", 404
    qs = get_by_section(section)
    return render_template("section.html", section=section, info=SECTIONS[section], questions=qs)

@app.route("/q/<int:qid>")
def question_view(qid):
    q = get_question(qid)
    if not q:
        return "Không tìm thấy câu hỏi", 404
    # prev / next
    ids = [x["id"] for x in QUESTIONS]
    idx = ids.index(qid)
    prev_id = ids[idx - 1] if idx > 0 else None
    next_id = ids[idx + 1] if idx < len(ids) - 1 else None
    return render_template("question.html", q=q, prev_id=prev_id, next_id=next_id, sections=SECTIONS)

@app.route("/flashcard")
def flashcard():
    section = request.args.get("section")
    qs = get_by_section(section)
    return render_template("flashcard.html", questions=qs, section=section, sections=SECTIONS)

@app.route("/quiz")
def quiz():
    section = request.args.get("section")
    level = request.args.get("level")  # easy | medium | hard | write | None
    valid_levels = ("easy", "medium", "hard", "write")

    # Trang chọn chương
    if not section:
        chapter_stats = {}
        for code in SECTIONS:
            its = get_quiz_items(section=code)
            chapter_stats[code] = {
                "total": len(its),
                "easy": sum(1 for i in its if i["level"] == "easy"),
                "medium": sum(1 for i in its if i["level"] == "medium"),
                "hard": sum(1 for i in its if i["level"] == "hard"),
                "write": sum(1 for i in its if i["level"] == "write"),
            }
        # Thống kê chương G
        gon_items = get_gon_quiz_items()
        chapter_stats["G"] = {
            "total": len(gon_items),
            "easy": sum(1 for i in gon_items if i["level"] == "easy"),
            "medium": sum(1 for i in gon_items if i["level"] == "medium"),
            "hard": sum(1 for i in gon_items if i["level"] == "hard"),
            "write": sum(1 for i in gon_items if i["level"] == "write"),
        }
        return render_template(
            "quiz_home.html",
            sections=SECTIONS_ALL,
            chapter_stats=chapter_stats,
            total_blanks=len(BLANKS) + len(GON_BLANKS),
        )

    # Chương G – Ôn siêu gọn
    if section == "G":
        items = get_gon_quiz_items(level=level if level in valid_levels else None)
        all_in = get_gon_quiz_items()
        counts = {
            "easy": sum(1 for i in all_in if i["level"] == "easy"),
            "medium": sum(1 for i in all_in if i["level"] == "medium"),
            "hard": sum(1 for i in all_in if i["level"] == "hard"),
            "write": sum(1 for i in all_in if i["level"] == "write"),
            "total": len(all_in),
        }
        return render_template(
            "quiz.html",
            items=items,
            section="G",
            level=level,
            sections=SECTIONS_ALL,
            counts=counts,
            total_blanks=len(GON_BLANKS),
            info=SECTIONS_ALL["G"],
        )

    if section not in SECTIONS:
        return "Không tìm thấy chương", 404
    items = get_quiz_items(
        section=section,
        level=level if level in valid_levels else None,
    )
    all_in_section = get_quiz_items(section=section)
    counts = {
        "easy": sum(1 for i in all_in_section if i["level"] == "easy"),
        "medium": sum(1 for i in all_in_section if i["level"] == "medium"),
        "hard": sum(1 for i in all_in_section if i["level"] == "hard"),
        "write": sum(1 for i in all_in_section if i["level"] == "write"),
        "total": len(all_in_section),
    }
    return render_template(
        "quiz.html",
        items=items,
        section=section,
        level=level,
        sections=SECTIONS_ALL,
        counts=counts,
        total_blanks=len(BLANKS),
        info=SECTIONS[section],
    )

@app.route("/api/check_blank", methods=["POST"])
def api_check_blank():
    data = request.get_json()
    user_answer = (data.get("answer") or "").strip().lower()
    answers = [a.lower() for a in (data.get("answers") or [])]
    qid = data.get("qid")

    key, tip, points = "", "", []
    q = get_question(qid) if qid else None
    if q:
        key, tip, points = q["key"], q.get("tip", ""), q.get("points", [])
    else:
        # Thử lấy từ GON_TOPICS
        for t in GON_TOPICS:
            if t["id"] == qid:
                key, tip, points = t["key"], t.get("tip", ""), t.get("points", [])
                break

    def norm(s):
        return " ".join(s.lower().split())

    ua = norm(user_answer)
    correct = False
    for a in answers:
        na = norm(a)
        if ua == na or na in ua or ua in na:
            correct = True
            break
        if ua.replace("-", " ") == na.replace("-", " "):
            correct = True
            break

    return jsonify({
        "ok": True,
        "correct": correct,
        "answers": answers,
        "key": key,
        "tip": tip,
        "points": points,
    })

@app.route("/api/check", methods=["POST"])
def api_check():
    """Giữ API cũ (viết tự do) phòng khi cần."""
    data = request.get_json()
    qid = data.get("id")
    user_answer = (data.get("answer") or "").strip().lower()
    q = get_question(qid)
    if not q:
        return jsonify({"ok": False, "msg": "Không tìm thấy câu"})
    key_text = (q["key"] + " " + " ".join(q["points"])).lower()
    keywords = set()
    stop = {"của", "và", "cho", "với", "trên", "trong", "được", "một", "các", "là", "khi", "để", "như", "theo", "từ", "này", "đó"}
    for w in key_text.replace(",", " ").replace(".", " ").replace("–", " ").replace("(", " ").replace(")", " ").split():
        if len(w) > 3 and w not in stop:
            keywords.add(w)
    matched = sum(1 for k in keywords if k in user_answer)
    score = min(100, int(matched / max(1, len(keywords) * 0.25) * 100))
    return jsonify({
        "ok": True,
        "score": score,
        "key": q["key"],
        "points": q["points"],
        "tip": q.get("tip", "")
    })

@app.route("/all")
def all_questions():
    return render_template("all.html", questions=QUESTIONS, sections=SECTIONS)

if __name__ == "__main__":
    print("=" * 50)
    print("  ÔN TẬP CẤP TỐC - CÔNG NGHỆ ẢO HÓA")
    print("  Mở trình duyệt: http://127.0.0.1:5001")
    print("=" * 50)
    app.run(host="0.0.0.0", port=5001, debug=True)

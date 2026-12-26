"""Run: python3 test_question.py"""
import question as q

themes = {
    "old#sleep": "Sleep early, keep the bedroom dark and cool, avoid caffeine",
    "old#tax": "File taxes early and keep receipts for every deduction",
    "new#rest": "A dark cool bedroom and less caffeine bring deeper sleep",
    "new#nap": "Short naps help sleep",
    "new#tax": "Receipts and deductions make taxes easier to file",
    "seen#rest": "Caffeine ruins sleep, so keep the bedroom dark",
}
page = [("sleep-well", {"title": "How do you sleep well?", "answer": ["Dark bedroom, no caffeine."],
                        "agree": [{"h": "Dark", "text": "Keep the bedroom dark.", "who": {"Ann Lee": "old#sleep"}}]})]

hits = q.match(themes, page, {"new"})
assert [(s, r) for _, s, r in hits] == [("sleep-well", "new#rest")], "best theme only, reviewed brief left out"
assert q.match(themes, page, set()) == []
assert q.match(themes, page, {"old"}) == [], "a brief the page already cites is not a candidate"
assert q.match({"new#tax": themes["new#tax"], "old#sleep": themes["old#sleep"], "old#tax": themes["old#tax"]}, page, {"new"}) == []
print("question match ok")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from ai_engine.client import ask_claude_file

ALLOWED = {"image/jpeg", "image/png", "image/webp", "image/gif", "application/pdf"}
MAX_SIZE = 5 * 1024 * 1024


@login_required
def explain(request):
    result = None
    error = None
    if request.method == "POST":
        f = request.FILES.get("report")
        language = request.POST.get("language", "Bangla")
        note = request.POST.get("note", "").strip()
        if not f:
            error = "একটি ফাইল বেছে নিন।"
        elif f.content_type not in ALLOWED:
            error = "শুধু JPG, PNG, WEBP বা PDF ফাইল দিন।"
        elif f.size > MAX_SIZE:
            error = "ফাইল ৫MB এর বেশি হতে পারবে না।"
        else:
            text = f"Please explain this medical report. Reply in {language}."
            if note:
                text += f" The patient also asks: {note}"
            try:
                result = ask_claude_file(f.read(), f.content_type, "report_explainer", text)
            except Exception as e:
                error = f"AI error: {e}"
    return render(request, "report_explainer/explain.html", {"result": result, "error": error})
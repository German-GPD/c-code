import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "progress.json").read_text(encoding="utf-8"))
skills = [skill for category in data["categories"] for skill in category["skills"]]
completed = sum(skill["done"] is True for skill in skills)
total = len(skills)
percent = round(completed * 100 / total) if total else 0
bar = "█" * round(percent / 5) + "░" * (20 - round(percent / 5))

def roadmap(lang):
    result = []
    for category in data["categories"]:
        result += ["### " + category[lang], ""]
        for skill in category["skills"]:
            result.append("- [" + ("x" if skill["done"] else " ") + "] " + skill[lang])
        result.append("")
    return "\n".join(result)

def project_list(lang):
    return "\n".join(
        "- [" + ("x" if item["done"] else " ") + "] " + item[lang]
        for item in data["projects"]
    )

readme = """<!-- AUTO-GENERATED FROM progress.json. Edit progress.json instead. -->
# C Programming — Learning Journey

My personal repository dedicated exclusively to learning the **C programming language**.
Личный репозиторий, посвящённый исключительно изучению языка программирования **C**.

This is a learning project, not production software.
Это учебный проект, а не production-разработка.

---

## 📊 Learning Progress / Прогресс обучения

**{percent}% complete / выполнено**

{bar} {percent}%

**Skills completed / Изучено навыков:** {completed} / {total}

*Automatically calculated from progress.json / Автоматический расчёт на основе progress.json.*

---

## 📚 Learning Roadmap / План обучения

### 🇬🇧 English

{roadmap_en}
### 🇷🇺 Русский

{roadmap_ru}
---

## 🧪 Practice Projects / Практические проекты

### 🇬🇧 English

{projects_en}

### 🇷🇺 Русский

{projects_ru}

---

## ⚙️ How to update progress / Как обновлять прогресс

1. Open progress.json.
2. Change "done": false to "done": true after learning and practising a skill.
3. Commit and push the change to master.
4. GitHub Actions will automatically recalculate the progress and update this README.

1. Открой progress.json.
2. После изучения и практики навыка поменяй "done": false на "done": true.
3. Сделай commit и push изменений в master.
4. GitHub Actions автоматически пересчитает прогресс и обновит этот README.

**One step at a time. Learning C from zero. / Шаг за шагом. Изучаю C с нуля.**
""".format(
    percent=percent, bar=bar, completed=completed, total=total,
    roadmap_en=roadmap("en"), roadmap_ru=roadmap("ru"),
    projects_en=project_list("en"), projects_ru=project_list("ru")
)
(ROOT / "README.md").write_text(readme, encoding="utf-8")

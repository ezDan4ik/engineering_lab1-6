import logging
import random
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

# ── ПИТАННЯ ──────────────────────────────────────────────────────────────────

ALL_QUESTIONS = [
    {
        "q": "Який метод викликається при створенні нового об'єкта класу?",
        "options": ["__init__", "__new__", "__create__", "__start__"],
        "answer": "__init__"
    },
    {
        "q": "Що виведе код?\n```\nx = [1, 2, 3]\ny = x\ny.append(4)\nprint(x)\n```",
        "options": ["[1, 2, 3]", "[1, 2, 3, 4]", "Error", "[4]"],
        "answer": "[1, 2, 3, 4]"
    },
    {
        "q": "Який декоратор робить метод класу статичним (без доступу до self або cls)?",
        "options": ["@classmethod", "@staticmethod", "@property", "@abstract"],
        "answer": "@staticmethod"
    },
    {
        "q": "Що таке 'list comprehension' у Python?",
        "options": [
            "Спосіб стиснення списку",
            "Компактний запис створення списку через цикл",
            "Метод сортування списку",
            "Тип даних для зберігання пар ключ-значення"
        ],
        "answer": "Компактний запис створення списку через цикл"
    },
    {
        "q": "Яка бібліотека Python використовується для роботи з даними у форматі таблиць (DataFrame)?",
        "options": ["NumPy", "Pandas", "Matplotlib", "SciPy"],
        "answer": "Pandas"
    },
    {
        "q": "Що означає принцип інкапсуляції в ООП?",
        "options": [
            "Можливість класу мати кілька форм",
            "Приховування внутрішньої реалізації та захист даних",
            "Наслідування властивостей батьківського класу",
            "Створення нових класів на основі існуючих"
        ],
        "answer": "Приховування внутрішньої реалізації та захист даних"
    },
    {
        "q": "Який результат виразу: `type([]) == list`?",
        "options": ["True", "False", "None", "TypeError"],
        "answer": "True"
    },
    {
        "q": "Яка конструкція використовується для обробки виключень у Python?",
        "options": ["try/catch", "try/except", "catch/finally", "error/handle"],
        "answer": "try/except"
    },
    {
        "q": "Що робить функція `zip()` у Python?",
        "options": [
            "Архівує файли",
            "Об'єднує кілька ітерабельних об'єктів у пари",
            "Сортує список",
            "Повертає унікальні елементи"
        ],
        "answer": "Об'єднує кілька ітерабельних об'єктів у пари"
    },
    {
        "q": "Який метод рядка повертає список підрядків, розбитих за роздільником?",
        "options": ["split()", "divide()", "cut()", "separate()"],
        "answer": "split()"
    },
    {
        "q": "Що таке 'lambda' у Python?",
        "options": [
            "Ключове слово для імпорту модулів",
            "Анонімна однорядкова функція",
            "Тип даних для зберігання функцій",
            "Декоратор для асинхронних функцій"
        ],
        "answer": "Анонімна однорядкова функція"
    },
    {
        "q": "Яка різниця між `__str__` і `__repr__`?",
        "options": [
            "Немає різниці",
            "__str__ для читабельного виводу, __repr__ для технічного представлення",
            "__repr__ для читабельного виводу, __str__ для технічного представлення",
            "__str__ тільки для чисел, __repr__ для рядків"
        ],
        "answer": "__str__ для читабельного виводу, __repr__ для технічного представлення"
    },
    {
        "q": "Яка бібліотека Python найчастіше використовується для побудови графіків?",
        "options": ["Seaborn", "Matplotlib", "Plotly", "Bokeh"],
        "answer": "Matplotlib"
    },
    {
        "q": "Що виведе код?\n```\nprint(bool('') or bool('hello'))\n```",
        "options": ["False", "True", "''", "hello"],
        "answer": "True"
    },
    {
        "q": "Яке ключове слово використовується для наслідування класу?",
        "options": [
            "Вказується у дужках при визначенні класу",
            "extends",
            "inherits",
            "super"
        ],
        "answer": "Вказується у дужках при визначенні класу"
    },
]

QUESTIONS_PER_TEST = 10


# ── ХЕЛПЕРИ ──────────────────────────────────────────────────────────────────

def get_random_questions():
    questions = random.sample(ALL_QUESTIONS, QUESTIONS_PER_TEST)
    for q in questions:
        options = q["options"][:]
        random.shuffle(options)
        q = q.copy()
    # повертаємо копії з перемішаними варіантами
    result = []
    for q in questions:
        item = q.copy()
        opts = item["options"][:]
        random.shuffle(opts)
        item["shuffled_options"] = opts
        result.append(item)
    return result


def make_keyboard(options):
    buttons = []
    labels = ["A", "B", "C", "D"]
    for i, opt in enumerate(options):
        buttons.append([InlineKeyboardButton(
            f"{labels[i]}) {opt}",
            callback_data=f"ans:{i}"   # передаємо індекс, а не текст
        )])
    return InlineKeyboardMarkup(buttons)


def format_duration(seconds):
    m, s = divmod(int(seconds), 60)
    if m:
        return f"{m} хв {s} сек"
    return f"{s} сек"


# ── ХЕНДЛЕРИ ─────────────────────────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    questions = get_random_questions()
    context.user_data["questions"] = questions
    context.user_data["current"] = 0
    context.user_data["score"] = 0
    context.user_data["results"] = []
    context.user_data["start_time"] = datetime.now()

    await update.message.reply_text(
        "*Python Quiz*\n\n"
        "Вітаю! Зараз ти пройдеш тест із *10 питань* про Python.\n"
        "За кожну правильну відповідь — 1 бал.\n\n"
        "Поїхали! ",
        parse_mode="Markdown"
    )
    await send_question(update, context)


async def send_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    idx = context.user_data["current"]
    questions = context.user_data["questions"]
    q = questions[idx]

    keyboard = make_keyboard(q["shuffled_options"])
    text = (
        f" *Питання {idx + 1} / {QUESTIONS_PER_TEST}*\n\n"
        f"{q['q']}"
    )

    if update.message:
        await update.message.reply_text(text, reply_markup=keyboard, parse_mode="Markdown")
    else:
        await update.callback_query.message.reply_text(text, reply_markup=keyboard, parse_mode="Markdown")


async def handle_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if "questions" not in context.user_data:
        await query.message.reply_text("Напиши /start щоб почати тест.")
        return

    chosen_idx = int(query.data.replace("ans:", ""))
    idx = context.user_data["current"]
    questions = context.user_data["questions"]
    q = questions[idx]
    chosen = q["shuffled_options"][chosen_idx]
    correct = q["answer"]
    is_correct = chosen == correct

    if is_correct:
        context.user_data["score"] += 1
        feedback = "Правильно!"
    else:
        feedback = f" Неправильно!\nПравильна відповідь: *{correct}*"

    context.user_data["results"].append({
        "question": q["q"].split("\n")[0],
        "correct": is_correct
    })

    # Прибираємо кнопки з попереднього питання
    await query.edit_message_reply_markup(reply_markup=None)
    await query.message.reply_text(feedback, parse_mode="Markdown")

    context.user_data["current"] += 1

    if context.user_data["current"] >= QUESTIONS_PER_TEST:
        await show_results(update, context)
    else:
        await send_question(update, context)


async def show_results(update: Update, context: ContextTypes.DEFAULT_TYPE):
    score = context.user_data["score"]
    results = context.user_data["results"]
    start_time = context.user_data["start_time"]
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()

    # Оцінка
    if score >= 9:
        grade = " Відмінно!"
    elif score >= 7:
        grade = " Добре!"
    elif score >= 5:
        grade = " Задовільно"
    else:
        grade = " Потрібно повторити матеріал"

    # Детальний звіт
    detail_lines = []
    for i, r in enumerate(results, 1):
        icon = "" if r["correct"] else ""
        q_short = r["question"][:50] + ("…" if len(r["question"]) > 50 else "")
        detail_lines.append(f"{icon} {i}. {q_short}")

    detail = "\n".join(detail_lines)

    report = (
        f" *Результати тесту*\n"
        f"{'─' * 30}\n"
        f" Балів: *{score} / {QUESTIONS_PER_TEST}*\n"
        f" Дата: {end_time.strftime('%d.%m.%Y')}\n"
        f" Час початку: {start_time.strftime('%H:%M:%S')}\n"
        f" Тривалість: {format_duration(duration)}\n"
        f"{'─' * 30}\n"
        f"{grade}\n\n"
        f"*Детально:*\n{detail}\n\n"
        f"Щоб пройти ще раз — /start"
    )

    msg = update.callback_query.message
    await msg.reply_text(report, parse_mode="Markdown")

    # Очищаємо дані
    context.user_data.clear()


# ── ЗАПУСК ───────────────────────────────────────────────────────────────────

def main():
    TOKEN = "8798642077:AAGQTL3vORPpbX2ZZE7qd9jpM9MHxYUpu6c"   # ← замінити на свій токен від @BotFather

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle_answer, pattern="^ans:"))

    print("Бот запущено...")
    app.run_polling()


if __name__ == "__main__":
    main()
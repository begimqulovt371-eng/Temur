# bot.py
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.contrib.middlewares.logging import LoggingMiddleware
from aiogram.utils import executor
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

from config import BOT_TOKEN
from database import Database
from words_data import WEEKLY_TOPICS, WEEK_1_WORDS, TESTS, VIDEO_LESSONS

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)
dp.middleware.setup(LoggingMiddleware())

db = Database()

# Bot ishga tushganda so'zlarni bazaga yozish
def initialize_words():
    if not db.get_daily_words(1, 1):
        db.add_words(WEEK_1_WORDS)

initialize_words()

# Asosiy menyu
def main_menu_keyboard():
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    keyboard.add(
        KeyboardButton("📚 Bugungi so'zlar"),
        KeyboardButton("📝 Test"),
        KeyboardButton("📊 Mening statistikam"),
        KeyboardButton("📅 Hafta mavzusi"),
        KeyboardButton("🎥 Video dars")
    )
    return keyboard

# /start
@dp.message_handler(commands=['start'])
async def start_command(message: types.Message):
    user_id = message.from_user.id
    user_name = message.from_user.first_name
    db.add_user(user_id, user_name)
    await message.reply(
        f"👋 Salom {user_name}! English Learning Botiga xush kelibsiz!\n\n"
        "📌 Har kuni 20 ta yangi so'z va test.\n"
        "📅 Har hafta yangi mavzu.\n"
        "✅ Testda 80% to'g'ri topshirsangiz, keyingi kunga o'tasiz.\n\n"
        "Quyidagi tugmalardan foydalaning:",
        reply_markup=main_menu_keyboard()
    )

# 📚 Bugungi so'zlar
@dp.message_handler(lambda message: message.text == "📚 Bugungi so'zlar")
async def daily_words(message: types.Message):
    user_id = message.from_user.id
    user = db.get_user(user_id)
    if not user:
        await message.reply("❌ Avval /start buyrug'ini bosing.")
        return
    week, day = user[4], user[5]
    words = db.get_daily_words(week, day)
    if not words:
        await message.reply("⚠️ Bugungi so'zlar topilmadi.")
        return
    response = f"📚 *{WEEKLY_TOPICS[week]} - {day}-kun*\n\n🔹 Bugungi 20 ta so'z:\n\n"
    for i, w in enumerate(words, 1):
        response += f"{i}. *{w[1]}* - {w[2]}\n   📝 {w[3]}\n   🔊 /p_{w[0]}\n\n"
    await message.reply(response, parse_mode="Markdown")

# Talaffuz
@dp.message_handler(lambda message: message.text.startswith('/p_'))
async def pronounce(message: types.Message):
    await message.reply("🔊 (Talaffuz audio fayli keyinroq qo'shiladi)")

# 📝 Test
@dp.message_handler(lambda message: message.text == "📝 Test")
async def start_test(message: types.Message):
    user_id = message.from_user.id
    user = db.get_user(user_id)
    if not user:
        await message.reply("❌ Avval /start buyrug'ini bosing.")
        return
    week, day = user[4], user[5]
    test_key = (week, day)
    if test_key not in TESTS:
        await message.reply("⚠️ Bugungi test hali tayyor emas.")
        return
    questions = TESTS[test_key]
    await message.reply(
        f"📝 *{WEEKLY_TOPICS[week]} - {day}-kun testi*\n{len(questions)} ta savol. Boshlaymizmi?",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup().add(
            InlineKeyboardButton("✅ Ha, boshlash", callback_data=f"start_{week}_{day}")
        )
    )

# Testni boshlash
@dp.callback_query_handler(lambda c: c.data.startswith('start_'))
async def process_test(call: types.CallbackQuery):
    await bot.answer_callback_query(call.id)
    _, week, day = call.data.split('_')
    week, day = int(week), int(day)
    questions = TESTS.get((week, day), [])
    if not questions:
        await bot.send_message(call.from_user.id, "❌ Test savollari topilmadi.")
        return
    # Test holatini vaqtinchalik xotirada saqlash uchun foydalanuvchi ma'lumotiga callback_data orqali yuboramiz
    # Har bir foydalanuvchi uchun test sessiyasini saqlash murakkab, shuning uchun har bir savolni alohida callback da davom ettiramiz.
    # Bunda to'g'ri javoblar sonini hisoblash uchun callback_data ga qo'shimcha parametr qo'shamiz.
    # Lekin bu kodni soddaroq qilish uchun biz faqat birinchi savolni yuboramiz va keyingi savollarda ham foydalanuvchi ID si orqali testni davom ettiramiz.
    # Ammo bot qayta ishga tushsa yoki xotiradan ma'lumot o'chsa, test uziladi. Yaxshiroq yechim: foydalanuvchi test sessiyasini ma'lumotlar bazasida saqlash kerak.
    # Hozircha oddiyroq variant: har bir savolni alohida yuborish va to'g'ri javoblar sonini callback_data da tashish.
    # Biz callback_data ga quyidagi ma'lumotlarni joylaymiz: "ans_week_day_qIndex_correctCount_total"
    # Bunda correctCount - hozirgacha to'g'ri javoblar soni, total - umumiy savollar soni.
    # Boshlanishida correctCount=0, total=len(questions)

    total = len(questions)
    await send_question(call.from_user.id, week, day, 0, 0, total, questions)

async def send_question(user_id, week, day, q_index, correct, total, questions):
    q = questions[q_index]
    keyboard = InlineKeyboardMarkup(row_width=2)
    for i, opt in enumerate(q['options']):
        # callback_data: ans_week_day_qIndex_selected_correctCount_total
        callback_data = f"ans_{week}_{day}_{q_index}_{i}_{correct}_{total}"
        keyboard.insert(InlineKeyboardButton(opt, callback_data=callback_data))
    await bot.send_message(
        user_id,
        f"*{q_index+1}-savol:* {q['question']}",
        parse_mode="Markdown",
        reply_markup=keyboard
    )

@dp.callback_query_handler(lambda c: c.data.startswith('ans_'))
async def check_answer(call: types.CallbackQuery):
    await bot.answer_callback_query(call.id)
    data = call.data.split('_')
    # ['ans', week, day, qIndex, selected, correctCount, total]
    week, day, q_index, selected, correct_count, total = map(int, data[1:])
    user_id = call.from_user.id
    questions = TESTS.get((week, day), [])
    if q_index >= len(questions):
        await bot.send_message(user_id, "❌ Xatolik.")
        return

    q = questions[q_index]
    is_correct = (selected == q['correct'])
    new_correct = correct_count + (1 if is_correct else 0)

    if is_correct:
        text = f"✅ To'g'ri!\n\n{q['question']}\nJavob: {q['options'][q['correct']]}"
    else:
        text = f"❌ Noto'g'ri. To'g'ri javob: {q['options'][q['correct']]}\n\n{q['question']}"

    await bot.edit_message_text(
        text,
        chat_id=user_id,
        message_id=call.message.message_id,
        parse_mode="Markdown"
    )

    next_q = q_index + 1
    if next_q < len(questions):
        await send_question(user_id, week, day, next_q, new_correct, total, questions)
    else:
        # Test tugadi
        score = new_correct
        total_q = total
        percentage = (score / total_q) * 100
        await bot.send_message(
            user_id,
            f"🎉 Test tugadi! Natijangiz: {score}/{total_q} ({percentage:.1f}%)",
            reply_markup=main_menu_keyboard()
        )
        # Natijani bazaga saqlash
        db.save_test_result(user_id, week, day, score, total_q)

        # Agar 80% va undan yuqori bo'lsa, keyingi kunga o'tish
        if percentage >= 80:
            user = db.get_user(user_id)
            current_week = user[4]
            current_day = user[5]
            # Hafta 7 kun, kun 7 bo'lsa, haftani oshirish kerak
            if current_day < 7:
                new_day = current_day + 1
                new_week = current_week
            else:
                new_day = 1
                new_week = current_week + 1
                # Yangi hafta uchun mavzu borligini tekshirish (hozircha faqat 6 hafta)
                if new_week not in WEEKLY_TOPICS:
                    new_week = current_week  # agar mavzu bo'lmasa, shu haftada qolsin
            db.update_user_day(user_id, new_week, new_day)
            await bot.send_message(
                user_id,
                f"🎉 Tabriklaymiz! Siz keyingi bosqichga o'tdingiz! Endi {new_week}-hafta, {new_day}-kundasiz."
            )
        else:
            await bot.send_message(
                user_id,
                "😢 Afsus, 80% to'plamadingiz. Bugungi so'zlarni qayta o'rganib, testni qayta topshirishingiz mumkin."
            )

# 📊 Mening statistikam
@dp.message_handler(lambda message: message.text == "📊 Mening statistikam")
async def user_stats(message: types.Message):
    user_id = message.from_user.id
    stats = db.get_user_stats(user_id)
    if not stats:
        await message.reply("❌ Ma'lumot topilmadi.")
        return
    response = f"📊 *{stats['name']}ning statistikasi*\n\n"
    response += f"🔰 Daraja: {stats['level']}\n"
    response += f"📅 Hafta/kun: {stats['current_week']}-hafta, {stats['current_day']}-kun\n"
    response += f"⭐ Umumiy ball: {stats['total_score']}\n"
    response += f"📝 Testlar soni: {stats['tests_count']}\n"
    response += f"📈 O'rtacha ball: {stats['avg_score']}"
    await message.reply(response, parse_mode="Markdown")

# 📅 Hafta mavzusi
@dp.message_handler(lambda message: message.text == "📅 Hafta mavzusi")
async def weekly_topic(message: types.Message):
    user_id = message.from_user.id
    user = db.get_user(user_id)
    if not user:
        await message.reply("❌ Avval /start buyrug'ini bosing.")
        return
    week = user[4]
    topic = WEEKLY_TOPICS.get(week, "Noma'lum")
    response = f"📅 *Joriy hafta:* {week}-hafta\n📚 *Mavzu:* {topic}\n\n"
    response += "🗓 Hafta rejasi:\n1-6 kun: Yangi so'zlar va test\n7-kun: Video dars va takrorlash"
    await message.reply(response, parse_mode="Markdown")

# 🎥 Video dars
@dp.message_handler(lambda message: message.text == "🎥 Video dars")
async def video_lesson(message: types.Message):
    user_id = message.from_user.id
    user = db.get_user(user_id)
    if not user:
        await message.reply("❌ Avval /start buyrug'ini bosing.")
        return
    week = user[4]
    video_url = VIDEO_LESSONS.get(week, "https://youtu.be/dQw4w9WgXcQ")  # default video
    await message.reply(f"🎥 {week}-hafta video darsi:\n{video_url}")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
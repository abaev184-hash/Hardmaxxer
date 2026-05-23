import asyncio
from telethon import TelegramClient, events
from telethon.tl.types import KeyboardButtonCallback
import json
import os

api_id = 94575
api_hash = "a3406de8d171bb422bb6ddf3bbd800e2"
BOT_TOKEN = "8666527606:AAGr8Fy2DS41ESw178rmaFD3nwtwESZAaDI"

client = TelegramClient('hardmaxxer', api_id, api_hash)

DATA_FILE = "user_data.json"

if os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'r') as f:
        user_data = json.load(f)
else:
    user_data = {}

def save_data():
    with open(DATA_FILE, 'w') as f:
        json.dump(user_data, f, indent=2, ensure_ascii=False)

# ============= ГЛАВНОЕ МЕНЮ =============
def get_main_keyboard():
    return [
        [KeyboardButtonCallback(text="👤 МОЙ ПРОФИЛЬ", data="profile")],
        [KeyboardButtonCallback(text="📊 КАЛЬКУЛЯТОР КБЖУ", data="calculator")],
        [KeyboardButtonCallback(text="🍽️ РАЦИОН ПИТАНИЯ", data="ration_main")],
        [KeyboardButtonCallback(text="💧 ВОДНЫЙ БАЛАНС", data="water")],
        [KeyboardButtonCallback(text="👁️ ТИП ВНЕШНОСТИ", data="appearance")],
        [KeyboardButtonCallback(text="🧠 КУРС 90 ДНЕЙ", data="course_main")],
        [KeyboardButtonCallback(text="💪 ТРЕНИРОВКИ", data="workout_main")],
        [KeyboardButtonCallback(text="👕 СТИЛЬ И ГАРДЕРОБ", data="style_main")],
        [KeyboardButtonCallback(text="✨ ЛИЦО (ПОЛНЫЙ РАЗБОР)", data="face_main")],
        [KeyboardButtonCallback(text="🔥 ТЕЛО (ПОЛНЫЙ РАЗБОР)", data="body_main")],
        [KeyboardButtonCallback(text="💇 ВОЛОСЫ", data="hair_main")],
        [KeyboardButtonCallback(text="🦷 ЗУБЫ И УЛЫБКА", data="teeth_main")],
        [KeyboardButtonCallback(text="😴 СОН И ВОССТАНОВЛЕНИЕ", data="sleep_main")],
        [KeyboardButtonCallback(text="🧘 ОСАНКА", data="posture_main")],
        [KeyboardButtonCallback(text="📋 ПРОГРАММА НА СЕГОДНЯ", data="today")],
        [KeyboardButtonCallback(text="⭐ VIP СОВЕТЫ", data="vip_tips")],
        [KeyboardButtonCallback(text="❓ ПОМОЩЬ", data="help")]
    ]

# ============= ПИТАНИЕ =============
def get_ration_keyboard():
    return [
        [KeyboardButtonCallback(text="💪 НАБОР МАССЫ", data="ration_mass")],
        [KeyboardButtonCallback(text="🔥 СНИЖЕНИЕ ВЕСА", data="ration_lose")],
        [KeyboardButtonCallback(text="⚡ СПОРТИВНАЯ ДИЕТА", data="ration_sport")],
        [KeyboardButtonCallback(text="🥗 ПП ДИЕТА", data="ration_pp")],
        [KeyboardButtonCallback(text="🍲 БЮДЖЕТНОЕ ПИТАНИЕ", data="ration_budget")],
        [KeyboardButtonCallback(text="🌱 ВЕГЕТАРИАНСКАЯ", data="ration_vegan")],
        [KeyboardButtonCallback(text="🥑 КЕТО ДИЕТА", data="ration_keto")],
        [KeyboardButtonCallback(text="🍚 БЕЛКОВАЯ ДИЕТА", data="ration_protein")],
        [KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]
    ]

# ============= ЛИЦО (12+ зон) =============
def get_face_keyboard():
    return [
        [KeyboardButtonCallback(text="👁️ БРОВИ", data="brows")],
        [KeyboardButtonCallback(text="👀 ГЛАЗА", data="eyes")],
        [KeyboardButtonCallback(text="🦴 СКУЛЫ", data="cheeks")],
        [KeyboardButtonCallback(text="😶 ЩЁКИ (ВПАЛЫЕ)", data="hollow_cheeks")],
        [KeyboardButtonCallback(text="🦷 ЧЕЛЮСТЬ", data="jaw")],
        [KeyboardButtonCallback(text="🧔 ПОДБОРОДОК", data="chin")],
        [KeyboardButtonCallback(text="👃 НОС", data="nose")],
        [KeyboardButtonCallback(text="👄 ГУБЫ", data="lips")],
        [KeyboardButtonCallback(text="🧴 КОЖА", data="skin")],
        [KeyboardButtonCallback(text="👂 УШИ", data="ears")],
        [KeyboardButtonCallback(text="🔘 ПОДБРОВНЫЕ ДУГИ", data="brow_ridge")],
        [KeyboardButtonCallback(text="⚪ ПЕРЕНосица", data="nose_bridge")],
        [KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]
    ]

# ============= ВОЛОСЫ =============
def get_hair_keyboard():
    return [
        [KeyboardButtonCallback(text="💇‍♂️ ТИП ВОЛОС", data="hair_type")],
        [KeyboardButtonCallback(text="✂️ ПРИЧЁСКА ПО ЛИЦУ", data="haircut")],
        [KeyboardButtonCallback(text="🧴 УХОД ЗА ВОЛОСАМИ", data="hair_care")],
        [KeyboardButtonCallback(text="🌀 УКЛАДКА ДЛЯ КУДРЕЙ", data="hair_curly")],
        [KeyboardButtonCallback(text="💊 СРЕДСТВА ДЛЯ РОСТА", data="hair_growth")],
        [KeyboardButtonCallback(text="🎨 ОКРАШИВАНИЕ", data="hair_color")],
        [KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]
    ]

# ============= ТЕЛО =============
def get_body_keyboard():
    return [
        [KeyboardButtonCallback(text="📏 ТИП ТЕЛОСЛОЖЕНИЯ", data="body_type")],
        [KeyboardButtonCallback(text="💪 МЫШЦЫ", data="muscles")],
        [KeyboardButtonCallback(text="🦵 НОГИ", data="legs")],
        [KeyboardButtonCallback(text="🫀 ОСАНКА", data="posture")],
        [KeyboardButtonCallback(text="🔥 ЖИРОВЫЕ ОТЛОЖЕНИЯ", data="body_fat")],
        [KeyboardButtonCallback(text="💧 ОБЕЗВОЖИВАНИЕ", data="body_water")],
        [KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]
    ]

# ============= КУРС 90 ДНЕЙ =============
def get_course_keyboard():
    return [
        [KeyboardButtonCallback(text="📅 БЛОК 1 (ДНИ 1-30)", data="course_1")],
        [KeyboardButtonCallback(text="📅 БЛОК 2 (ДНИ 31-60)", data="course_2")],
        [KeyboardButtonCallback(text="📅 БЛОК 3 (ДНИ 61-90)", data="course_3")],
        [KeyboardButtonCallback(text="🏆 РЕЗУЛЬТАТЫ", data="course_results")],
        [KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]
    ]

# ============= ТРЕНИРОВКИ =============
def get_workout_keyboard():
    return [
        [KeyboardButtonCallback(text="🦈 АКУЛОВЫЕ", data="workout_shark")],
        [KeyboardButtonCallback(text="🦷 ШЕЯ", data="workout_neck")],
        [KeyboardButtonCallback(text="🍬 ЖЕВАТЕЛЬНЫЕ", data="workout_jaw")],
        [KeyboardButtonCallback(text="💪 ГРУДЬ", data="workout_chest")],
        [KeyboardButtonCallback(text="🔱 СПИНА", data="workout_back")],
        [KeyboardButtonCallback(text="🏋️ НОГИ", data="workout_legs")],
        [KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]
    ]

# ============= СТИЛЬ =============
def get_style_keyboard():
    return [
        [KeyboardButtonCallback(text="🧬 ДЛЯ ЭКТОМОРФА", data="style_ecto")],
        [KeyboardButtonCallback(text="💪 ДЛЯ МЕЗОМОРФА", data="style_meso")],
        [KeyboardButtonCallback(text="🏋️ ДЛЯ ЭНДОМОРФА", data="style_endo")],
        [KeyboardButtonCallback(text="👔 БАЗОВЫЙ ГАРДЕРОБ", data="style_basic")],
        [KeyboardButtonCallback(text="⌚ АКСЕССУАРЫ", data="style_accessories")],
        [KeyboardButtonCallback(text="👟 ОБУВЬ", data="style_shoes")],
        [KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]
    ]

# ============= ЗУБЫ =============
def get_teeth_keyboard():
    return [
        [KeyboardButtonCallback(text="🪥 ЧИСТКА", data="teeth_brush")],
        [KeyboardButtonCallback(text="✨ ОТБЕЛИВАНИЕ", data="teeth_white")],
        [KeyboardButtonCallback(text="🦷 ПРОФЕССИОНАЛЬНАЯ ЧИСТКА", data="teeth_pro")],
        [KeyboardButtonCallback(text="🪢 НИТЬ", data="teeth_floss")],
        [KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]
    ]

# ============= СОН =============
def get_sleep_keyboard():
    return [
        [KeyboardButtonCallback(text="⏰ РЕЖИМ СНА", data="sleep_schedule")],
        [KeyboardButtonCallback(text="🛌 ПОЗА ДЛЯ СНА", data="sleep_position")],
        [KeyboardButtonCallback(text="📱 ДО СНА", data="sleep_routine")],
        [KeyboardButtonCallback(text="💊 МЕЛАТОНИН", data="sleep_melatonin")],
        [KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]
    ]

@client.on(events.NewMessage(pattern='/start'))
async def start(event):
    user_id = str(event.sender_id)
    if user_id not in user_data:
        user_data[user_id] = {
            "weight": 70, "height": 170, "age": 25, "gender": "male",
            "skin": "normal", "hair_type": "straight", "fitness_level": "beginner"
        }
        save_data()
    
    await event.reply(
        "👑 **HARDMAXXER** — ТВОЯ ТРАНСФОРМАЦИЯ 👑\n\n"
        "💀 **ПОЛНЫЙ КУРС ТРАНСФОРМАЦИИ** 💀\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "✨ **ТЕБЯ ЖДЁТ:**\n"
        "• 👤 Полный анализ внешности\n"
        "• 📊 Расчёт КБЖУ и воды\n"
        "• 🍽️ 1000+ блюд под твою цель\n"
        "• 👁️ Разбор лица (12 зон)\n"
        "• 💪 Тренировки и осанка\n"
        "• 👕 Стиль и гардероб\n"
        "• 💇 Уход за волосами\n"
        "• 🦷 Здоровье зубов\n"
        "• 😴 Сон и восстановление\n"
        "• 🧠 Курс на 90 дней\n\n"
        "👇 **НАЧНИ ТРАНСФОРМАЦИЮ СЕЙЧАС** 👇",
        buttons=get_main_keyboard()
    )

@client.on(events.NewMessage(pattern='/edit_profile (.*)'))
async def edit_profile(event):
    user_id = str(event.sender_id)
    text = event.text.strip()
    parts = text.split(' ')
    
    if len(parts) < 3:
        await event.reply(
            "✏️ **ИЗМЕНЕНИЕ ПРОФИЛЯ**\n\n"
            "📌 Команды:\n"
            "/edit_profile вес 75\n"
            "/edit_profile рост 175\n"
            "/edit_profile возраст 30\n"
            "/edit_profile пол мужской\n"
            "/edit_profile кожа сухая\n"
            "/edit_profile волосы прямые\n\n"
            "📊 Пример: /edit_profile вес 80"
        )
        return
    
    param = parts[1].lower()
    value = parts[2].lower()
    
    if param == "вес":
        user_data[user_id]['weight'] = int(value)
        await event.reply(f"✅ Вес обновлён: {value} кг")
    elif param == "рост":
        user_data[user_id]['height'] = int(value)
        await event.reply(f"✅ Рост обновлён: {value} см")
    elif param == "возраст":
        user_data[user_id]['age'] = int(value)
        await event.reply(f"✅ Возраст обновлён: {value} лет")
    elif param == "пол":
        user_data[user_id]['gender'] = "male" if value in ["мужской", "муж"] else "female"
        await event.reply(f"✅ Пол обновлён: {value}")
    elif param == "кожа":
        user_data[user_id]['skin'] = value
        await event.reply(f"✅ Тип кожи: {value}")
    elif param == "волосы":
        user_data[user_id]['hair_type'] = value
        await event.reply(f"✅ Тип волос: {value}")
    else:
        await event.reply(f"❌ Неизвестный параметр: {param}\n\nДоступно: вес, рост, возраст, пол, кожа, волосы")
    
    save_data()

@client.on(events.CallbackQuery)
async def callback(event):
    data = event.data.decode()
    user_id = str(event.sender_id)
    
    if data == "main":
        await event.edit("👑 **HARDMAXXER**\n\nВыбери раздел трансформации:", buttons=get_main_keyboard())
    
    # ============= ПРОФИЛЬ =============
    elif data == "profile":
        u = user_data.get(user_id, {})
        text = f"""👤 **ТВОЙ ПРОФИЛЬ**
━━━━━━━━━━━━━━━━━━━
📊 Вес: {u.get('weight', 70)} кг
📏 Рост: {u.get('height', 170)} см
🎂 Возраст: {u.get('age', 25)} лет
⚤ Пол: {'Мужской' if u.get('gender') == 'male' else 'Женский'}
🧴 Кожа: {u.get('skin', 'normal')}
💇 Волосы: {u.get('hair_type', 'straight')}
━━━━━━━━━━━━━━━━━━━

✏️ **ИЗМЕНИТЬ ДАННЫЕ:**
/edit_profile вес 75
/edit_profile рост 175
/edit_profile возраст 30
/edit_profile пол мужской
/edit_profile кожа сухая
/edit_profile волосы прямые

📌 Пример: /edit_profile вес 80"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]])
    
    # ============= КАЛЬКУЛЯТОР =============
    elif data == "calculator":
        u = user_data.get(user_id, {})
        weight = u.get('weight', 70)
        height = u.get('height', 170)
        age = u.get('age', 25)
        gender = u.get('gender', 'male')
        
        if gender == 'male':
            bmr = 88.36 + (13.4 * weight) + (4.8 * height) - (5.7 * age)
        else:
            bmr = 447.6 + (9.2 * weight) + (3.1 * height) - (4.3 * age)
        
        calories = int(bmr * 1.2)
        protein = int(weight * 1.8)
        fat = int(calories * 0.25 / 9)
        carbs = int((calories - (protein * 4) - (fat * 9)) / 4)
        water = round(weight * 0.033, 1)
        
        text = f"""📊 **ТВОИ НОРМЫ**
━━━━━━━━━━━━━━━━━━━
🔥 Калории: {calories} ккал/день
🥚 Белки: {protein} г
🧈 Жиры: {fat} г
🍚 Углеводы: {carbs} г
💧 Вода: {water} л/день

🍳 ЗАВТРАК: {int(calories*0.25)} ккал
🍱 ОБЕД: {int(calories*0.35)} ккал
🍎 ПОЛДНИК: {int(calories*0.15)} ккал
🍲 УЖИН: {int(calories*0.25)} ккал

💡 Базальный метаболизм: {int(bmr)} ккал"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]])
    
    # ============= ПИТАНИЕ =============
    elif data == "ration_main":
        await event.edit("🍽️ **ВЫБЕРИ РЕЖИМ ПИТАНИЯ**\n\nПолный рацион на день с 5 вариантами блюд:", buttons=get_ration_keyboard())
    
    elif data in ["ration_mass", "ration_lose", "ration_sport", "ration_pp", "ration_budget", "ration_vegan", "ration_keto", "ration_protein"]:
        plans = {
            "ration_mass": "💪 **НАБОР МАССЫ**\n\n🍳 ЗАВТРАК:\n1. Омлет с овсянкой + орехи (600 ккал)\n2. Рисовая каша + яйца + масло (580 ккал)\n3. Бутерброд с авокадо и лососем (550 ккал)\n4. Протеиновый коктейль + банан (500 ккал)\n5. Творог 9% с мёдом (620 ккал)\n\n🍱 ОБЕД:\n1. Курица + рис + овощи (700 ккал)\n2. Говядина + гречка (750 ккал)\n3. Макароны с фрикадельками (680 ккал)\n4. Рыба + картофель (720 ккал)\n5. Индейка + киноа (690 ккал)\n\n🍎 ПОЛДНИК:\n1. Протеин + банан (400 ккал)\n2. Творожная запеканка (380 ккал)\n3. Орехи + сухофрукты (420 ккал)\n4. Сыр + хлебец (350 ккал)\n5. Греческий йогурт + мюсли (390 ккал)\n\n🍲 УЖИН:\n1. Рыба + гречка (600 ккал)\n2. Куриные котлеты + овощи (580 ккал)\n3. Творог 9% (450 ккал)\n4. Омлет с ветчиной (550 ккал)\n5. Запечённая курица (520 ккал)",
            "ration_lose": "🔥 **СНИЖЕНИЕ ВЕСА**\n\n🍳 ЗАВТРАК:\n1. Овсянка на воде + ягоды (350 ккал)\n2. Гречка с кефиром (330 ккал)\n3. Яйца пашот + авокадо (320 ккал)\n4. Смузи из шпината (300 ккал)\n5. Творог 0% с ягодами (310 ккал)\n\n🍱 ОБЕД:\n1. Курица + гречка + овощи (450 ккал)\n2. Рыба на пару + брокколи (420 ккал)\n3. Салат с тунцом (380 ккал)\n4. Индейка + цветная капуста (430 ккал)\n5. Овощной суп (350 ккал)\n\n🍎 ПОЛДНИК:\n1. Яблоко (80 ккал)\n2. Грейпфрут (70 ккал)\n3. Кефир 1% (120 ккал)\n4. Огурец + сельдерей (50 ккал)\n5. Зелёный чай с имбирём (0 ккал)\n\n🍲 УЖИН:\n1. Запечённая рыба + овощи (350 ккал)\n2. Творог 0% (300 ккал)\n3. Овощной салат + яйцо (280 ккал)\n4. Куриная грудка на пару (320 ккал)\n5. Томатный суп (250 ккал)",
            "ration_sport": "⚡ **СПОРТИВНАЯ ДИЕТА**\n\n🍳 ЗАВТРАК:\n1. Протеиновый омлет + овсянка (500 ккал)\n2. Рисовая каша + яйца + авокадо (520 ккал)\n3. Сэндвич с индейкой (480 ккал)\n4. Смузи с протеином (490 ккал)\n5. Творог 5% + гранола (510 ккал)\n\n🍱 ОБЕД:\n1. Курица + рис + брокколи (600 ккал)\n2. Лосось + киноа (620 ккал)\n3. Говядина + сладкий картофель (590 ккал)\n4. Тунец + гречка (580 ккал)\n5. Индейка + бурый рис (610 ккал)\n\n🍎 ПОЛДНИК:\n1. Протеиновый батончик (300 ккал)\n2. Творожная масса (280 ккал)\n3. Орехи (350 ккал)\n4. Яйца варёные (250 ккал)\n5. Греческий йогурт (270 ккал)\n\n🍲 УЖИН:\n1. Рыба + стручковая фасоль (500 ккал)\n2. Куриные грудки + салат (480 ккал)\n3. Творог 5% с орехами (470 ккал)\n4. Омлет с брокколи (490 ккал)\n5. Запечённая курица (460 ккал)",
            "ration_pp": "🥗 **ПП ДИЕТА**\n\n🍳 ЗАВТРАК:\n1. Овсянка на молоке + фрукты (400 ккал)\n2. Сырники из творога (380 ккал)\n3. Ленивая овсянка в банке (370 ккал)\n4. Запечённые яблоки с корицей (350 ккал)\n5. Пудинг из семян чиа (390 ккал)\n\n🍱 ОБЕД:\n1. Курица + картофель запечённый (500 ккал)\n2. Паста с креветками (480 ккал)\n3. Тыквенный суп (420 ккал)\n4. Ризотто с грибами (490 ккал)\n5. Лазанья из кабачков (470 ккал)\n\n🍎 ПОЛДНИК:\n1. Смузи из ягод (200 ккал)\n2. Морковные палочки (120 ккал)\n3. Рисовые хлебцы (180 ккал)\n4. Запечённая груша (160 ккал)\n5. Кокосовые шарики (220 ккал)\n\n🍲 УЖИН:\n1. Запечённые овощи с тофу (450 ккал)\n2. Греческий салат с фетой (420 ккал)\n3. Куриное филе запечённое (430 ккал)\n4. Суп-пюре из брокколи (400 ккал)\n5. Рыбные котлеты на пару (440 ккал)",
            "ration_budget": "🍲 **БЮДЖЕТНОЕ ПИТАНИЕ**\n\n🍳 ЗАВТРАК:\n1. Овсянка на воде (200 ккал, 10₽)\n2. Гречка с маслом (250 ккал, 15₽)\n3. Яйца варёные (180 ккал, 20₽)\n4. Рисовая каша (220 ккал, 12₽)\n5. Творог 5% (200 ккал, 25₽)\n\n🍱 ОБЕД:\n1. Гречка + курица (450 ккал, 70₽)\n2. Рис + печень куриная (420 ккал, 60₽)\n3. Макароны + тушёнка (500 ккал, 80₽)\n4. Суп куриный (350 ккал, 50₽)\n5. Картофельное пюре + рыба (480 ккал, 90₽)\n\n🍎 ПОЛДНИК:\n1. Яблоко (80 ккал, 15₽)\n2. Морковь (50 ккал, 5₽)\n3. Хлебец ржаной (100 ккал, 8₽)\n4. Кефир (120 ккал, 30₽)\n5. Банан (120 ккал, 25₽)\n\n🍲 УЖИН:\n1. Гречка + овощи (350 ккал, 40₽)\n2. Омлет из 2 яиц (300 ккал, 25₽)\n3. Картофель тушёный (320 ккал, 30₽)\n4. Капуста тушёная (280 ккал, 35₽)\n5. Рыбные консервы с рисом (400 ккал, 60₽)",
            "ration_vegan": "🌱 **ВЕГЕТАРИАНСКАЯ ДИЕТА**\n\n🍳 ЗАВТРАК:\n1. Овсянка на растительном молоке (350 ккал)\n2. Тофу-скрэмбл (320 ккал)\n3. Чиа-пудинг (380 ккал)\n4. Смузи боул (360 ккал)\n5. Киноа с ягодами (340 ккал)\n\n🍱 ОБЕД:\n1. Нут с рисом и овощами (500 ккал)\n2. Чечевичный суп (420 ккал)\n3. Паста с тофу-соусом (480 ккал)\n4. Бургер с растительной котлетой (520 ккал)\n5. Боул с киноа и овощами (490 ккал)\n\n🍎 ПОЛДНИК:\n1. Орехи (200 ккал)\n2. Фрукты (150 ккал)\n3. Смузи (180 ккал)\n4. Хумус с овощами (220 ккал)\n5. Кокосовый йогурт (160 ккал)\n\n🍲 УЖИН:\n1. Тофу с гречкой (450 ккал)\n2. Запечённые овощи (380 ккал)\n3. Фалафель с лавашом (420 ккал)\n4. Рататуй (350 ккал)\n5. Тыквенный крем-суп (330 ккал)",
            "ration_keto": "🥑 **КЕТО ДИЕТА**\n\n🍳 ЗАВТРАК:\n1. Яйца с беконом и авокадо (550 ккал)\n2. Кето-омлет с сыром (520 ккал)\n3. Чиа-пудинг на кокосовом молоке (480 ккал)\n4. Боул с авокадо (500 ккал)\n5. Смузи с маслом MCT (540 ккал)\n\n🍱 ОБЕД:\n1. Лосось на гриле с овощами (650 ккал)\n2. Кето-суп с курицей (580 ккал)\n3. Цыплёнок с соусом песто (620 ккал)\n4. Рулеты из индейки с сыром (600 ккал)\n5. Кето-бургер (640 ккал)\n\n🍎 ПОЛДНИК:\n1. Горсть орехов (250 ккал)\n2. Сырные шарики (280 ккал)\n3. Оливки (200 ккал)\n4. Кето-энергетик (300 ккал)\n5. Половина авокадо (160 ккал)\n\n🍲 УЖИН:\n1. Стейк с овощами на гриле (600 ккал)\n2. Запечённая рыба с цукини (550 ккал)\n3. Куриные крылья с сыром (580 ккал)\n4. Омлет с грибами (520 ккал)\n5. Кето-пицца (680 ккал)",
            "ration_protein": "🍚 **БЕЛКОВАЯ ДИЕТА**\n\n🍳 ЗАВТРАК:\n1. Протеиновый омлет с курицей (480 ккал)\n2. Творог 9% с орехами (460 ккал)\n3. Смузи с сывороткой (440 ккал)\n4. Яйца с беконом (500 ккал)\n5. Протеиновые панкейки (490 ккал)\n\n🍱 ОБЕД:\n1. Куриная грудка с гречкой (620 ккал)\n2. Тунец с яйцом и овощами (580 ккал)\n3. Говядина с киноа (640 ккал)\n4. Лосось на пару (600 ккал)\n5. Индейка с бурым рисом (610 ккал)\n\n🍎 ПОЛДНИК:\n1. Протеиновый батончик (280 ккал)\n2. Творог (250 ккал)\n3. Варёные яйца (240 ккал)\n4. Греческий йогурт (270 ккал)\n5. Сывороточный коктейль (300 ккал)\n\n🍲 УЖИН:\n1. Рыба на пару с овощами (520 ккал)\n2. Куриные котлеты (480 ккал)\n3. Творожная запеканка (500 ккал)\n4. Омлет с тунцом (490 ккал)\n5. Креветки с киноа (540 ккал)"
        }
        await event.edit(plans.get(data, plans["ration_mass"]), buttons=[[KeyboardButtonCallback(text="⬅️ НАЗАД", data="ration_main")]])
    
    # ============= ВОДА =============
    elif data == "water":
        u = user_data.get(user_id, {})
        water = round(u.get('weight', 70) * 0.033, 1)
        text = f"""💧 **ВОДНЫЙ БАЛАНС**
━━━━━━━━━━━━━━━━━━━
📊 ТВОЯ НОРМА: {water} л/день
🥤 Это {int(water*4)} стаканов

⏰ **РЕЖИМ ПИТЬЯ:**
☀️ 08:00 — стакан воды (после пробуждения)
📋 11:00 — стакан воды
🍽️ 13:00 — за 20 мин до обеда
🍎 15:00 — стакан воды
🏋️ 17:00 — стакан воды
🌙 19:00 — стакан воды
🛌 21:00 — последний стакан

💡 **СОВЕТЫ:**
• Пей воду комнатной температуры
• Добавь лимон для вкуса
• Не пей во время еды (только за 20 мин до)

➕ Добавить стакан: /water_add
📊 Статистика: /water_stats"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]])
    
    # ============= ВНЕШНОСТЬ =============
    elif data == "appearance":
        u = user_data.get(user_id, {})
        text = f"""👁️ **ТВОЙ ТИП ВНЕШНОСТИ**
━━━━━━━━━━━━━━━━━━━

📏 **ТЕЛОСЛОЖЕНИЕ:**
{'🧬 Эктоморф: худой, узкие плечи' if u.get('gender') == 'male' else '👩 Женский тип'}

🎭 **ФОРМА ЛИЦА:**
Определи по фото: овальное, круглое, квадратное

👁️ **КАНТАЛЬНЫЙ УГОЛ:**
Положительный (+2°…+8°) — хищный взгляд

📍 **ПОСАДКА БРОВЕЙ:**
Высокие / Низкие / Прямые / Дугообразные

🦴 **КОСТНАЯ МАССА:**
Высокая / Средняя / Низкая

📌 **КАК ОПРЕДЕЛИТЬ:**
• Запястье: <17 см — эктоморф
• 17–19 см — мезоморф
• >19 см — эндоморф
• Форма лица: отфоткайся анфас и проведи линии

📸 Пришли фото в поддержку @hardmaxxer_support"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]])
    
    # ============= ЛИЦО (12 ЗОН) =============
    elif data == "face_main":
        await event.edit("🔮 **ПОЛНЫЙ РАЗБОР ЛИЦА**\n\nВыбери зону для детальной проработки:", buttons=get_face_keyboard())
    
    elif data == "brows":
        text = """👁️ **БРОВИ — ХИЩНЫЙ ВЗГЛЯД**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
⬇️ Опускание: 100×2 в день
✂️ Коррекция: только лишнее снизу
💆 Массаж: 3 мин
🛢️ Касторовое масло на ночь

📅 **КУРС 30 ДНЕЙ:**
Дни 1–10: опускание, массаж, масло
Дни 11–20: + коррекция формы
Дни 21–30: закрепление

🏆 **РЕЗУЛЬТАТ:** гуще, ниже, чётче, взгляд тяжелее"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    elif data == "eyes":
        text = """👀 **ГЛАЗА — ХИЩНЫЙ ПРИЩУР**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
🔒 Фиксация прищура: 50×2 в день
❄️ Холодная вода 2 мин
💆 Массаж век 1 мин
👁️ Широкое открывание: 30 раз

📅 **КУРС 30 ДНЕЙ:**
Дни 1–10: прищур, массаж, холодная вода
Дни 11–20: + широкое открывание
Дни 21–30: закрепление

🏆 **РЕЗУЛЬТАТ:** прищур фиксируется, взгляд становится хищным"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    elif data == "cheeks":
        text = """🦴 **СКУЛЫ — ШИРОКИЕ И ЧЁТКИЕ**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
💨 Вакуум щёк: 50×30 сек
✊ Костяшки под скулой: 3 мин
😁 Улыбка с сопротивлением: 100 раз

📅 **КУРС 30 ДНЕЙ:**
Дни 1–10: вакуум 50, костяшки, улыбка
Дни 11–20: вакуум 70
Дни 21–30: вакуум 50

🏆 **РЕЗУЛЬТАТ:** выше, шире, чётче, эффект очерченных скул"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    elif data == "hollow_cheeks":
        text = """😶 **ЩЁКИ — ВПАЛЫЕ И МУЖЕСТВЕННЫЕ**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
💨 Вакуум щёк (главное)
🧂 Соль ≤2 г, вода 3 л
🛌 Сон на спине
❄️ Холодная вода 2 мин

📅 **КУРС 30 ДНЕЙ:**
Дни 1–10: вакуум, соль 0, вода 3 л
Дни 11–20: + холодная вода
Дни 21–30: вакуум 30

🏆 **РЕЗУЛЬТАТ:** впалые щёки, чёткие скулы, маскулинный вид"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    elif data == "jaw":
        text = """🦷 **ЧЕЛЮСТЬ — КВАДРАТНАЯ И МОЩНАЯ**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
👅 Мьюинг 24/7 (главное упражнение)
💪 Жим языком: 200×10 сек
🦷 Запрокидывание головы: 100×15 сек
🌬️ Метод Хулло: 30 раз

📅 **КУРС 90 ДНЕЙ:**
Дни 1–30: мьюинг, жим 200, запрокидывание
Дни 31–60: + метод Хулло
Дни 61–90: жим 100 для поддержания

🏆 **РЕЗУЛЬТАТ:** чёткая квадратная челюсть, как у модельеров"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    elif data == "chin":
        text = """🧔 **ПОДБОРОДОК — ВЫДАЮЩИЙСЯ**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
👅 Мьюинг + жим языком
🧘 Осанка
⬆️ Подбородок к потолку: 50×15 сек

🛒 **КУПИТЬ:**
🦷 Капа для выдвижения челюсти (500–1000₽) — +1–2 мм за 3 месяца
💉 Имплант подбородка (100–150 тыс.₽) — кардинально

🏆 **РЕЗУЛЬТАТ:** выдвижение на 1–3 мм через 90 дней"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    elif data == "nose":
        text = """👃 **НОС — ТОЛЬКО ВИЗУАЛЬНОЕ УЛУЧШЕНИЕ**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА (ВИЗУАЛЬНО):**
🎨 Контуринг макияжем: тёмный по бокам, светлый на переносицу
💇 Чёлка до бровей (укорачивает нос на 10–15%)
🩹 Тейп на ночь (поднимает кончик на 2–4 часа)

🛒 **КУПИТЬ:**
🩹 Тейп на нос (50–100₽)
🔪 Ринопластика (80–150 тыс.₽) — единственный способ навсегда

🏆 **РЕЗУЛЬТАТ:** визуальное улучшение без операций"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    elif data == "lips":
        text = """👄 **ГУБЫ**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
💆 Массаж губ 2 мин
😁 Улыбка с сопротивлением 100 раз
❄️ Холодная вода

🛒 **КУПИТЬ:**
💄 Бальзам (50–100₽)
🫧 Скраб (100–200₽)
💉 Гиалуроновая кислота (5–10 тыс.₽)

🏆 **РЕЗУЛЬТАТ:** розовые, мягкие, уголки приподняты"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    elif data == "skin":
        text = """🧴 **КОЖА**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
❄️ Холодная вода утром/вечером
🧂 Соль ≤2 г, вода 3 л
💆 Сухой массаж 5 мин

🛒 **КУПИТЬ:**
💊 Салициловая кислота (200–400₽)
💊 Ретинол 0.5% (600–1200₽)
🧴 Увлажняющий крем (300–600₽)
☀️ SPF 30+ (600–1200₽)

📅 **УХОД 30 ДНЕЙ:**
☀️ Утро: холодная вода → салициловая → увлажнение → SPF
🌙 Вечер: тёплая вода → ретинол (через день) → увлажнение

🏆 **РЕЗУЛЬТАТ:** чистая, матовая, упругая кожа"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    elif data in ["ears", "brow_ridge", "nose_bridge"]:
        texts = {
            "ears": "👂 **УШИ**\n\n🏠 ДОМА:\n• Прижимай уши к голове (100×2 в день)\n• Спи на спине\n\n🛒 КУПИТЬ:\n• Ото пластика (50–100 тыс.₽)\n\n🏆 РЕЗУЛЬТАТ: уши прижаты, не торчат",
            "brow_ridge": "🔘 **НАДБРОВНЫЕ ДУГИ**\n\n🏠 ДОМА:\n• Массаж костяшками (3 мин)\n• Поднимание бровей вверх (50 раз)\n\n🏆 РЕЗУЛЬТАТ: более выраженные дуги",
            "nose_bridge": "⚪ **ПЕРЕНОСИЦА**\n\n🏠 ДОМА:\n• Массаж пальцами (2 мин)\n• Сжатие переносицы (50 раз)\n\n🏆 РЕЗУЛЬТАТ: более узкая переносица"
        }
        await event.edit(texts[data], buttons=[[KeyboardButtonCallback(text="⬅️ ЛИЦО", data="face_main")]])
    
    # ============= ТЕЛО =============
    elif data == "body_main":
        await event.edit("🔥 **ПОЛНЫЙ РАЗБОР ТЕЛА**\n\nВыбери зону:", buttons=get_body_keyboard())
    
    elif data == "body_type":
        text = """📏 **ТИП ТЕЛОСЛОЖЕНИЯ**
━━━━━━━━━━━━━━━━━━━

🧬 **Эктоморф**
• Худой, узкие плечи
• Запястье <17 см
• Трудно набрать вес
• ✅ Облегающая одежда, слои

💪 **Мезоморф**
• Атлетичный от природы
• Запястье 17–19 см
• Легко набирает мышцы
• ✅ Любая одежда по фигуре

🏋️ **Эндоморф**
• Склонен к полноте
• Запястье >19 см
• Трудно худеть
• ✅ Тёмные тона, вертикальные линии

📏 **Как определить:**
Измерь запястье сантиметровой лентой"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ТЕЛО", data="body_main")]])
    
    elif data == "muscles":
        text = """💪 **МЫШЦЫ**
━━━━━━━━━━━━━━━━━━━

🦈 **АКУЛОВЫЕ (передняя зубчатая)**
🤸 Отжимания с широкой постановкой + планка
🔄 3–4×15–20, 2 раза/неделю

🦷 **ШЕЯ**
✅ Метод Хулло
✅ Наклоны с сопротивлением
🔄 10 раз в сторону, 3 подхода

🍬 **ЖЕВАТЕЛЬНЫЕ**
🍬 Резинка 30 мин/день (увеличение)
💆 Массаж кулаком 5 мин (уменьшение)

🏆 **РЕЗУЛЬТАТ:** рельефные мышцы, мощная шея"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ТЕЛО", data="body_main")]])
    
    elif data == "legs":
        text = """🦵 **НОГИ**
━━━━━━━━━━━━━━━━━━━

🏋️ **УПРАЖНЕНИЯ:**
• Приседания: 4×15
• Выпады: 3×12
• Подъём на носки: 4×20
• Болгарский сплит-присед: 3×10

📅 2 раза в неделю
🏆 РЕЗУЛЬТАТ: стройные сильные ноги"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ТЕЛО", data="body_main")]])
    
    elif data == "body_fat":
        text = """🔥 **ЖИРОВЫЕ ОТЛОЖЕНИЯ**
━━━━━━━━━━━━━━━━━━━

🏠 **УБРАТЬ ЖИР:**
🧂 Соль ≤2 г/день
💧 Вода 3 л/день
🚶 Кардио 30 мин/день
🛌 Сон на спине

🎯 **ЗОНЫ:**
• Живот: вакуум, планка
• Бока: наклоны
• Подбородок: жим языком

🏆 **РЕЗУЛЬТАТ:** сухое тело, видны мышцы"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ТЕЛО", data="body_main")]])
    
    elif data == "body_water":
        text = """💧 **ОБЕЗВОЖИВАНИЕ**
━━━━━━━━━━━━━━━━━━━

⚠️ **ПРИЗНАКИ:**
• Отёки под глазами
• Сухая кожа
• Усталый вид

✅ **РЕШЕНИЕ:**
💧 Вода: вес × 33 мл
🧂 Соль: 1–2 г/день
❄️ Холодная вода утром

🏆 **РЕЗУЛЬТАТ:** уходят отёки, кожа упругая"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ТЕЛО", data="body_main")]])
    
    # ============= КУРС =============
    elif data == "course_main":
        await event.edit("🧠 **КУРС 90 ДНЕЙ**\n\nВыбери блок:", buttons=get_course_keyboard())
    
    elif data == "course_1":
        text = """📅 **БЛОК 1 (ДНИ 1–30): ОСНОВА**
━━━━━━━━━━━━━━━━━━━

🥗 **ПИТАНИЕ:**
• Профицит 200–300 ккал
• Белок 1.8 г/кг
• Вода 3 л

🏋️ **УПРАЖНЕНИЯ:**
• Вакуум щёк: 50×30 сек
• Жим языком: 200×10 сек
• Осанка у стены: 10 мин

🧴 **УХОД:**
• Холодная вода утром/вечером
• Ретинол (через день вечером)

💪 **ТРЕНИРОВКИ:**
3 раза в неделю (базовые упражнения)

🎯 **ЦЕЛЬ:** заложить основу"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ КУРС", data="course_main")]])
    
    elif data == "course_2":
        text = """📅 **БЛОК 2 (ДНИ 31–60): УГЛУБЛЕНИЕ**
━━━━━━━━━━━━━━━━━━━

🥗 **ПИТАНИЕ:**
• Профицит 200–300 ккал
• Белок 2 г/кг

🏋️ **УПРАЖНЕНИЯ:**
• Добавить метод Хулло: 30 раз
• Улыбка с сопротивлением: 100 раз

🧴 **УХОД:**
• Добавить салициловую кислоту утром

💪 **ТРЕНИРОВКИ:**
4 раза в неделю

🎯 **ЦЕЛЬ:** углубление результата"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ КУРС", data="course_main")]])
    
    elif data == "course_3":
        text = """📅 **БЛОК 3 (ДНИ 61–90): ЗАКРЕПЛЕНИЕ**
━━━━━━━━━━━━━━━━━━━

🥗 **ПИТАНИЕ:**
• Поддерживающая калорийность (вес × 33)

🏋️ **УПРАЖНЕНИЯ (ПОДДЕРЖАНИЕ):**
• Вакуум: 30×30 сек
• Жим языком: 100×10 сек

🧴 **УХОД:**
• Поддерживающий режим

💪 **ТРЕНИРОВКИ:**
3 раза в неделю

🎯 **ЦЕЛЬ:** закрепить результат"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ КУРС", data="course_main")]])
    
    elif data == "course_results":
        text = """🏆 **РЕЗУЛЬТАТ ПОСЛЕ 90 ДНЕЙ**
━━━━━━━━━━━━━━━━━━━

✨ Внешность 9.0–9.5/10
🦴 Скулы, челюсть, подбородок — максимально чёткие
🧴 Кожа тонкая, сухая, без отёков
💪 Тело рельефное, плечи шире
🧘 Осанка идеальная
👕 Стиль подобран под тип
💪 Сила и выносливость выросли

🎯 **ЧТО ДАЛЬШЕ:**
• Поддерживающий режим
• Корректировка целей
• Углубление в профессионалах"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ КУРС", data="course_main")]])
    
    # ============= ТРЕНИРОВКИ =============
    elif data == "workout_main":
        await event.edit("💪 **ТРЕНИРОВКИ**\n\nВыбери группу мышц:", buttons=get_workout_keyboard())
    
    elif data == "workout_shark":
        text = """🦈 **АКУЛОВЫЕ МЫШЦЫ**
━━━━━━━━━━━━━━━━━━━

🤸 **УПРАЖНЕНИЯ:**
1. Отжимания с широкой постановкой рук (локти в стороны)
2. Планка с касанием плеча
3. Отжимания «алмаз»

📊 **ПРОГРАММА:**
3–4 подхода × 15–20 повторений
2 раза в неделю

🏆 **РЕЗУЛЬТАТ:** рельеф под мышками, как у пловцов"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ТРЕНИРОВКИ", data="workout_main")]])
    
    elif data == "workout_neck":
        text = """🦷 **ШЕЯ**
━━━━━━━━━━━━━━━━━━━

✅ **МЕТОД ХУЛЛО:**
1. Вдох носом на 70%
2. Задержать дыхание
3. Напрячь мышцы шеи спереди
4. Поднять кадык
5. Держать 20–30 сек
6. Медленно выдохнуть

✅ **НАКЛОНЫ ГОЛОВЫ С СОПРОТИВЛЕНИЕМ:**
• Рука на голову → давить рукой, головой сопротивляться
• 10 раз в каждую сторону, 3 подхода

🏆 **РЕЗУЛЬТАТ:** мощная шея, профиль хищника"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ТРЕНИРОВКИ", data="workout_main")]])
    
    elif data == "workout_jaw":
        text = """🍬 **ЖЕВАТЕЛЬНЫЕ МЫШЦЫ**
━━━━━━━━━━━━━━━━━━━

🍬 **УВЕЛИЧЕНИЕ:**
• Жевательная резинка (без сахара) — 30 мин/день
• Сжатие зубов с силой — 20×10 сек, отдых 5 сек

😌 **УМЕНЬШЕНИЕ:**
• Массаж кулаком: круговые движения от скулы к углу челюсти, сильно, до боли
• 5 мин утром и вечером
• Отказ от твёрдой пищи на 2–3 недели

🏆 **РЕЗУЛЬТАТ:** широкие жевательные мышцы или избавление от брылей"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ТРЕНИРОВКИ", data="workout_main")]])
    
    elif data in ["workout_chest", "workout_back", "workout_legs"]:
        texts = {
            "workout_chest": "💪 **ГРУДЬ**\n\n🏋️ УПРАЖНЕНИЯ:\n1. Отжимания от пола: 4×12\n2. Отжимания с широкой постановкой: 3×10\n3. Отжимания на брусьях (если есть): 3×8\n\n📅 2 раза/неделю\n🏆 РЕЗУЛЬТАТ: широкая грудь",
            "workout_back": "🔱 **СПИНА**\n\n🏋️ УПРАЖНЕНИЯ:\n1. Тяга в наклоне (с эспандером): 4×12\n2. Обратные отжимания: 3×10\n3. Супермен: 3×15\n\n📅 2 раза/неделю\n🏆 РЕЗУЛЬТАТ: широкая V-образная спина",
            "workout_legs": "🏋️ **НОГИ**\n\n🏋️ УПРАЖНЕНИЯ:\n1. Приседания: 4×15\n2. Выпады: 3×12\n3. Подъём на носки: 4×20\n4. Болгарский сплит-присед: 3×10\n\n📅 2 раза/неделю\n🏆 РЕЗУЛЬТАТ: стройные сильные ноги"
        }
        await event.edit(texts[data], buttons=[[KeyboardButtonCallback(text="⬅️ ТРЕНИРОВКИ", data="workout_main")]])
    
    # ============= СТИЛЬ =============
    elif data == "style_main":
        await event.edit("👕 **СТИЛЬ И ГАРДЕРОБ**\n\nВыбери раздел:", buttons=get_style_keyboard())
    
    elif data == "style_ecto":
        text = """🧬 **ДЛЯ ЭКТОМОРФА (худой, узкие плечи)**
━━━━━━━━━━━━━━━━━━━━━

✅ **ЧТО НАДЕВАТЬ:**
• Облегающие футболки и водолазки
• Слои (футболка + рубашка поверх, не застёгнутая)
• Тёмные тона (чёрный, тёмно-синий, серый)
• Горизонтальные полосы (визуально расширяют плечи)

❌ **ЧЕГО ИЗБЕГАТЬ:**
• Оверсайз (делает ещё более худым)
• Слишком широкие штаны
• Мятые ткани

🎯 **БАЗОВЫЕ ВЕЩИ:**
• 2–3 облегающие футболки
• 1 водолазка чёрная
• 1 кожаная куртка
• 1 худи тёмно-серое"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СТИЛЬ", data="style_main")]])
    
    elif data == "style_meso":
        text = """💪 **ДЛЯ МЕЗОМОРФА (атлетичный)**
━━━━━━━━━━━━━━━━━━━

✅ **ЧТО НАДЕВАТЬ:**
• Любая одежда, которая сидит по фигуре
• Подчёркивай плечи и спину
• Спортивный стиль

🎯 **БАЗОВЫЕ ВЕЩИ:**
• Футболки по фигуре
• Поло
• Спортивные штаны
• Кроссовки

👑 **ТВОЙ СТИЛЬ:** можешь позволить себе почти всё"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СТИЛЬ", data="style_main")]])
    
    elif data == "style_endo":
        text = """🏋️ **ДЛЯ ЭНДОМОРФА (склонен к полноте)**
━━━━━━━━━━━━━━━━━━━

✅ **ЧТО НАДЕВАТЬ:**
• Тёмные тона (чёрный, тёмно-синий, бордовый)
• Вертикальные линии (стройнят)
• Структурированные ткани (держат форму)

❌ **ЧЕГО ИЗБЕГАТЬ:**
• Горизонтальные полосы
• Светлые тона
• Очень облегающее

🎯 **БАЗОВЫЕ ВЕЩИ:**
• Тёмные джинсы прямого кроя
• Чёрная футболка
• Рубашка тёмных тонов
• Кожаная куртка"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СТИЛЬ", data="style_main")]])
    
    elif data == "style_basic":
        text = """👔 **БАЗОВЫЙ ГАРДЕРОБ**
━━━━━━━━━━━━━━━━━━━

👕 **ВЕРХ:**
• 2–3 футболки (белая, чёрная, серая) — облегающие
• 1 водолазка (чёрная, тонкая)
• 1 рубашка (белая, хлопок)
• 1 кожаная куртка (чёрная или коричневая)
• 1 худи (тёмно-серое или чёрное)

👖 **НИЗ:**
• 1 джинсы (синие, прямого кроя)
• 1 джинсы (чёрные)
• 1 брюки чинос (бежевые или серые)

👟 **ОБУВЬ:**
• Белые кроссовки (Adidas Stan Smith, Converse, Nike Air Force 1)
• Чёрные или белые кеды
• Ботинки (Timberland)

⌚ **АКСЕССУАРЫ:**
• Часы (минималистичные, металлические)
• Ремень (чёрный или коричневый)
• Очки (металлическая оправа, если нужно)

🚿 **ГЛАВНОЕ:** чистота, ухоженность, никаких пятен или дырок"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СТИЛЬ", data="style_main")]])
    
    elif data == "style_accessories":
        text = """⌚ **АКСЕССУАРЫ**
━━━━━━━━━━━━━━━━━━━

⏰ **ЧАСЫ:**
• Минималистичные, металлические
• Кожаный ремешок (классика)
• Стальные (Casio, Seiko, Orient)

💍 **УКРАШЕНИЯ (минимально):**
• Цепочка (серебро/золото, тонкая)
• Браслет (кожаный или металлический)
• Кольцо (1–2, не больше)

🕶️ **ОЧКИ:**
• Металлическая оправа (Wayfarer, Clubmaster)
• Авиаторы (для улицы)
• Круглые (под овальное лицо)

🧢 **ГОЛОВНЫЕ УБОРЫ:**
• Бейсболка (чёрная, серая)
• Вязаная шапка (зима)

🚿 **ГЛАВНОЕ:** не переборщи, максимум 3 аксессуара одновременно"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СТИЛЬ", data="style_main")]])
    
    elif data == "style_shoes":
        text = """👟 **ОБУВЬ**
━━━━━━━━━━━━━━━━━━━

🥾 **КРОССОВКИ (база):**
• Белые: Adidas Stan Smith, Converse, Nike Air Force 1
• Чёрные: Nike Air Max, Adidas Ultraboost
• Серые: New Balance 574

👞 **КЕДЫ:**
• Чёрные или белые
• Converse Chuck Taylor
• Vans Old Skool

👢 **БОТИНКИ:**
• Timberland (осень/зима)
• Челси (элегантные)
• Чёрные кожаные (универсал)

📌 **ПРАВИЛА:**
• Кроссовки должны быть ЧИСТЫМИ всегда
• Не ходить в одних и тех же каждый день
• Белые кроссовки — к одежде светлых тонов"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СТИЛЬ", data="style_main")]])
    
    # ============= ВОЛОСЫ =============
    elif data == "hair_main":
        await event.edit("💇 **ВОЛОСЫ**\n\nВыбери раздел:", buttons=get_hair_keyboard())
    
    elif data == "hair_type":
        text = """💇‍♂️ **ТИП ВОЛОС**
━━━━━━━━━━━━━━━━━━━

🧬 **ПРЯМЫЕ:**
• Гладкие, могут быть тонкими или толстыми
• Чаще жирнеют у корней

🌀 **ВОЛНИСТЫЕ:**
• Лёгкие волны (тип 2A, 2B, 2C)
• Могут пушиться

🐚 **КУДРЯВЫЕ:**
• Ярко выраженные спирали (тип 3A, 3B, 3C)
• Сухие, требуют увлажнения

🔘 **ЖЁСТКИЕ:**
• Плотные тугие завитки (тип 4A, 4B, 4C)
• Очень сухие

📌 **УХОД ПО ТИПУ:**
• Прямые: шампунь без сульфатов, лёгкий кондиционер
• Волнистые: плойка для объёма
• Кудрявые: кондиционер, несмываемка, диффузор
• Жёсткие: масла, увлажнение, не расчёсывать сухими"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ВОЛОСЫ", data="hair_main")]])
    
    elif data == "haircut":
        text = """✂️ **ПРИЧЁСКА ПО ФОРМЕ ЛИЦА**
━━━━━━━━━━━━━━━━━━━

○ **ОВАЛЬНОЕ:** любые причёски (от коротких до длинных)

● **КРУГЛОЕ:** объём на макушке, короткие бока, длинная чёлка набок

■ **КВАДРАТНОЕ:** короткая стрижка с объёмом на макушке, мягкие линии

📏 **ПРЯМОУГОЛЬНОЕ:** объём по бокам, чёлка до бровей, длина до подбородка

▼ **ТРЕУГОЛЬНОЕ:** объём на макушке, короткие бока, длинная чёлка

🔶 **РОМБОВИДНОЕ:** объём по бокам, мягкая чёлка, длина до подбородка

🌀 **ДЛЯ КУДРЯВЫХ:**
• Длина до середины шеи
• Чёлка до бровей
• Объём по бокам
• Не выбривать виски"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ВОЛОСЫ", data="hair_main")]])
    
    elif data == "hair_care":
        text = """🧴 **УХОД ЗА ВОЛОСАМИ**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
🚿 Мыть 2 раза в неделю (не чаще)
💆 Массаж кожи головы 5 мин/день
🚿 Контрастный душ (30 сек горячая, 30 сек холодная — 3–5 раз)
❌ Не расчёсывать мокрые волосы
🌬️ Фен на тёплом воздухе (не на максимуме)

🛒 **ЧТО КУПИТЬ:**
🧴 Шампунь без сульфатов
🧴 Кондиционер
🧴 Солевой спрей (для объёма)
🧴 Маска для волос (1 раз в неделю)
🧴 Масло для кончиков
🌀 Фен с диффузором (для кудрей)
🛏️ Шёлковая наволочка (меньше ломаются)

🏆 **РЕЗУЛЬТАТ:** здоровые, блестящие волосы"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ВОЛОСЫ", data="hair_main")]])
    
    elif data == "hair_curly":
        text = """🌀 **УКЛАДКА ДЛЯ КУДРЕЙ (2 минуты)**
━━━━━━━━━━━━━━━━━━━

⏱️ **ШАГИ:**
1. Помыть голову шампунем без сульфатов
2. Промокнуть полотенцем (не тереть!)
3. Нанести мусс или солевой спрей на влажные волосы
4. Сушить феном с диффузором (снизу вверх)
5. Кончики чуть подкрутить пальцами
6. Не расчёсывать после сушки, только пальцами

❌ **НЕЛЬЗЯ:**
• Расчёсывать сухие кудри
• Тереть полотенцем
• Спать на хлопковой наволочке (только шёлк)

🏆 **РЕЗУЛЬТАТ:** чёткие, упругие кудри без пушистости"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ВОЛОСЫ", data="hair_main")]])
    
    elif data == "hair_growth":
        text = """💊 **СРЕДСТВА ДЛЯ РОСТА ВОЛОС**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
🛢️ Касторовое масло — втирать в корни (3 раза/неделю, оставить на 2 часа)
🛢️ Репейное масло — усиливает рост
🧅 Луковый сок — втирать на 30 мин (запах выветривается за час)
💆 Массаж кожи головы щёткой — 5 мин/день

🛒 **КУПИТЬ:**
💊 Миноксидил (2% или 5%) — настоящий стимулятор роста
💊 Финастерид (только для мужчин) — блокирует выпадение
🧴 Сыворотка с ниацинамидом
🛡️ SPF для кожи головы (летом)

🏆 **РЕЗУЛЬТАТ:** активный рост, густота"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ВОЛОСЫ", data="hair_main")]])
    
    elif data == "hair_color":
        text = """🎨 **ОКРАШИВАНИЕ**
━━━━━━━━━━━━━━━━━━━

🧑🏻 **СВЕТЛЫЕ ТОНА:**
• Платиновый блонд (требует осветления)
• Пепельный (холодный оттенок)
• Золотистый (тёплый)

🖤 **ТЁМНЫЕ ТОНА:**
• Чёрный (графитовый)
• Тёмно-русый (натуральный)
• Шоколадный (коричневый)

🔥 **ЯРКИЕ:**
• Красный, бордовый, синий, фиолетовый
(только для смелых, быстро выцветают)

📌 **СОВЕТЫ:**
• Не окрашивай чаще 1 раза в месяц
• Используй безаммиачные краски
• После окрашивания — уход с кератином
• Мелирование — самый щадящий способ

👨‍🦳 **СЕДИНА:**
• Хна + басма (натурально)
• Краска с 100% закрашиванием
• Тонирующий шампунь (для поддержания)"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ВОЛОСЫ", data="hair_main")]])
    
    # ============= ЗУБЫ =============
    elif data == "teeth_main":
        await event.edit("🦷 **ЗУБЫ И УЛЫБКА**\n\nВыбери раздел:", buttons=get_teeth_keyboard())
    
    elif data == "teeth_brush":
        text = """🪥 **ПРАВИЛЬНАЯ ЧИСТКА**
━━━━━━━━━━━━━━━━━━━

⏰ **ЧАСТОТА:** 2 раза в день (утром и вечером)
⏱️ **ДЛИТЕЛЬНОСТЬ:** 2 минуты

🪥 **ТЕХНИКА:**
• Движения выметающие (от десны к краю зуба)
• Под углом 45° к десне
• Чистить каждый зуб отдельно
• Не забывать язык

🪢 **ЗУБНАЯ НИТЬ:**
• 1 раз в день (перед вечерней чисткой)
• Особенно между коренными зубами

🚿 **ОПОЛАСКИВАТЕЛЬ:**
• Без спирта
• После чистки

⚡ **ЭЛЕКТРИЧЕСКАЯ ЩЁТКА:**
• Чистит лучше в 10 раз
• Стоимость от 1000₽

🏆 **РЕЗУЛЬТАТ:** чистые зубы, свежее дыхание"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЗУБЫ", data="teeth_main")]])
    
    elif data == "teeth_white":
        text = """✨ **ОТБЕЛИВАНИЕ**
━━━━━━━━━━━━━━━━━━━

🏠 **ДОМА:**
🥄 Сода + лимон (аккуратно, абразивно)
🥥 Кокосовое масло (полоскать 10 мин)
🪥 Паста с активированным углём (1 раз в неделю)

🛒 **КУПИТЬ:**
🦷 Отбеливающие полоски (Crest, 3D White)
🦷 Капа + гель (Opalescence)
🦷 Паста с перекисью водорода

🏥 **У СТОМАТОЛОГА:**
• Кабинетное отбеливание (ZOOM) — 10 000–15 000₽
• Результат: на 8–10 тонов светлее
• Эффект: 1–3 года

⚠️ **НЕЛЬЗЯ:** при чувствительности, кариесе, беременным"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЗУБЫ", data="teeth_main")]])
    
    elif data == "teeth_pro":
        text = """🦷 **ПРОФЕССИОНАЛЬНАЯ ЧИСТКА**
━━━━━━━━━━━━━━━━━━━

🦷 **ЧТО ДЕЛАЮТ:**
• Ультразвук (снимает камень)
• AirFlow (пескоструй, убирает налёт)
• Полировка (щёткой + пастой)

💰 **СТОИМОСТЬ:** 3000–5000₽

📅 **ПЕРИОДИЧНОСТЬ:** 1 раз в 6 месяцев

✅ **ЗАЧЕМ:**
• Профилактика кариеса
• Убирает налёт от кофе и чая
• Свежее дыхание
• Зубы становятся гладкими и блестящими

⚠️ **ПОСЛЕ ПРОЦЕДУРЫ:**
• Не есть красящие продукты 2 дня
• Чистить зубы мягкой щёткой"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЗУБЫ", data="teeth_main")]])
    
    elif data == "teeth_floss":
        text = """🪢 **ЗУБНАЯ НИТЬ**
━━━━━━━━━━━━━━━━━━━

✅ **ЗАЧЕМ:**
• Убирает налёт между зубами (куда щётка не достаёт)
• Профилактика кариеса и пародонтита

⏰ **КОГДА:** 1 раз в день (лучше вечером)

📏 **ТЕХНИКА:**
1. Отмотать 30–40 см
2. Намотать на пальцы
3. Аккуратно завести между зубами
4. Движения вперёд-назад
5. Для каждого зуба — чистый участок нити

🪥 **ВИДЫ:**
• Вощёная (легче скользит)
• Невощёная (лучше чистит)
• С фтором (укрепляет)

💡 **ЛАЙФХАК:** флоссеры (держатели для нити) — удобнее для начинающих"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ ЗУБЫ", data="teeth_main")]])
    
    # ============= СОН =============
    elif data == "sleep_main":
        await event.edit("😴 **СОН И ВОССТАНОВЛЕНИЕ**\n\nВыбери раздел:", buttons=get_sleep_keyboard())
    
    elif data == "sleep_schedule":
        text = """⏰ **РЕЖИМ СНА**
━━━━━━━━━━━━━━━━━━━

🕐 **ИДЕАЛЬНОЕ ВРЕМЯ:**
• Ложись: 22:00–23:00
• Вставай: 06:00–07:00
• Длительность: 7–8 часов

📊 **ФАЗЫ СНА:**
• Засыпание: 10–20 мин
• Медленный сон: 70–90 мин (восстановление тела)
• Быстрый сон (REM): 10–20 мин (обработка информации)

✅ **ПРАВИЛА:**
• В одно и то же время каждый день
• Выходные без изменений
• Не спать днём больше 30 мин

💡 **СОВЕТЫ:**
• За час до сна без гаджетов
• Тёмная комната
• Прохлада (18–20°C)
• Тишина (беруши, если шумно)

🏆 **РЕЗУЛЬТАТ:** бодрость, ясность ума, хороший внешний вид"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СОН", data="sleep_main")]])
    
    elif data == "sleep_position":
        text = """🛌 **ЛУЧШАЯ ПОЗА ДЛЯ СНА**
━━━━━━━━━━━━━━━━━━━

✅ **НА СПИНЕ — ЛУЧШЕ ВСЕГО:**
• Мимические морщины не образуются
• Позвоночник в нейтральном положении
• Нет отёков на лице (голова выше тела)
• Минимум отёков под глазами

🟡 **НА БОКУ — ХОРОШО:**
• Уменьшает храп
• Но могут быть морщины на щеке и груди

❌ **НА ЖИВОТЕ — ПЛОХО:**
• Морщины на лице
• Нагрузка на шею и спину
• Затруднённое дыхание

🛏️ **ПОДУШКА:**
• Низкая (3–5 см) — для сна на спине
• Высокая — для сна на боку
• Ортопедическая — идеально

🏆 **РЕЗУЛЬТАТ:** нет отёков, свежий вид, здоровый позвоночник"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СОН", data="sleep_main")]])
    
    elif data == "sleep_routine":
        text = """📱 **ЧТО ДЕЛАТЬ ЗА ЧАС ДО СНА**
━━━━━━━━━━━━━━━━━━━

✅ **РИТУАЛ ПЕРЕД СНОМ:**

🕘 **ЗА 1 ЧАС:**
• Отложить телефон (синий свет подавляет мелатонин)
• Тёплый душ (помогает расслабиться)
• Тёплое молоко или травяной чай (ромашка, мята, мелисса)

🕤 **ЗА 30 МИНУТ:**
• Уход за кожей (чистка, увлажнение)
• Растяжка (5–10 мин)
• Медитация или дыхательные упражнения

🕙 **ПЕРЕД СНОМ:**
• Проветрить комнату
• Опустить шторы (полная темнота)
• Выключить все источники света
• Низкая подушка (3–5 см)

❌ **НЕЛЬЗЯ:**
• Есть за 2 часа до сна
• Алкоголь
• Кофеин (после 15:00)
• Яркий свет

🏆 **РЕЗУЛЬТАТ:** быстрое засыпание, глубокий сон"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СОН", data="sleep_main")]])
    
    elif data == "sleep_melatonin":
        text = """💊 **МЕЛАТОНИН**
━━━━━━━━━━━━━━━━━━━

🌙 **ЧТО ЭТО:**
Гормон сна, регулирует циркадные ритмы

✅ **КОГДА ПРИНИМАТЬ:**
• Проблемы с засыпанием
• Смена часовых поясов
• Работа в ночную смену
• Бессонница

💊 **ДОЗИРОВКА:**
• Начинать с 1 мг
• Максимум 3–5 мг
• Принимать за 30–60 мин до сна

⏰ **КУРС:**
• Не более 4 недель без перерыва
• После курса — перерыв 1–2 недели

⚠️ **ПОБОЧНЫЕ ЭФФЕКТЫ:**
• Сонливость утром
• Головная боль
• Яркие сны

🛒 **ГДЕ КУПИТЬ:**
• В аптеке (без рецепта)
• Стоимость: 300–800₽

🏆 **РЕЗУЛЬТАТ:** быстрое засыпание, здоровый сон"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ СОН", data="sleep_main")]])
    
    # ============= ОСАНКА =============
    elif data == "posture_main":
        text = """🧘 **ОСАНКА**
━━━━━━━━━━━━━━━━━━━

🧍‍♂️ **ПРАВИЛЬНАЯ ОСАНКА:**
• Подбородок параллельно полу
• Плечи расправлены и опущены
• Лопатки сведены вместе
• Живот подтянут
• Ягодицы напряжены
• Колени прямые, но не заблокированы

🏠 **УПРАЖНЕНИЕ «У СТЕНЫ» (10 мин/день):**
Встань спиной к стене, касаясь:
1. Затылком (не запрокидывая голову)
2. Лопатками (сведи их вместе)
3. Ягодицами
4. Пятками

Руки вдоль тела. Стой 10 минут без перерыва.

🚶 **В ТЕЧЕНИЕ ДНЯ:**
• Представляй, что за макушку тянут вверх
• Плечи назад, подбородок приподнят
• Не сутулиться

🏋️ **УПРАЖНЕНИЯ:**
• Планка (1 мин)
• Лодочка (3×15 сек)
• Растяжка грудных мышц

🏆 **РЕЗУЛЬТАТ:** рост выше на 1–3 см, уверенный вид, здоровье спины"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]])
    
    # ============= ПРОГРАММА НА СЕГОДНЯ =============
    elif data == "today":
        text = """📋 **ПРОГРАММА НА СЕГОДНЯ**
━━━━━━━━━━━━━━━━━━━

☀️ **УТРО (15 мин):**
🥶 Холодная вода на лицо (2 мин)
🫧 Вакуум щёк — 50×30 сек
👅 Жим языком — 200×10 сек
💪 Улыбка с сопротивлением — 100 раз
🦴 Костяшки под скулой — 3 мин
🧴 Ретинол (через день) + увлажняющий крем

😋 **ПИТАНИЕ ВЕСЬ ДЕНЬ:**
🥗 Калории: посчитай в калькуляторе
💧 Вода: твоя норма в пункте «ВОДА»
🧂 Соль ≤ 2 г

🚶 **В ТЕЧЕНИЕ ДНЯ:**
🧘 Осанка (контроль постоянно)
🍬 Жевательная резинка — 30 мин

🌙 **ВЕЧЕР (10 мин):**
🥶 Холодная вода на лицо (2 мин)
🧴 Увлажняющий крем
🧘 Осанка у стены — 10 мин
🛌 Сон на спине (низкая подушка)

🔥 **ПРОГРЕСС:** записывай изменения каждую неделю!"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]])
    
    # ============= VIP СОВЕТЫ =============
    elif data == "vip_tips":
        text = """⭐ **VIP СОВЕТЫ**
━━━━━━━━━━━━━━━━━━━

🥗 **ПИТАНИЕ:**
• Ешь каждые 3–4 часа
• Белок в каждый приём пищи
• Пей воду за 20 мин до еды
• Добавь клетчатку (овощи, зелень)

💪 **ТРЕНИРОВКИ:**
• Разминка 5–10 мин
• Техника важнее веса
• Отдых между подходами 60–90 сек
• Прогрессия нагрузок (увеличивай вес)

💧 **ВОДА:**
• 30 мл на 1 кг веса
• Стакан сразу после пробуждения
• Не пить во время еды
• Лимон или огурец для вкуса

😴 **СОН:**
• 7–8 часов
• Ложись до 23:00
• За час до сна без гаджетов
• Тёмная комната, прохлада (18–20°C)

🧘 **ОСАНКА:**
• Стенка 10 мин/день
• Контроль в течение дня
• Представляй, что за макушку тянут вверх
• Плечи назад, подбородок приподнят

🏆 **ЧЕЛЛЕНДЖИ:**
• 30 дней прищура
• 90 дней мьюинга
• 30 дней вакуума
• 30 дней ухода за кожей

📞 **VIP КУРС (индивидуально):**
• План питания под тебя — 5000 ₽
• Поддержка нутрициолога — 2000 ₽/мес
• Готовое меню на неделю — 1000 ₽
• Тренировочный план — 3000 ₽

💎 **ПРЕМИУМ ДОСТУП (150 ₽/мес):**
• Все функции бота
• Обновления
• Приоритетная поддержка

🔥 **СЕКРЕТ УСПЕХА:**
Маленькие шаги каждый день. Не пропускай. Веди дневник. Фоткай прогресс каждую неделю. Через 90 дней ты не узнаешь себя в зеркале.

📞 **ПОДДЕРЖКА:** @hardmaxxer_support"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]])
    
    # ============= ПОМОЩЬ =============
    elif data == "help":
        text = """❓ **ПОМОЩЬ**
━━━━━━━━━━━━━━━━━━━

📌 **КАК ПОЛЬЗОВАТЬСЯ:**
1. Нажимай на кнопки меню
2. Выбирай нужный раздел
3. Следуй инструкциям

📊 **ГЛАВНЫЕ РАЗДЕЛЫ:**
• Мой профиль — твои данные
• Калькулятор КБЖУ — нормы
• Рацион питания — меню на день
• Вода — контроль и режим
• Тип внешности — анализ
• Курс 90 дней — план действий
• Тренировки — упражнения
• Стиль — гардероб
• Лицо — 12 зон проработки
• Тело — мышцы и осанка
• Волосы — уход и причёска
• Зубы — гигиена и отбеливание
• Сон — режим и восстановление

✏️ **ИЗМЕНИТЬ ДАННЫЕ:**
/edit_profile вес 75
/edit_profile рост 175
/edit_profile возраст 30
/edit_profile пол мужской
/edit_profile кожа сухая
/edit_profile волосы прямые

❓ **ВОПРОСЫ И ПОДДЕРЖКА:**
@hardmaxxer_support

👑 **НАЧНИ ТРАНСФОРМАЦИЮ ПРЯМО СЕЙЧАС!**"""
        await event.edit(text, buttons=[[KeyboardButtonCallback(text="⬅️ НАЗАД", data="main")]])

async def main():
    await client.start(bot_token=BOT_TOKEN)
    print("👑 HARDDMAXXER запущен")
    print("📊 Бот готов к работе")
    await client.run_until_disconnected()

asyncio.run(main())

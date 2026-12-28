from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

MINI_APP_URL = "https://t.me/mproductiontjbot/app"


def main_menu():
    kb_list = [
        [KeyboardButton(text="⭐️ Premium канал"), KeyboardButton(text="📢 Телеграм канал")],
        [KeyboardButton(text="📊 Тарофаи ман"), KeyboardButton(text="🆘 Дастгирии техникӣ")]
    ]
    return ReplyKeyboardMarkup(
        keyboard=kb_list,
        resize_keyboard=True, # Обязательно! Чтобы кнопки были маленькими
        persistent=True       # Обязательно для aiogram 3.x! Чтобы меню не скрывалось само
    )

def admin_menu():
    kb_list = [
        [KeyboardButton(text="📈 Статистика (Excel)"), KeyboardButton(text="🟢 Фаъолон (Excel)")],
        [KeyboardButton(text="📢 Рассылка"), KeyboardButton(text="● Ташрифоти обуначиен")]
    ]
    return ReplyKeyboardMarkup(keyboard=kb_list, resize_keyboard=True)

def subscriber_manage_kb(user_id: int, is_banned: bool):
    ban_btn = (
        InlineKeyboardButton(text="🔓 Разбан (Бот + Канал)", callback_data=f"adm_unban:{user_id}", style="success")
        if is_banned
        else InlineKeyboardButton(text="🚫 Бан (Бот + Канал)", callback_data=f"adm_ban:{user_id}", style="danger")
    )
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="➕ Иловаи рӯз", callback_data=f"adm_add_days:{user_id}", style="primary"),
            InlineKeyboardButton(text="➖ Кам кардани рӯз", callback_data=f"adm_sub_days:{user_id}")
        ],
        [
            InlineKeyboardButton(text="🗑 Нест кардани обуна", callback_data=f"adm_del_sub:{user_id}", style="danger")
        ],
        [
            InlineKeyboardButton(text="👤 Корбар", url=f"tg://user?id={user_id}")
        ],
        [ban_btn],
        [
            InlineKeyboardButton(text="🔎 Дигар ID", callback_data="adm_sub_search"),
            InlineKeyboardButton(text="❌ Пӯшидан", callback_data="adm_sub_close")
        ]
    ])

def subscriber_action_back_kb(user_id: int):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Ба маълумоти корбар", callback_data=f"adm_user_card:{user_id}")],
        [InlineKeyboardButton(text="❌ Бекор кардан", callback_data="adm_sub_close")]
    ])

def tariffs_kb():
    inline_kb = [
        [
            InlineKeyboardButton(
                text="4 рӯз: 9 TJS",
                callback_data="sub_2d",
                style="primary",
                icon_custom_emoji_id="5359717691865201247"
            )
        ],
        [
            InlineKeyboardButton(
                text="1 моҳ: 29 TJS",
                callback_data="sub_1",
                style="primary",
                icon_custom_emoji_id="5359717691865201247",
            )
        ],
        [
            InlineKeyboardButton(
                text="⚙️Сохтани Тарофа",
                url=MINI_APP_URL,
                icon_custom_emoji_id="5192946096036400795",
            )
        ],
        # [InlineKeyboardButton(text="1 ҳафта: 19 TJS", callback_data="sub_7d")],
        # [InlineKeyboardButton(text="3 моҳ: 117 TJS", callback_data="sub_3")],
        # [InlineKeyboardButton(text="6 моҳ: 192 TJS", callback_data="sub_6")],
        # [InlineKeyboardButton(text="12 моҳ: 342 TJS", callback_data="sub_12")],
        [InlineKeyboardButton(text="📝 Руйхати филмҳо", url="https://t.me/mproduction_tj", style="success")],
        [InlineKeyboardButton(text="⬅️ Ба қафо", callback_data="back_to_main")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb)

def payment_back_kb():
    inline_kb = [
        [
            InlineKeyboardButton(text="⬅️ Ба тарифҳо", callback_data="back_to_tariffs"),
            InlineKeyboardButton(text="🏠 Меню", callback_data="back_to_main")
        ]
    ]
    return InlineKeyboardMarkup(inline_keyboard=inline_kb)

def back_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Ба қафо", callback_data="back_to_main")]
    ])

def receipt_admin_kb(user_id: int, tariff_key: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👤 Корбар", url=f"tg://user?id={user_id}")],
        [
            InlineKeyboardButton(text="✅ Тасдиқ", callback_data=f"app:{tariff_key}:{user_id}"),
            InlineKeyboardButton(text="✏️ Иваз кардани тарофа", callback_data=f"pick_tariff:{user_id}"),
        ],
        [
            InlineKeyboardButton(text="❌ Рад кардан", callback_data=f"decline_{user_id}"),
            InlineKeyboardButton(text="🚫 Брак (блок чек)", callback_data=f"fraud:{user_id}"),
        ],
    ])

def receipt_tariff_picker_kb(user_id: int, tariffs: dict):
    rows = []
    for key, info in tariffs.items():
        rows.append([
            InlineKeyboardButton(
                text=f"✅ {info['label']} ({info['price']} TJS)",
                callback_data=f"app:{key}:{user_id}",
            )
        ])
    rows.append([
        InlineKeyboardButton(text="7 рӯз", callback_data=f"app_days:7:{user_id}"),
        InlineKeyboardButton(text="14 рӯз", callback_data=f"app_days:14:{user_id}"),
        InlineKeyboardButton(text="90 рӯз", callback_data=f"app_days:90:{user_id}"),
    ])
    rows.append([
        InlineKeyboardButton(text="✍️ Рӯзи дастӣ", callback_data=f"custom_days:{user_id}"),
        InlineKeyboardButton(text="⬅️ Бозгашт", callback_data=f"cancel_pick:{user_id}"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=rows)

def subscriber_search_cancel_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="❌ Бекор кардан", callback_data="adm_sub_close")]
    ])

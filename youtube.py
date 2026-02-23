import telebot
from telebot import types
import time

TOKEN = '8697693044:AAGCiN3taYsp84_QEuKZ8uqTXkOQxoq8tg8'
bot = telebot.TeleBot(TOKEN)

# Genişləndirilmiş Qlobal Lüğət
LANGS = {
    'en': {
        'title': '🌐 GLOBAL USER PROFILE',
        'name': 'Name', 'id': 'User ID', 'user': 'User', 'bot': 'Robot',
        'premium': 'Premium Status', 'lang': 'System Language',
        'yes': 'Active 🌟', 'no': 'Standard ❌', 'none': 'Not set',
        'btn_profile': '👤 Open Profile', 'btn_share': '📢 Share Info'
    },
    'az': {
        'title': '🌐 QLOBAL İSTİFADƏÇİ PROFİLİ',
        'name': 'Ad', 'id': 'İstifadəçi ID', 'user': 'İstifadəçi', 'bot': 'Robot',
        'premium': 'Premium Statusu', 'lang': 'Sistem Dili',
        'yes': 'Aktiv 🌟', 'no': 'Standart ❌', 'none': 'Təyin edilməyib',
        'btn_profile': '👤 Profili Aç', 'btn_share': '📢 Məlumatı Paylaş'
    },
    'tr': {
        'title': '🌐 KÜRESEL KULLANICI PROFİLİ',
        'name': 'İsim', 'id': 'Kullanıcı ID', 'user': 'Kullanıcı', 'bot': 'Robot',
        'premium': 'Premium Durumu', 'lang': 'Sistem Dili',
        'yes': 'Aktif 🌟', 'no': 'Standart ❌', 'none': 'Yok',
        'btn_profile': '👤 Profili Aç', 'btn_share': '📢 Bilgiyi Paylaş'
    },
    'ru': {
        'title': '🌐 ГЛОБАЛЬНЫЙ ПРОФИЛЬ ПОЛЬЗОВАТЕЛЯ',
        'name': 'Имя', 'id': 'ID пользователя', 'user': 'Пользователь', 'bot': 'Робот',
        'premium': 'Премиум Статус', 'lang': 'Язык системы',
        'yes': 'Активен 🌟', 'no': 'Стандарт ❌', 'none': 'Нету',
        'btn_profile': '👤 Открыть профиль', 'btn_share': '📢 Поделиться'
    }
}

def get_text(lang_code, key):
    l = lang_code if lang_code in LANGS else 'en'
    return LANGS[l][key]

@bot.message_handler(commands=['start', 'me', 'info'])
def get_info(message):
    user = message.from_user
    l = user.language_code if user.language_code else 'en'
    
    # Premium və Status məntiqi
    is_premium = get_text(l, 'yes') if user.is_premium else get_text(l, 'no')
    status = get_text(l, 'bot') if user.is_bot else get_text(l, 'user')
    username = f"@{user.username}" if user.username else get_text(l, 'none')

    # Dizayn quruluşu
    response = (
        f"✨ **{get_text(l, 'title')}** ✨\n"
        f"»»-----------►\n\n"
        f"👤 **{get_text(l, 'name')}:** `{user.first_name}`\n"
        f"🆔 **{get_text(l, 'id')}:** `{user.id}`\n"
        f"🔗 **Username:** {username}\n"
        f"💎 **{get_text(l, 'premium')}:** {is_premium}\n"
        f"🌍 **{get_text(l, 'lang')}:** `{l.upper()}`\n"
        f"🛡️ **Status:** {status}\n\n"
        f"»»-----------►\n"
        f"📅 _Generated on: {time.strftime('%Y-%m-%d %H:%M:%S')}_"
    )

    # İnline Düymələr
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn_p = types.InlineKeyboardButton(get_text(l, 'btn_profile'), url=f"tg://user?id={user.id}")
    btn_s = types.InlineKeyboardButton(get_text(l, 'btn_share'), switch_inline_query=f"ID: {user.id}")
    markup.add(btn_p, btn_s)

    try:
        photos = bot.get_user_profile_photos(user.id)
        if photos.total_count > 0:
            bot.send_photo(
                message.chat.id, 
                photos.photos[0][-1].file_id, 
                caption=response, 
                parse_mode="Markdown", 
                reply_markup=markup
            )
        else:
            bot.send_message(message.chat.id, response, parse_mode="Markdown", reply_markup=markup)
    except Exception:
        bot.send_message(message.chat.id, response, parse_mode="Markdown", reply_markup=markup)

print("🚀 Umud's Global Bot is flying...")
bot.infinity_polling()
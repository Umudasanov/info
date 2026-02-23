import telebot
from telebot import types
import time

TOKEN = '8697693044:AAGCiN3taYsp84_QEuKZ8uqTXkOQxoq8tg8'
bot = telebot.TeleBot(TOKEN)

# Öz username-ini bura yaz
OWNER_USERNAME = "umudhasanovtm" 

LANGS = {
    'en': {
        'title': '<b>🌐 GLOBAL USER PROFILE</b>',
        'name': 'Name', 'id': 'User ID', 'user': 'User', 'bot': 'Robot',
        'premium': 'Premium Status', 'lang': 'System Language',
        'yes': 'Active 🌟', 'no': 'Standard ❌', 'none': 'Not set',
        'btn_profile': '👤 Open Profile', 'btn_share': '📢 Share Info',
        'btn_support': '👨‍💻 Support / Developer',
        'footer': 'Developed by @' + OWNER_USERNAME
    },
    'az': {
        'title': '<b>🌐 QLOBAL İSTİFADƏÇİ PROFİLİ</b>',
        'name': 'Ad', 'id': 'İstifadəçi ID', 'user': 'İstifadəçi', 'bot': 'Robot',
        'premium': 'Premium Statusu', 'lang': 'Sistem Dili',
        'yes': 'Aktiv 🌟', 'no': 'Standart ❌', 'none': 'Təyin edilməyib',
        'btn_profile': '👤 Profili Aç', 'btn_share': '📢 Məlumatı Paylaş',
        'btn_support': '👨‍💻 Dəstək / Hazırlayan',
        'footer': 'Müəllif: @' + OWNER_USERNAME
    },
    'tr': {
        'title': '<b>🌐 KÜRESEL KULLANICI PROFİLİ</b>',
        'name': 'İsim', 'id': 'Kullanıcı ID', 'user': 'Kullanıcı', 'bot': 'Robot',
        'premium': 'Premium Durumu', 'lang': 'Sistem Dili',
        'yes': 'Aktif 🌟', 'no': 'Standart ❌', 'none': 'Yok',
        'btn_profile': '👤 Profili Aç', 'btn_share': '📢 Bilgiyi Paylaş',
        'btn_support': '👨‍💻 Destek / Geliştirici',
        'footer': 'Geliştirici: @' + OWNER_USERNAME
    }
}

def get_text(lang_code, key):
    l = lang_code if lang_code in LANGS else 'en'
    return LANGS[l][key]

@bot.message_handler(commands=['start', 'me', 'info'])
def get_info(message):
    user = message.from_user
    l = user.language_code if user.language_code else 'en'
    
    is_premium = get_text(l, 'yes') if user.is_premium else get_text(l, 'no')
    status = get_text(l, 'bot') if user.is_bot else get_text(l, 'user')
    username = f"@{user.username}" if user.username else get_text(l, 'none')

    # HTML Formatı ilə daha stabil dizayn
    response = (
        f"{get_text(l, 'title')}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n\n"
        f"👤 <b>{get_text(l, 'name')}:</b> <code>{user.first_name}</code>\n"
        f"🆔 <b>{get_text(l, 'id')}:</b> <code>{user.id}</code>\n"
        f"🔗 <b>Username:</b> {username}\n"
        f"💎 <b>{get_text(l, 'premium')}:</b> {is_premium}\n"
        f"🌍 <b>{get_text(l, 'lang')}:</b> <code>{l.upper()}</code>\n"
        f"🛡️ <b>Status:</b> {status}\n\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"©️ {get_text(l, 'footer')}\n"
        f"🕒 <i>Time: {time.strftime('%H:%M:%S')}</i>"
    )

    markup = types.InlineKeyboardMarkup(row_width=2)
    btn_p = types.InlineKeyboardButton(get_text(l, 'btn_profile'), url=f"tg://user?id={user.id}")
    btn_s = types.InlineKeyboardButton(get_text(l, 'btn_share'), switch_inline_query=f"My ID: {user.id}")
    btn_support = types.InlineKeyboardButton(get_text(l, 'btn_support'), url=f"https://t.me/{OWNER_USERNAME}")
    
    markup.add(btn_p, btn_s)
    markup.add(btn_support)

    try:
        photos = bot.get_user_profile_photos(user.id)
        if photos.total_count > 0:
            bot.send_photo(message.chat.id, photos.photos[0][-1].file_id, caption=response, parse_mode="HTML", reply_markup=markup)
        else:
            bot.send_message(message.chat.id, response, parse_mode="HTML", reply_markup=markup)
    except Exception as e:
        # Hər hansı xəta olsa, formatlamasız göndər ki, bot dayanmasın
        bot.send_message(message.chat.id, response, parse_mode="HTML", reply_markup=markup)

if __name__ == "__main__":
    bot.infinity_polling()

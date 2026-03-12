import telebot
from telebot import types
from telebot.types import WebAppInfo
import random
import os
import webbrowser
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

bot = telebot.TeleBot('7633855704:AAGNeyEQDGq2E91brC7eeeqMdyzm5xYf2R8', parse_mode=None)
states = {}

START = range(1)


markup=types.InlineKeyboardMarkup(row_width=2)
btn1 = InlineKeyboardButton('Проблемы', callback_data='prob') 
btn2 = InlineKeyboardButton('Другое', callback_data='dry')
btn3 = InlineKeyboardButton('Срочный вызов', callback_data='extra')
btn4 = InlineKeyboardButton('Горячая линия службы Академии', callback_data='extra1')
markup.add(btn1, btn2, btn3, btn4)

prob = types.InlineKeyboardMarkup(row_width=2)
btn1 = types.InlineKeyboardButton('Тревога', callback_data='trev')
btn2 = types.InlineKeyboardButton('Страхи', callback_data='strax')
btn3 = types.InlineKeyboardButton('Проблемы со сном', callback_data='son')
btn4 = types.InlineKeyboardButton('Самооценка', callback_data='ocenka')
btn5 = types.InlineKeyboardButton('Другие проблемы', callback_data='drp')
back = types.InlineKeyboardButton('Вернуться назад', callback_data='Menu')
prob.add(btn1, btn2, btn3, btn4, btn5)
prob.add(back)

trev = types.InlineKeyboardMarkup(row_width=2)
btn1 = types.InlineKeyboardButton('Вечная осторожность ко всему', web_app=WebAppInfo('https://graph.org/Vechnaya-ostorozhnost-ko-vsemu-06-21'))
btn2 = types.InlineKeyboardButton('Постоянное чувство тревоги', callback_data='potom')
btn3 = types.InlineKeyboardButton('Панические атаки', web_app=WebAppInfo('https://graph.org/Panicheskaya-ataka-06-02'))
back = types.InlineKeyboardButton('Вернуться назад', callback_data='back2')
trev.add(btn1,btn2,btn3)
trev.add(back)

strax = types.InlineKeyboardMarkup(row_width=2)
btn1 = types.InlineKeyboardButton('Социофобия', callback_data='potom')
btn2 = types.InlineKeyboardButton('Страх отказывать людям', callback_data='potom')
btn3 = types.InlineKeyboardButton('Страх быть отвергнутым', callback_data='potom')
btn4 = types.InlineKeyboardButton('Боязнь проблем и трудностей', callback_data='potom')
btn5 = types.InlineKeyboardButton('Боязнь сделать что-то не так ', callback_data='potom')
btn6 = types.InlineKeyboardButton('Боязнь будущего', callback_data='potom')
back = types.InlineKeyboardButton('Вернуться назад', callback_data='back2')
strax.add(btn1, btn2, btn3, btn4, btn5, btn6)
strax.add(back)

son = types.InlineKeyboardMarkup(row_width=2)
btn1 = types.InlineKeyboardButton('Бессоница', callback_data='potom')
btn2 = types.InlineKeyboardButton('Ночные кошмары', callback_data='potom')
btn3 = types.InlineKeyboardButton('Не могу проснуться утром', callback_data='potom')
btn4 = types.InlineKeyboardButton('Прерывистый сон', callback_data='potom')
back = types.InlineKeyboardButton('Вернуться назад', callback_data='back2')
son.add(btn1,btn2,btn3,btn4,back)

ocenka = types.InlineKeyboardMarkup(row_width=2)
btn1 = types.InlineKeyboardButton('Отсутствие уверенности в себе', callback_data='potom')
btn2 = types.InlineKeyboardButton('Проблемы с личными/чужими границами', callback_data='potom')
btn3 = types.InlineKeyboardButton('Чрезмерная самокритика', callback_data='potom')
btn4 = types.InlineKeyboardButton('Перфекционизм', callback_data='potom')
back = types.InlineKeyboardButton('Вернуться назад', callback_data='back2')
ocenka.add(btn1,btn2,btn3,btn4,back)

drp = types.InlineKeyboardMarkup(row_width=2)
btn1 = types.InlineKeyboardButton('Потеря близкого человека', web_app=WebAppInfo('https://telegra.ph/Poterya-blizkogo-cheloveka-06-02-2'))
btn2 = types.InlineKeyboardButton('Лень', web_app=WebAppInfo('https://graph.org/Len-06-21'))
btn3 = types.InlineKeyboardButton('Хроническая усталость', web_app=WebAppInfo('https://graph.org/Hronicheskaya-ustalost-pochemu-ty-ustayosh-dazhe-kogda-nichego-ne-delaesh-06-21'))
btn4 = types.InlineKeyboardButton('Отсутствие мотивации', web_app=WebAppInfo('https://graph.org/Otsutstvie-motivacii-06-21'))
btn5 = types.InlineKeyboardButton('Эмоциональное выгорание', web_app=WebAppInfo('https://graph.org/EHmocionalnoe-vygoranie-06-21'))
back = types.InlineKeyboardButton('Вернуться назад', callback_data='back2')
drp.add(btn1, btn2, btn3, btn4, btn5)
drp.add(back)

dry=types.InlineKeyboardMarkup(row_width=2)
btn1 = InlineKeyboardButton('Предложить тему', callback_data='tema')
btn2 = InlineKeyboardButton('Связь с психологом', callback_data='psix')
btn3 = InlineKeyboardButton('Знак дня', callback_data='znak')
back = InlineKeyboardButton('Вернуться назад', callback_data='dryb')
dry.add(btn1, btn2, btn3)
dry.add(back)

psix = types.InlineKeyboardMarkup(row_width=2)
btn1 = InlineKeyboardButton('Анонимный чат', callback_data='anon')
btn2 = InlineKeyboardButton('Контакты психологов колледжа', callback_data='kontakt')
back = InlineKeyboardButton('Вернуться назад', callback_data='psixb')
psix.add(btn1, btn2)
psix.add(back)

kontakt = types.InlineKeyboardMarkup(row_width=2)
btn1 = types.InlineKeyboardButton(text='Бахирева София Михайловна', callback_data='Sofia')
btn2 = types.InlineKeyboardButton(text='Утюгина Татьяна Александровна', callback_data="Tat")
btn3 = types.InlineKeyboardButton(text='Галич Иван Анатольевич', callback_data='Ivan')
btn4 = types.InlineKeyboardButton(text='Утнасунов Алтын Станиславович', callback_data="Stas")
btn5 = types.InlineKeyboardButton(text='Иванишко Марина Юрьевна', callback_data="Marina")
back = types.InlineKeyboardButton(text='Вернуться назад', callback_data="kontaktb")
kontakt.add(btn1, btn2, btn3, btn4, btn5)
kontakt.add(back)

life = types.InlineKeyboardMarkup(row_width=1)
btn1 = types.InlineKeyboardButton(text='❤', callback_data='znak')
btn2 = types.InlineKeyboardButton(text='Вернуть меню', callback_data='psixb' )
life.add(btn1,btn2)

tema1 = types.InlineKeyboardMarkup(row_width=1)
btn1 = types.InlineKeyboardButton(text="📩", callback_data='tema1')
tema1.add(btn1)

@bot.message_handler(commands=['start'])
def start(message):
    start=types.InlineKeyboardMarkup(row_width=1)
    btn1 = InlineKeyboardButton("Меню", callback_data='Menu')
    start.add(btn1)
    bot.send_message(message.chat.id, 'Привет! Этот бот создан для помощи и поддержи студентов с их проблемами. Здесь ты сможешь анонимно узнать, как можно справиться с проблемами и также пообщаться с психологами нашего колледжа.\n\nP.S. Данный бот является лишь вспомогательным инструментом для ознакомления: как помочь себе в трудную минуту. Если ты чувствуешь, что тебе нужна помощь, можешь обратиться к психологам нашего колледжа или другим специалистам.\n\nP.S. x2 если у вас включена темная тема ТГ лучше включить светлую - для корректного отображения текстового материала по проблемам.', reply_markup=start)


already_asked = False

@bot.callback_query_handler(func=lambda call: True)
def answer(call):
    if call.data == "Menu":
        bot.send_message(call.message.chat.id, text="Выберите интересующий вас раздел", reply_markup=markup)
    elif call.data == "potom":
        bot.send_message(call.message.chat.id, text="Данный раздел находиться в разработке⚒️")
    elif call.data == "drp":
        bot.send_message(call.message.chat.id, text="Выберите проблему", reply_markup=drp)
    elif call.data == "ocenka":
        bot.send_message(call.message.chat.id, text="Выберите проблему", reply_markup=ocenka)
    elif call.data == "son":
        bot.send_message(call.message.chat.id, text="Выберите проблему", reply_markup=son)
    elif call.data == "strax":
        bot.send_message(call.message.chat.id, text="Выберите проблему", reply_markup=strax)
    elif call.data == "trev":
        bot.send_message(call.message.chat.id, text="Выберите проблему", reply_markup=trev)
    elif call.data == 'back2':
        bot.send_message(call.message.chat.id, text="Вы вернулись назад", reply_markup=prob)
    elif call.data == 'prob':
        bot.send_message(call.message.chat.id, text="Выберите тему", reply_markup=prob)
    elif call.data == "dry":
        bot.send_message(call.message.chat.id, text="Выберите интересующий ваш раздел", reply_markup=dry)
    elif call.data == 'tema':
        global already_asked
        if not already_asked:
         bot.send_message(call.message.chat.id, text="Нажмите и напишите вашу проблему", reply_markup=tema1)
        elif already_asked:
         bot.send_message(call.message.chat.id, text="Вы уже отправляли проблему.")
    elif call.data == "tema1":
        @bot.message_handler(func=lambda message: True)
        def handle_message(message):
           global already_asked
           if not already_asked:
            bot.send_message(-4894505442, f'Новое сообщение от пользователя {message.from_user.username}: {message.text}')
            bot.send_message(call.message.chat.id, text='Ваша проблема отправлена.\nМожно отправлять 1 проблему раз в день.')
            already_asked = True
          
          
    elif call.data == "psixb":
        bot.send_message(call.message.chat.id, text="Вы вернусь назад", reply_markup=dry)
    elif call.data == "dryb":
        bot.send_message(call.message.chat.id, text="Вы вернулись назад", reply_markup=markup)
    elif call.data == "psix":
        bot.send_message(call.message.chat.id, text="Выберите как хотите связаться с психологом", reply_markup=psix)
    elif call.data == "anon":
        bot.send_message(call.message.chat.id, text="Данный раздел находиться в разработке⚒️", reply_markup=psix)
    elif call.data == "kontaktb":
        bot.send_message(call.message.chat.id, text="Вы вернулись назад", reply_markup=psix)
    elif call.data == "kontakt":
        bot.send_message(call.message.chat.id, text="Выберите психолога", reply_markup=kontakt)
    elif call.data == "Sofia":
        bot.send_message(call.message.chat.id, text='Должность: Психолог отделения ИТ')
        bot.send_message(call.message.chat.id, text='Почта для связи: bakhireva-sm@ranepa.ru')
        photo = open('Психологи/3.jpg', 'rb')
        bot.send_photo(call.message.chat.id, photo) 
    elif call.data == 'Tat':
        bot.send_message(call.message.chat.id, text='Должность: Психолог отделения ЭиУ')
        bot.send_message(call.message.chat.id, text='Почта для связи: utyugina-ta@ranepa.ru')
        photo = open('Психологи/1.jpg', 'rb')
        bot.send_photo(call.message.chat.id, photo)
    elif call.data == 'Ivan':
        bot.send_message(call.message.chat.id, text='Должность: Психолог Технического отделения')
        bot.send_message(call.message.chat.id, text='Почта для связи: galich-ia@ranepa.ru')
        photo = open('Психологи/2.jpg', 'rb')
        bot.send_photo(call.message.chat.id, photo)
    elif call.data == 'Stas':
        bot.send_message(call.message.chat.id, text='Должность: Психолог отделения СиП')
        bot.send_message(call.message.chat.id, text='Почта для связи: utnasunov-as@ranepa.ru')
        photo = open('Психологи/4.jpg', 'rb')
        bot.send_photo(call.message.chat.id, photo)
    elif call.data == 'Marina':
        bot.send_message(call.message.chat.id, text='Должность: Главный психолог')
        bot.send_message(call.message.chat.id, text='Почта для связи: ivanishko@ranepa.ru')
        photo = open('Психологи/5.jpg', 'rb')
        bot.send_photo(call.message.chat.id, photo)
    elif call.data == 'extra':
        bot.send_message(call.message.chat.id, text='📞 Московская служба психологической помощи населению: +7 (499) 173-09-09, с 09:30 до 21:00\n📞 Горячая линия психологической помощи МЧС России: +7 (495) 989-50-50, круглосуточно\n📞 Психологическая помощь: 051 — с городского телефона или +7 (495) 051 — с мобильного телефона, круглосуточно\n📞 Телефон доверия для детей и их родителей: 8 (800) 200-01-22 (круглосуточно)', reply_markup=markup)
    elif call.data == 'extra1':
        bot.send_message(call.message.chat.id, text='📞 Телефон: +7 499 956 93 88\n💬 Skype: «РАНХиГС Горячая линия Психологической поддержки»\n✈️ Telegram по номеру +7 991 724 68 43\n📧 E-mail: psy@ranepa.ru\nРежим работы\n[с 9:00 до 21:00 с понедельника по пятницу, кроме государственных праздников]', reply_markup=markup)
    elif call.data == 'znak':
        photo = open('test/' + random.choice(os.listdir('test')), 'rb')
        bot.send_photo(call.message.chat.id, photo, reply_markup=life)



bot.polling(none_stop=True)
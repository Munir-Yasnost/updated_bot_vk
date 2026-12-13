import sys 
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle import Bot
from vkbottle.bot import Message
from vkbottle import Keyboard, KeyboardButtonColor, Text

main_keyboard = Keyboard(
    inline=True, 
    one_time=False)

main_keyboard.add(
    Text('Начать'), 
    color=KeyboardButtonColor.PRIMARY)

main_keyboard.row()

main_keyboard.add(
    Text('Правила', payload = {'action':'rules'}))

main_keyboard.add(
    Text('Помощь', payload = {'action':'help'}))

MAIN_KB = main_keyboard.get_json()


back_keyboard = Keyboard(inline=True, one_time=False)

back_keyboard.add(Text('◀ Главное меню', payload = {"action":"menu"}))
BACK_KB = back_keyboard.get_json()

async def menu_func(bot:Bot):

    @bot.on.message(payload = {"action":"menu"})
    async def show_menu(message:Message):
        await message.answer(
            'Выберите действие:', 
            keyboard = MAIN_KB)


    @bot.on.message(payload = {"action":'rules'})
    async def rules_button(message:Message):
        await message.answer(
            'Правила: \n— Не спамить \n— Не оскорблять никого \n— Не обсуждать политику', 
            keyboard = BACK_KB)


    @bot.on.message(payload = {"action":'help'})
    async def help_button(message:Message):
        await message.answer(
            'Спасение утопающих — проблема самих утопающих', 
            keyboard = BACK_KB)


    @bot.on.message(text = 'Начать')
    async def start_func(message:Message):
        await message.answer(
            'Привет-привет! 🎉 Рад видеть тебя здесь. \nЯ — бот, и я умею тратить твое время.', 
            keyboard = MAIN_KB)


    @bot.on.message(payload = {"action":"back"})
    async def back_button(message:Message):
        await message.asnwer(keyboard = BACK_KB)


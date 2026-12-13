import json 
from keyboards import kb

def start_func(bot):
    @bot.on.message(text = 'Начать')
    async def start(message):
        await message.answer('Привет', keyboard=kb.keyboard)

    @bot.on.message()
    async def handle(message):
        payload = message.payload
        
        if isinstance(payload, str):
            payload = json.loads(payload)

        action = payload.get('action')
        value = payload.get('value')

        if action == "category":

            if value == "python":
                await message.answer("Вы выбрали категорию Python")

            elif value == "design":
                await message.answer("Вы выбрали категорию Дизайн")

            elif value == "games":
                await message.answer("Вы выбрали категорию Разработка игр")


        elif action == 'entertaiment':

            if value == "playing":
                await message.answer("Вы выбрали категорию Игры")

            elif value == "music":
                await message.answer("Вы выбрали категорию Музыка")

            elif value == "studying":
                await message.answer("Вы выбрали категорию Учеба")
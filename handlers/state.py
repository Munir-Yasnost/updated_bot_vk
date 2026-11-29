from vkbottle.bot import Message, Bot
from vkbottle import BaseStateGroup

class Anketa(BaseStateGroup):
    NAME = 'name'
    PHONE = 'phone'
    AGE = 'age'
    EMAIL = 'email'

def start_func(bot:Bot):

    @bot.on.message(text = 'Анкета')
    async def anketa(message:Message):

        await bot.state_dispenser.set(message.peer_id, Anketa.NAME)
        await message.answer('Как вас зовут?')


    @bot.on.message(state = Anketa.NAME)
    async def get_name(message:Message):

        data = message.state_peer.payload
        data['name'] = message.text

        await bot.state_dispenser.set(message.peer_id, Anketa.PHONE, **data)

        await message.answer('Введите номер телефона')


    @bot.on.message(state = Anketa.PHONE)
    async def get_phone(message:Message):

        data = message.state_peer.payload
        data['phone'] = message.text

        await bot.state_dispenser.set(message.peer_id, Anketa.AGE, **data)

        await message.answer('Введите ваш возраст')


    @bot.on.message(state = Anketa.AGE)
    async def get_age(message:Message):

        data = message.state_peer.payload
        data['age'] = message.text

        await bot.state_dispenser.set(message.peer_id, Anketa.EMAIL, **data)

        await message.answer('Введите вашу почту')


    @bot.on.message(state = Anketa.EMAIL)
    async def get_email(message:Message):

        data = message.state_peer.payload
        data['email'] = message.text

        data = message.state_peer.payload
        await message.answer(f'Анкета заполнена! \n\nПроверьте ваши данные: \n— Имя: {data['name']}\n— Номер телефона: {data['phone']} \n— Возраст: {data['age']} \n— Почта: {data['email']}')

        await bot.state_dispenser.delete(message.peer_id)
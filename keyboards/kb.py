from vkbottle import Keyboard, Text, KeyboardButtonColor

keyboard = Keyboard(one_time=False)

keyboard.add(
    Text("Python", payload={"action": "category", "value": "python"}),
    color=KeyboardButtonColor.PRIMARY
)

keyboard.add(
    Text(
        "Дизайн", payload={"action": "category", "value": "design"}
    ),
    color=KeyboardButtonColor.PRIMARY
)

keyboard.row()

keyboard.add(
    Text("Разработка игр", payload={"action": "category", "value": "games"}),
    color=KeyboardButtonColor.POSITIVE
)

keyboard.add(
    Text('Игры', payload={"action": "entertaiment", "value": "playing"}),
    color=KeyboardButtonColor.POSITIVE
)

keyboard.row()

keyboard.add(
    Text('Музыка', payload={"action": "entertaiment", "value": "music"}),
    color=KeyboardButtonColor.SECONDARY
)

keyboard.add(
    Text('Учеба', payload={"action": "entertaiment", "value": "studying"}),
    color=KeyboardButtonColor.SECONDARY
)
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

window.title = 'Minecraft Simple'
window.borderless = False
window.exit_button.visible = False
window.fps_counter.enabled = True

# Ground
for x in range(-5, 6):
    for z in range(-5, 6):
        Entity(
            model='cube',
            texture='white_cube',
            color=color.green,
            scale=(1, 1, 1),
            position=(x, 0, z),
            collider='box'
        )

# Diamond block (goal)
diamond = Entity(
    model='cube',
    texture='white_cube',
    color=color.cyan,
    position=(3, 1, 3),
    collider='box',
    name='diamond'
)

# Player
player = FirstPersonController()
player.y = 2

has_diamond = False
cheat_mode = False
typed_text = ""

# UI text
info = Text(
    text="Goal: Get 1 diamond\nPress T to type",
    position=(-0.85, 0.45),
    scale=1
)

input_text = Text(
    text="",
    position=(-0.85, 0.35),
    scale=1,
    color=color.yellow
)

def input(key):
    global typed_text, cheat_mode, has_diamond

    # Start typing
    if key == 't':
        typed_text = ""
        cheat_mode = True
        input_text.text = "> "
        mouse.locked = False

    elif cheat_mode:
        if key == 'enter':
            if typed_text == "sudo cheat":
                has_diamond = True
                diamond.disable()
                print("ha")
                application.quit()
            cheat_mode = False
            input_text.text = ""
            mouse.locked = True

        elif key == 'backspace':
            typed_text = typed_text[:-1]
            input_text.text = "> " + typed_text

        elif len(key) == 1:
            typed_text += key
            input_text.text = "> " + typed_text

def update():
    global has_diamond

    if diamond.enabled and player.intersects(diamond).hit:
        has_diamond = True
        diamond.disable()
        print("ha")
        application.quit()

app.run()

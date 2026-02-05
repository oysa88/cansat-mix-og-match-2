def on_button_pressed_a():
    global gjennomsnittshøyde_skyskraper
    gjennomsnittshøyde_skyskraper = (Tokyo_Skytree + Canton_Tower + CN_Tower + Ostankino_Tower + Oriental_Pearl_Tower + MiladTower + Kulala_Lumpur_Tower) / 7
    basic.show_number(gjennomsnittshøyde_skyskraper)
    basic.show_string("m")
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)

gjennomsnittshøyde_skyskraper = 0
Kulala_Lumpur_Tower = 0
MiladTower = 0
Oriental_Pearl_Tower = 0
Ostankino_Tower = 0
CN_Tower = 0
Canton_Tower = 0
Tokyo_Skytree = 0
Tokyo_Skytree = 634
Canton_Tower = 610
CN_Tower = 554
Ostankino_Tower = 510
Oriental_Pearl_Tower = 468
MiladTower = 435
Kulala_Lumpur_Tower = 421


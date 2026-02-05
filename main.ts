input.onButtonPressed(Button.A, function on_button_pressed_a() {
    
    gjennomsnittshøyde_skyskraper = (Tokyo_Skytree + Canton_Tower + CN_Tower + Ostankino_Tower + Oriental_Pearl_Tower + MiladTower + Kulala_Lumpur_Tower) / 7
    basic.showNumber(gjennomsnittshøyde_skyskraper)
    basic.showString("m")
    basic.clearScreen()
})
let gjennomsnittshøyde_skyskraper = 0
let Tokyo_Skytree = 634
let Canton_Tower = 610
let CN_Tower = 554
let Ostankino_Tower = 510
let Oriental_Pearl_Tower = 468
let MiladTower = 435
let Kulala_Lumpur_Tower = 421

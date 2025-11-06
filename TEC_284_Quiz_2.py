# Dane Bik
# TEC 284 Quiz 2
# Import LED and Button classes
from gpiozero import LED, Button

# Define all buttons and LEDs with their pin numbers
redButton = Button(14)
greenButton = Button(15)
blueButton = Button(16)
redLED = LED(5)
greenLED = LED(6)
blueLED = LED(7)

# Define the main
def main():
    # If loop where if red button is pressed, turn on red LED
    if redButton.is_pressed:
        redLED.on()
    else:
        redLED.off()
    
    # If loop where if green button is pressed, turn on green LED
    if greenButton.is_pressed:
        greenLED.on()
    else:
        greenLED.off()
    
    # If loop where if blue button is pressed, turn on blue LED
    if blueButton.is_pressed:
        blueLED.on()
    else:
        blueLED.off()

# Runs main all the time        
while True:
    main()
from machine import Pin, PWM
import time
import random

# --- 1. PIN CONFIGURATION ---
# s1=13, s2=26, s3=22, s4=21, s5=25, s6=18, s7=32
pins = [13, 26, 22, 21, 25, 18, 32] 
servos = [PWM(Pin(p), freq=50) for p in pins]

# Button Pin: Connect one leg to Pin 15, the other to GND
button = Pin(15, Pin.IN, Pin.PULL_UP)

def set_angle(s_idx, angle):
    duty_value = int((angle / 180) * (125 - 25) + 25)
    servos[s_idx].duty(duty_value)

# --- 2. HIDE/SHOW ANGLES ---
config = {
    0: [0, 90], 1: [0, 90], 2: [0, 90], 
    3: [0, 90], 4: [0, 90], 5: [0, 90], 
    6: [180, 90]
}

# --- 3. DIGIT MAP (1-6 for Ludo) ---
digit_map = {
    1: [0, 1, 1, 0, 0, 0, 0],
    2: [1, 1, 0, 1, 1, 0, 1],
    3: [1, 1, 1, 1, 0, 0, 1],
    4: [0, 1, 1, 0, 0, 1, 1],
    5: [1, 0, 1, 1, 0, 1, 1],
    6: [1, 0, 1, 1, 1, 1, 1]
}

def display_digit(number, speed=0.1):
    pattern = digit_map[number]
    for i in range(7):
        hide_val, show_val = config[i]
        target = show_val if pattern[i] == 1 else hide_val
        set_angle(i, target)
        time.sleep(speed) # Faster movement for the "roll" effect

def clear_display():
    for i in range(7):
        set_angle(i, config[i][0])
    time.sleep(0.2)

# --- 4. STARTUP ---
print("Ludo Dice Ready! Press the button on Pin 15.")
clear_display()

# --- 5. MAIN LOOP ---
while True:
    # Check if button is pressed (LOW because of Pull-up)
    if button.value() == 0:
        print("Rolling...")
        
        # Fake "Roll" effect: Show 3 random numbers quickly
        for _ in range(3):
            display_digit(random.randint(1, 6), speed=0.05)
            time.sleep(0.2)
        
        # The actual result
        result = random.randint(1, 6)
        print("Result:", result)
        display_digit(result, speed=0.15)
        
        # Wait until button is released so it doesn't double-roll
        while button.value() == 0:
            time.sleep(0.1)
            
    time.sleep(0.1) # Small power-saving sleep
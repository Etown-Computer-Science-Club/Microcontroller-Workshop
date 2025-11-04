import time
import random
from machine import Pin
from neopixel import NeoPixel
from picotext import font

np = NeoPixel(Pin(16), 25, bpp = 3)
# bpp is the number of bytes per pixel, 1 each for green, red, and blue

def clear_screen():
    np.fill((0,0,0))
    np.write()
    
black = (0,0,0)

def write_char(char, green, red, blue):
    bits = font[char]
    for i in range(25):
        if(bits[i]):
            np[i] = (green, red, blue)
    np.write()

def write_string(string, green, red, blue, delay):
    """
    Text can only contain letters and spaces.
    Add more to the dictionary if you want.
    """
    last = " "
    string = string.upper()
    for letter in string:
        if (last == letter):
            clear_screen()
            time.sleep(delay/4)
        write_char(letter, green, red, blue)
        time.sleep(delay)
        clear_screen()
        last = letter
         

text_to_write = input("Write a phrase to the screen (only letters and spaces): ")

#Startup sequence to show all the LEDs working         
for i in range(25):
    green = random.randint(0, 10)
    red = random.randint(0, 10)
    blue = random.randint(0, 10)
    
    np[i] = (green, red, blue)
    np.write()
    time.sleep(0.1)
    np[i] = black
    np.write()

write_string(text_to_write, 5,5,5, 0.5)
clear_screen()

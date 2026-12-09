from adafruit_circuitplayground.express import cpx
# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
cpx.pixels.brightness = 0.3
cpx.pixels.fill((0, 0, 0))
# - Initialize variables
musical_notes = [523, 587, 659, 699, 784, 880, 988]
colors = [(255, 0, 0),(255, 127, 0), (255, 252, 201), (80, 200, 120 ),(0, 146, 255),(148, 0, 211), (255, 2, 141)]
# - Define functions
# - And so on
while True:
        if cpx.touch_A1:
            print("C")
            cpx.pixels.fill(colors[0])
            cpx.play_tone(musical_notes[0], 0.5)
        elif cpx.touch_A2:
            print("D")
            cpx.pixels.fill(colors[1])
            cpx.play_tone(musical_notes[1], 0.5)
        elif cpx.touch_A3:
            print("E")
            cpx.pixels.fill(colors[2])
            cpx.play_tone(musical_notes[2], 0.5)
        elif cpx.touch_A4:
            print("F")
            cpx.pixels.fill(colors[3])
            cpx.play_tone(musical_notes[3], 0.5)
        elif cpx.touch_A5:
            print("G")
            cpx.pixels.fill(colors[4])
            cpx.play_tone(musical_notes[4], 0.5)
        elif cpx.touch_A6:
            print("A")
            cpx.pixels.fill(colors[5])
            cpx.play_tone(musical_notes[5], 0.5)
        elif cpx.touch_A7:
            print("B")
            cpx.pixels.fill(colors[6])
            cpx.play_tone(musical_notes[6], 0.5)
        cpx.pixels.fill((0, 0, 0))
        pass
        # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
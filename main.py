from machine import Pin, PWM, UART
from time import sleep_ms

df_uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

LEDLeftSide = PWM(Pin(3))
LEDLeftSide.freq(1000)

LEDRightSide = PWM(Pin(4))
LEDRightSide.freq(1000)

B0 = Pin(2, Pin.IN, Pin.PULL_UP)
B1 = Pin(29, Pin.IN, Pin.PULL_UP)

B0LastState = B0.value()
B1LastState = B1.value()

trackCounter = 1

def send_dfplayer_command(cmd, param=0):
    start = 0x7E
    version = 0xFF
    length = 0x06
    feedback = 0x00
    param_h = (param >> 8) & 0xFF
    param_l = param & 0xFF

    checksum = -(version + length + cmd + feedback + param_h + param_l)
    checksum &= 0xFFFF
    checksum_h = (checksum >> 8) & 0xFF
    checksum_l = checksum & 0xFF

    packet = bytearray([
        start,
        version,
        length,
        cmd,
        feedback,
        param_h,
        param_l,
        checksum_h,
        checksum_l,
        0xEF
    ])

    df_uart.write(packet)
    sleep_ms(200)

def df_init():
    sleep_ms(1000)
    send_dfplayer_command(0x3F, 0)
    sleep_ms(200)
    send_dfplayer_command(0x06, 30)
    sleep_ms(200)
    send_dfplayer_command(0x11, 1)

def play_track(track_num):
    send_dfplayer_command(0x03, track_num)

df_init()
play_track(trackCounter)

while True:
    B0State = B0.value()
    B1State = B1.value()

    # Button 0: LED pattern
    if (B0State == 0 and B0LastState == 1):
        for i in range(3):
            for duty in range(0, 65535, 2000):
                LEDLeftSide.duty_u16(duty)
                LEDRightSide.duty_u16(duty)
                sleep_ms(50)

            for duty in range(65535, 0, -2000):
                LEDLeftSide.duty_u16(duty)
                LEDRightSide.duty_u16(duty)
                sleep_ms(50)

        LEDLeftSide.duty_u16(0)
        LEDRightSide.duty_u16(0)
        sleep_ms(300)

    B0LastState = B0State

    # Button 1: change track
    if (B1State == 0 and B1LastState == 1):
        trackCounter += 1
        if (trackCounter > 2):
            trackCounter = 1

        play_track(trackCounter)
        sleep_ms(300)

    B1LastState = B1State
    sleep_ms(20)
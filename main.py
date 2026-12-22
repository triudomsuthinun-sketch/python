import time
import serial
# กำหนด COM Port ของ ESP32
PORT = "COM4"
BAUDRATE = 115200

# เชื่อมต่อ ESP32
esp32 = serial.Serial(
    PORT,
    BAUDRATE,
    timeout=1
)

time.sleep(2)
print("ESP32 Connected!")

while True:
    print("\n===== LED CONTROL =====")
    print("1. LED ON")
    print("2. LED OFF")
    print("0. EXIT")

    cmd = input("Select command: ")
    if cmd == "1":
        esp32.write(b"ON\n")
    elif cmd == "2":
        esp32.write(b"OFF\n")
    elif cmd == "0":
        break
    else:
        print("Invalid command")
        continue
    response = esp32.readline().decode(
        "utf-8", errors="replace"
    ).strip()
    print("ESP32 Response:", response)
esp32.close()

print("Disconnected")

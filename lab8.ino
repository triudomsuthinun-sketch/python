#define BT 17

void setup() {

  pinMode(BT, OUTPUT);

  Serial.begin(115200);

  Serial.println("ESP32 READY");
}

void loop() {

  if (Serial.available()) {

    String cmd = Serial.readStringUntil('\n');

    cmd.trim();

    if (cmd == "ON") {

      digitalWrite(BT, LOW);

      Serial.println("LED ON");
    }

    else if (cmd == "OFF") {

      digitalWrite(BT, HIGH);

      Serial.println("LED OFF");
    }

  }
}

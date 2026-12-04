#include <Servo.h>

const int NUM_SERVOS = 2;
const int PINS[NUM_SERVOS] = {9, 10};

Servo servos[NUM_SERVOS];
String line = "";

void setup() {
  Serial.begin(115200);
  for (int i = 0; i < NUM_SERVOS; i++) {
    servos[i].attach(PINS[i]);
    servos[i].write(90);
  }
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n') {
      parseLine(line);
      line = "";
    } else if (c != '\r') {
      line += c;
    }
  }
}

void parseLine(String s) {
  if (!s.startsWith("S,")) return;
  s = s.substring(2);
  for (int i = 0; i < NUM_SERVOS; i++) {
    int comma = s.indexOf(',');
    String tok = (comma == -1) ? s : s.substring(0, comma);
    int angle = constrain(tok.toInt(), 0, 180);
    servos[i].write(angle);
    if (comma == -1) break;
    s = s.substring(comma + 1);
  }
}
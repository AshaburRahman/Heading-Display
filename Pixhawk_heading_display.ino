#include <Wire.h>
#include <U8g2lib.h>

// SH1106 128x64 I2C (most 1.3" clones)
U8G2_SH1106_128X64_NONAME_F_HW_I2C u8g2(U8G2_R0);

String inputString = "";
bool newData = false;
unsigned long lastDataTime = 0;

void setup() {
  Serial.begin(115200);
  u8g2.begin();

  showWaiting();
}

void loop() {

  // Read serial data
  while (Serial.available()) {
    char c = Serial.read();

    if (c == '\n') {
      newData = true;
    } else {
      inputString += c;
    }
  }

  // If yaw received
  if (newData) {
    int yaw = inputString.toInt();

    u8g2.clearBuffer();

    // BIG font
    u8g2.setFont(u8g2_font_logisoso38_tn);

    char buf[10];
    sprintf(buf, "%d", yaw);

    // center text
    int x = (128 - u8g2.getStrWidth(buf)) / 2;
    int y = 50;

    u8g2.drawStr(x, y, buf);

    u8g2.sendBuffer();

    inputString = "";
    newData = false;
    lastDataTime = millis();
  }

  // If no data → show waiting
  if (millis() - lastDataTime > 1000) {
    showWaiting();
  }
}

// Waiting screen
void showWaiting() {
  u8g2.clearBuffer();

  u8g2.setFont(u8g2_font_6x10_tf);
  u8g2.drawStr(20, 30, "looking for data");

  u8g2.sendBuffer();
}
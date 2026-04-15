#include <SoftwareSerial.h>

// Rx = 2 (Connect to OpenScale Tx)
// Tx = 3 (Connect to OpenScale Rx)
SoftwareSerial openScale(2, 3); 

void setup() {
  Serial.begin(9600);   
  openScale.begin(9600); 
  
  Serial.println("--- OpenScale Bridge Active ---");
  Serial.println("Type 'x' and press Enter to open menu.");
}

void loop() {
  // If OpenScale says something, tell the Computer
  if (openScale.available()) {
    Serial.write(openScale.read());
  }

  // If Computer (You) types something, tell the OpenScale
  if (Serial.available()) {
    openScale.write(Serial.read());
  }
}

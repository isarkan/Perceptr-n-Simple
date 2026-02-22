
#include <ESP32Servo.h>

Servo myServo;
int servoPin = 21;
int initialPosition = 90;

void setup() {
  myServo.attach(servoPin);
  myServo.write(initialPosition);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available()) {    
    switch(Serial.read()) { 
      case '1':
        myServo.write(180);
        delay(2000);
        myServo.write(initialPosition);
        break; // Don't forget to break out of the switch case
      case '0':
        myServo.write(0);
        delay(2000);
        myServo.write(initialPosition);
        break; // Don't forget to break out of the switch case
      default:
        // Handle other commands or invalid input here
        break;
    }
  }
  delay(20);
}



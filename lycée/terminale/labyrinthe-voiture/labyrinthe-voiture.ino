#include <SoftwareSerial.h>
#include "Ultrasonic.h"
#include "Arduino.h"

//Parameters
Ultrasonic a(4);
Ultrasonic g(8);
const int input_voltage   = 9;//V
const int nominal_voltage   = 5;////V
const int MAX_SPEED   = int(nominal_voltage * 255 / input_voltage);
const int directionG  = 12;
const int directionD  = 13;
const int brakeG  = 9;
const int brakeD  = 8;
const int speedG  = 3;
const int speedD  = 11;
const int in2   = A2;
const int in3   = A3;

SoftwareSerial Bl_2627(7, 8);

#define LED_MODE 1

const int ledPin = 6; //
const int buttonPin = 7; //
const boolean breathMode = true;

boolean fin = false;
boolean mod = false;
boolean debug = false;
char com;

void setup() {
  //Init Serial USB
  Serial.begin(9600);
  Serial.println(F("Initialize System"));
  //Init Motor Shield
  pinMode(directionG, OUTPUT);
  pinMode(brakeG, OUTPUT);
  pinMode(directionD, OUTPUT);
  pinMode(brakeD, OUTPUT);
  pinMode(buttonPin, INPUT);
  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, LOW);
  Bl_2627.begin(9600);
}

void loop() {
  com = ' ';
  if (Bl_2627.available() > 0) {
    com = Bl_2627.read();
  }

  int reading = digitalRead(buttonPin);
  if (reading == 0 or com == 's') {
    if (fin) {
      fin = false;
      digitalWrite(ledPin, LOW);
      Stop();
    }
    else {
      fin = true;
      digitalWrite(ledPin, HIGH);
    }
  }

  if (com == 'm') {
    Stop();
    if (mod) {
      mod = false;
    }
    else {
      mod = true;
    }
  }
  if (com == 'D') {
    Stop();
    if (debug) {
      debug = false;
    }
    else {
      debug = true;
    }
  }

  delay(50);
  if (fin) {
    if (mod) {
      manuel();
    }
    else {
      if (debug) {
        manuel();
        delay(450);  
      }
      Speed(0.5);
      if (g.MeasureInCentimeters() < 15) {
        if (a.MeasureInCentimeters() < 10) {
          Droite_p();
          delay(450);
        }
        else {
          if (g.MeasureInCentimeters() < 5) {
            Droite_t();
          }
          else{
            Forward();
          }
        }
      }
      else {
        Gauche_t();
      }
    }
  }
}

void Speed(float fact) {
  analogWrite(speedG, int(MAX_SPEED * fact));
  analogWrite(speedD, int(MAX_SPEED * fact));
}

void Forward() { /* function Forward */
  //// set forward motion for A and B
  digitalWrite(directionG, HIGH); //Establishes forward direction of Channel A
  digitalWrite(brakeG, LOW);    //Disengage the Brake for Channel A
  digitalWrite(directionD, HIGH); //Establishes forward direction of Channel B
  digitalWrite(brakeD, LOW);    //Disengage the Brake for Channel B
}

void Backward() { /* function Backward */
  //// set backward motion for A and B
  digitalWrite(directionG, LOW); //Establishes forward direction of Channel A
  digitalWrite(brakeG, LOW);    //Disengage the Brake for Channel A
  digitalWrite(directionD, LOW); //Establishes forward direction of Channel B
  digitalWrite(brakeD, LOW);    //Disengage the Brake for Channel B
}

void Gauche_p() { /* function Gauche_p */
  digitalWrite(directionG, LOW);
  digitalWrite(brakeG, LOW);
  digitalWrite(directionD, HIGH);
  digitalWrite(brakeD, LOW);
}
void Gauche_t() { /* function Gauche_t */
  digitalWrite(directionG, LOW);
  digitalWrite(brakeG, LOW);
  digitalWrite(directionD, HIGH);
  digitalWrite(brakeD, HIGH);
}

void Droite_p() { /* function Droite_p */
  digitalWrite(directionG, HIGH);
  digitalWrite(brakeG, LOW);
  digitalWrite(directionD, LOW);
  digitalWrite(brakeD, LOW);
}
void Droite_t() { /* Droite_t */
  digitalWrite(directionG, HIGH);
  digitalWrite(brakeG, HIGH);
  digitalWrite(directionD, LOW);
  digitalWrite(brakeD, LOW);
}

void Stop() { /* function Stop */
  digitalWrite(brakeG, HIGH);
  analogWrite(speedG, 0);
  digitalWrite(brakeD, HIGH);
  analogWrite(speedD, 0);
}

void manuel(){
  if (com == 'N' or com == 'S' or com == 'O' or com == 'E'){
    Speed(0.5);
  }
  if (com == 'O' or com == 'E'){
    Speed(0.45);
  }
  
  if (com == 'N') {
    Forward();
  }
  if (com == 'S') {
    Backward();
  }
  if (com == 'O') {
    Gauche_p();
  }
  if (com == 'E') {
    Droite_p();
  }
  if (com == 'a') {
    Stop();
  }
}

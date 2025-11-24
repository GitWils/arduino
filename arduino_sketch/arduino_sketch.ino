// ========================================
// ПРОШИВКА ДЛЯ КЕРУВАННЯ РЕЛЕ ТА СВІТЛОДІОДОМ
// ========================================

// Визначення пінів
const int relayPin = 2;              // Пін для реле (D2)
const int ledPin = LED_BUILTIN;      // Вбудований світлодіод (D13)


void setup() {
  // Ініціалізація послідовного порту
  Serial.begin(9600);
  
  // Налаштування пінів як виходи
  pinMode(relayPin, OUTPUT);
  pinMode(ledPin, OUTPUT);
  
  // Початковий стан - все вимкнено
  digitalWrite(relayPin, HIGH);
  digitalWrite(ledPin, LOW);
  
  // Повідомлення про готовність
  Serial.println("Arduino ready");
}

void loop() {
  // Перевіряємо, чи є дані в буфері
  if (Serial.available() > 0) {
    // Читаємо один символ
    char command = Serial.read();
    
    // Обробка команд
    switch(command) {
      case '1':
        // Увімкнути реле та світлодіод
        digitalWrite(relayPin, LOW);        
        Serial.println("Relay ON");        
        break;
        
      case '0':
        // Вимкнути реле та світлодіод
        digitalWrite(relayPin, HIGH);        
        Serial.println("Relay OFF");
        break;
        
      case 'S':
        // Перевірити стан реле
        {
          int state = digitalRead(relayPin);
          Serial.print("Relay state: ");
          Serial.println(state);
        }
        break;
        
      case 'L':
        // Увімкнути тільки світлодіод
        digitalWrite(ledPin, HIGH);
        Serial.println("LED ON");
        break;
        
      case 'l':
        // Вимкнути тільки світлодіод
        digitalWrite(ledPin, LOW);
        Serial.println("LED OFF");
        break;
        
      default:
        // Невідома команда
        Serial.print("Unknown command: ");
        Serial.println(command);
        break;
    }
    delay(10);// dealay for debounce
  }
}

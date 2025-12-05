import serial
import time
import argparse

class RelayController:
    def __init__(self, port='COM3', baudrate=9600):
        """
        Ініціалізація контролера реле
        
        port: COM-порт для Windows (COM3, COM4, ...)
              або /dev/ttyUSB0, /dev/ttyACM0 для Linux
              (ls /dev)/tty* - щоб знайти)
        baudrate: швидкість передачі даних

        """
        try:
            self.arduino = serial.Serial(port, baudrate, timeout=1)
            time.sleep(1)  # Чекаємо ініціалізації Arduino
            print(f"Підключено до {port}")
            
            # Читаємо привітання від Arduino
            response = self.arduino.readline().decode('utf-8').strip()
            print(f"Arduino: {response}")
            
        except serial.SerialException as e:
            print(f"Помилка підключення: {e}")
            print("Перевірте:")
            print("1. Чи підключений Arduino")
            print("2. Чи правильний COM-порт")
            print("3. Чи встановлені драйвери")
            raise
    
    def turn_on(self):
        """Увімкнути реле"""
        self.arduino.write(b'1')
        time.sleep(0.1)
        response = self.arduino.readline().decode('utf-8').strip()
        print(f"Arduino: {response}")
        return response
    
    def turn_off(self):
        """Вимкнути реле"""
        self.arduino.write(b'0')
        time.sleep(0.1)
        response = self.arduino.readline().decode('utf-8').strip()
        print(f"Arduino: {response}")
        return response
    
    def led_on(self):
        """Увімкнути тільки світлодіод"""
        self.arduino.write(b'L')
        time.sleep(0.1)
        response = self.arduino.readline().decode('utf-8').strip()
        print(f"Arduino: {response}")
        return response
    
    def led_off(self):
        """Вимкнути тільки світлодіод"""
        self.arduino.write(b'l')
        time.sleep(0.1)
        response = self.arduino.readline().decode('utf-8').strip()
        print(f"Arduino: {response}")
        return response
    
    def get_status(self):
        """Отримати стан реле"""
        self.arduino.write(b'S')
        time.sleep(0.1)
        response = self.arduino.readline().decode('utf-8').strip()
        print(f"Arduino: {response}")
        return response
    
    def toggle(self):
        """Перемкнути стан реле"""
        status = self.get_status()
        if "1" in status:
            self.turn_off()
        else:
            self.turn_on()
    
    def close(self):
        """Закрити з'єднання"""
        self.arduino.close()
        print("З'єднання закрито")


# ========== ПРИКЛАДИ ВИКОРИСТАННЯ ==========

def example_basic(delay):
    """Базовий приклад використання"""
    print("=== БАЗОВИЙ ПРИКЛАД ===\n")
    
    # Підключення (замініть COM3 на ваш порт)
    relay = RelayController(port='/dev/ttyACM0')
    
    try:
        # Увімкнути реле
        print(f"\n1. Вмикаємо реле на {delay}сек")
        relay.turn_on()
        relay.led_on()
        time.sleep(delay)
        
        # Вимкнути реле
        print("\n2. Вимикаємо реле...")
        relay.turn_off()
        relay.led_off()
        time.sleep(1)
        
        # Перевірити стан
        print("\n3. Перевіряємо стан...")
        relay.get_status()
        
    finally:
        relay.close()


def find_arduino_port():
    """Знайти COM-порт Arduino автоматично"""
    import serial.tools.list_ports
    
    print("Пошук Arduino...")
    ports = serial.tools.list_ports.comports()
    
    for port in ports:
        print(f"Знайдено: {port.device} - {port.description}")
        if 'Arduino' in port.description or 'CH340' in port.description:
            print(f"✅ Arduino знайдено на {port.device}")
            return port.device
    
    print("❌ Arduino не знайдено")
    return None


parser = argparse.ArgumentParser()
parser.add_argument('--seconds', '-s', type = float, default='3.0', help='секунди')
args = parser.parse_args()

example_basic(args.seconds)

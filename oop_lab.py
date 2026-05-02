# --- 1. Basic Classes and Objects ---
class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Laptop Specs: {self.brand}, {self.processor} CPU, {self.ram}GB RAM"

# Execution
my_laptop = Laptop("Dell", "Intel i7", 16)
print(my_laptop.get_specs())


# --- 2. Encapsulation (Private Attributes) ---
class StudentRecord:
    def __init__(self):
        self.__grades = []  # Private attribute

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("Invalid grade.")

    def get_all_grades(self):
        return self.__grades

# Execution
student = StudentRecord()
student.add_grade(95)
student.add_grade(88)
print(f"Student Grades: {student.get_all_grades()}")


# --- 3. Inheritance and Method Overriding ---
class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is now starting up."

class Smartphone(Device):
    def power_on(self):
        # Overriding the parent method
        return f"{self.device_name} is booting... Welcome to Android/iOS."

# Execution
basic_device = Device("Generic Gadget")
my_phone = Smartphone("iPhone 15")
print(basic_device.power_on())
print(my_phone.power_on())


# --- 4. Static Methods ---
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9/5) + 32

# Execution
c_val = 25
f_val = TemperatureConverter.celsius_to_fahrenheit(c_val)
print(f"{c_val}°C is equal to {f_val}°F")


# --- 5. Operator Overloading ---
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        # This handles the '+' sign
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

# Execution
v1 = Vector(2, 4)
v2 = Vector(1, 3)
v3 = v1 + v2
print(f"Result of Vector Addition: {v3}")
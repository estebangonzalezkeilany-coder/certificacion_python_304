"""--keilani esteban gonzalez--"""
def celsius_a_fahrenheit(grados):
    return grados * 9 / 5 + 32

def fahrenheit_a_celsius(grados):
    return (grados - 32) * 5 / 9

if __name__ == "__main__":
    print("Demostración")
    print(celsius_a_fahrenheit(0))

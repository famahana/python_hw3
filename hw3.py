class Fraction:
    def __init__(self,numerator,denumenator) -> None:
        self.__numerator = numerator
        self.__denumenator = denumenator
    def __str__(self)->str:
        return f"{self.__numerator}/{self.__denumenator}"
    def input_data(self):
        self.__numerator = int(input("Enter the numerator: "))
        self.__denumenator = int(input("Enter the denumenator: "))
    def __add__(self,other):
        new_numerator = (
            self.__numerator * other.__denumenator + other.__numerator * self.__denumenator
        )
        new_denomenator = self.__denumenator * other.__denumenator
        return Fraction(new_numerator,new_denomenator)
    def __sub__(self,other):
        new_numerator = (
            self.__numerator * other.__denumenator - other.__numerator * self.__denumenator
        )
        new_denumenator = self.__denumenator * other.__denumenator
        return Fraction(new_numerator,new_denumenator)
    def __mul__(self,other):
        new_numerator = self.__numerator * other.__numerator
        new_denumenator = self.__denumenator * other.__denumenator
        return Fraction(new_numerator,new_denumenator)
    def __truediv__(self,other):
        new_numerator = self.__numerator * other.__denumenator
        new_denumenator = self.__denumenator * other.__numerator
        return Fraction(new_numerator,new_denumenator)
    def __floordiv__(self,other):
        result = (
            (self.__numerator / self.__denumenator) // (other.__numerator / other.__denumenator)
        )
        return result
    

fraction1 = Fraction(1, 2)
fraction2 = Fraction(3, 4)
print(f"Fraction 1: {fraction1}")
print(f"Fraction 2: {fraction2}")
print(f"add:  {fraction1 + fraction2}")
print(f"sub:  {fraction1 - fraction2}")
print(f"mul:  {fraction1 * fraction2}")
print(f"div:  {fraction1 / fraction2}")
print(f"floor:  {fraction1 // fraction2}")

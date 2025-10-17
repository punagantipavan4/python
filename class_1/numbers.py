import phonenumbers
from phonenumbers import geocoder 
phone_number1 =phonenumbers.parse("+919632547245")
phone_number2 =phonenumbers.parse("+919492294041")
phone_number3 =phonenumbers.parse("+919490006694")

print("\n phone Numbers Location\n")
print(geocoder.description_for_number(phone_number1,"en"))
print(geocoder.description_for_number(phone_number2,"en"))
print(geocoder.description_for_number(phone_number3,"en"))

# lets track phone number

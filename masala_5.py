# STRING METODLARI
# upper() metodi matndagi har bir harfni katta harfga aylantiradi
ism = "daVroN"


print(ism.upper())


# lower() metodi matndagi har bir harfni kichik harfga aylantiradi
print(ism.lower())

# title() metodi matndagi har bir so'zning birinchi harfini katta harfga aylantiradi

shahar = 'samaRqanD toshKent'

print(shahar.title())

# capitalize() metodi matndagi faqatgina birinchi so'zning birinchi harfini katta harfga aylantiradi
print(shahar.capitalize())
# lstrip() metodi matn boshidagi bushliqni olib tashlaydi
# rstrip() metodi matn oxiridagi bushliqni olib tashlaydi
# strip() metodi matn boshi va oxiridagi  bushliqni olib tashlaydi

meva = '         olma               '
print(meva)
print(meva.lstrip())
print(meva.rstrip())
print(meva.strip())

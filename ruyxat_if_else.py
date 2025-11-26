# #if bilan else
#
# ismlar = ['asliddin', 'qosim','davron','vohid']
#
# for ism in ismlar:
#     if ism == 'davron':
#         print(ism.upper())
#     else:
#         print(ism.title())



ism = input('Ismingizni kiriting? >>> ')
if ism.lower() !='ali':
    print(f"Uzr,{ism.title()} biz alini kutyapmiz.")
else:
    print("Salom,Ali")

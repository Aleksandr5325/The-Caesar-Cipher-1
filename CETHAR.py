print('Добро пожаловать в программу для шифра Цезаря')
napr=input('Вы хотите шифрование или дешифрование?')
yth=input('Какой язык?(русский или английский)')
k=int(input('Какой сдвиг?'))
eng_lower_alphabet = 'abcdefghijklmnopqrstuvwxyz'
eng_upper_alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
rus_lower_alphabet = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
rus_upper_alphabet = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
nach=input('Напишите предложение:')
s=[]
s.extend(nach)
def shifr(m, alf1, alf2):
    for i in range(len(m)):
        if m[i] in alf1:
            if alf1.find(m[i]) + k >= len(alf1):
                m[i] = alf1[alf1.find(m[i]) + k - len(alf1)]
            else:
                m[i] = alf1[alf1.find(m[i]) + k]
        elif m[i] in alf2:
            if alf2.find(m[i]) + k >= len(alf2):
                m[i] = alf2[alf2.find(m[i]) + k - len(alf2)]
            else:
                m[i] = alf2[alf2.find(m[i]) + k]
    return m
def deshifr(m, alf1, alf2):
    for i in range(len(m)):
        if m[i] in alf1:
            if alf1.find(m[i]) - k <0:
                m[i] = alf1[len(alf1)+(alf1.find(m[i]) - k)]
            else:
                m[i] = alf1[alf1.find(m[i]) - k]
        elif m[i] in alf2:
            if alf2.find(m[i]) - k < 0:
                m[i] = alf2[len(alf2)+(alf2.find(m[i]) - k)]
            else:
                m[i] = alf2[alf2.find(m[i]) - k]
    return m
if napr=='шифрование':
    if yth=='русский':
        s=shifr(s, rus_upper_alphabet, rus_lower_alphabet)
    if yth=='английский':
        s=shifr(s, eng_upper_alphabet, eng_lower_alphabet)
elif napr=='дешифрование':
    if yth=='русский':
        s=deshifr(s, rus_upper_alphabet, rus_lower_alphabet)
    elif yth=='английский':
        s=deshifr(s, eng_upper_alphabet, eng_lower_alphabet)
res=''.join(s)
print(res)


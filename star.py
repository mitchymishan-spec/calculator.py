import random
def generate_artform(theme):
    star="black holes","white dwarfs","red giant"
    wave="transverse","longitudinal","mechanical"
if theme=="stars":
    for star in stars:
        star=random.choice(star)
        print(star)
elif theme=="waves":
    for wave in waves:
        wave=random.choice(wave)
        print(wave)
else:
    print("invalid stars")
generate_artform("wave")
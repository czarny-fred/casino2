from PIL import Image


# Otwórz plik
img = Image.open("potato/images-2.png")

# Zmień rozmiar na 1000x800
resized_img = img.resize((250, 400))

# Zapisz nowy plik
resized_img.save("images-2.jpg")

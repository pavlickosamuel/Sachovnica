from PIL import Image

x = 200
y = 300
sachovnica = Image.new("RGB", (x, y), "white")
pixel = sachovnica.load()

for i in range(x):
    for j in range(y):
        if (i + j) % 2 == 0:
            pixel[i, j] = (0, 0, 0)
        else:
            pixel[i, j] = (255, 255, 255)

sachovnica.show()
sachovnica.save("sachovnica.png")
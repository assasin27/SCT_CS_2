from PIL import Image

def encrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()
    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_image)
    print("Image encrypted successfully!")

def decrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()
    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_image)
    print("Image decrypted successfully!")

print("🔐 Image Encryption Tool")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter your choice (1 or 2): ")

image_name = input("Enter image file name (with extension): ")
key = int(input("Enter numeric key (0-255): "))

if choice == "1":
    encrypt_image(image_name, "encrypted_image.png", key)

elif choice == "2":
    decrypt_image(image_name, "decrypted_image.png", key)

else:
    print("Invalid choice!")
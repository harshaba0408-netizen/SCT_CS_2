from PIL import Image
import os

# Folder paths
INPUT_DIR = "original_images"
ENCRYPTED_DIR = "encrypted_images"
DECRYPTED_DIR = "decrypted_images"

# ---------- Brightness Shift Encryption ----------
def brightness_shift_encrypt(image_path, shift_value=30):
    img = Image.open(image_path).convert("RGB")
    encrypted_img = Image.new("RGB", img.size)
    pixels = img.load()

    for x in range(img.width):
        for y in range(img.height):
            r, g, b = pixels[x, y]
            encrypted_img.putpixel((x, y), (
                (r + shift_value) % 256,
                (g + shift_value) % 256,
                (b + shift_value) % 256
            ))

    output_path = os.path.join(ENCRYPTED_DIR, f"encrypted_{os.path.basename(image_path)}")
    encrypted_img.save(output_path)
    print(f"[+] Encrypted (brightness) image saved to {output_path}")
    return output_path

def reverse_decrypt(image_path, shift_value=30):
    img = Image.open(image_path).convert("RGB")
    decrypted_img = Image.new("RGB", img.size)
    pixels = img.load()

    for x in range(img.width):
        for y in range(img.height):
            r, g, b = pixels[x, y]
            decrypted_img.putpixel((x, y), (
                (r - shift_value) % 256,
                (g - shift_value) % 256,
                (b - shift_value) % 256
            ))

    output_path = os.path.join(DECRYPTED_DIR, f"decrypted_{os.path.basename(image_path)}")
    decrypted_img.save(output_path)
    print(f"[+] Decrypted (brightness) image saved to {output_path}")
    decrypted_img.show()

# ---------- Pixel Swap Encryption ----------
def pixel_swap_encrypt(image_path):
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()

    swapped = Image.new("RGB", img.size)
    for y in range(img.height):
        for x in range(img.width):
            swapped.putpixel((img.width - 1 - x, y), pixels[x, y])

    output_path = os.path.join(ENCRYPTED_DIR, f"swapped_{os.path.basename(image_path)}")
    swapped.save(output_path)
    print(f"[+] Pixel-swapped image saved to {output_path}")
    return output_path

def pixel_swap_decrypt(image_path):
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()

    restored = Image.new("RGB", img.size)
    for y in range(img.height):
        for x in range(img.width):
            restored.putpixel((img.width - 1 - x, y), pixels[x, y])

    output_path = os.path.join(DECRYPTED_DIR, f"restored_{os.path.basename(image_path)}")
    restored.save(output_path)
    print(f"[+] Decrypted (pixel-restored) image saved to {output_path}")
    restored.show()

# ---------- Main Runner ----------
if __name__ == "__main__":
    # UPDATE THIS to match your file
    original_image = os.path.join(INPUT_DIR, "cat.jpg")

    # Brightness encryption and decryption
    encrypted_brightness = brightness_shift_encrypt(original_image)
    reverse_decrypt(encrypted_brightness)

    # Pixel swap encryption and decryption
    encrypted_swapped = pixel_swap_encrypt(original_image)
    pixel_swap_decrypt(encrypted_swapped)

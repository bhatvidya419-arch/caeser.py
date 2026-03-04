from PIL import Image
import random


def process_image(image_path, key, mode="encrypt"):
    # Open the image and convert to RGB to guarantee 3-channel pixels.
    img = Image.open(image_path).convert("RGB")
    width, height = img.size
    src_pixels = img.load()

    # Build deterministic coordinate mapping from key.
    all_coords = [(x, y) for x in range(width) for y in range(height)]
    rng = random.Random(key)
    shuffled_coords = all_coords[:]
    rng.shuffle(shuffled_coords)

    result_img = Image.new("RGB", (width, height))
    result_pixels = result_img.load()

    if mode == "encrypt":
        for original, shuffled in zip(all_coords, shuffled_coords):
            r, g, b = src_pixels[original]
            result_pixels[shuffled] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256,
            )
        output_path = "encrypted_image.png"
        result_img.save(output_path)
        print(f"Encryption complete: saved as '{output_path}'")
    elif mode == "decrypt":
        for original, shuffled in zip(all_coords, shuffled_coords):
            r, g, b = src_pixels[shuffled]
            result_pixels[original] = (
                (r - key) % 256,
                (g - key) % 256,
                (b - key) % 256,
            )
        output_path = "decrypted_image.png"
        result_img.save(output_path)
        print(f"Decryption complete: saved as '{output_path}'")
    else:
        raise ValueError("mode must be either 'encrypt' or 'decrypt'")


# --- Usage ---
# process_image("my_photo.jpg", key=123, mode="encrypt")
# process_image("encrypted_image.png", key=123, mode="decrypt")

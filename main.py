import json
import glob
import qrcode
import os

def main():
    # Create a folder for the QR codes so your directory stays clean
    if not os.path.exists("qrcodes"):
        os.makedirs("qrcodes")

    output_file = "combined_uris.txt"

    with open(output_file, "w") as outfile:
        for filename in glob.glob("*.maFile"):
            with open(filename, "r") as infile:
                try:
                    data = json.load(infile)
                    if "uri" in data:
                        uri_value = str(data["uri"])
                        # uri_value = uri_value.replace("otpauth://totp/", "otpauth://steam/")

                        # 1. Save to the text file
                        outfile.write(uri_value + "\n")

                        # 2. Generate QR Code
                        qr = qrcode.QRCode(box_size=10, border=4)
                        qr.add_data(uri_value)
                        qr.make(fit=True)

                        # 3. Save the image (using the json filename as the label)
                        img_name = os.path.splitext(filename)[0] + "_qr.png"
                        img_path = os.path.join("qrcodes", img_name)

                        img = qr.make_image(fill_color="black", back_color="white")
                        img.save(img_path)

                        print(f"Generated QR for: {filename} -> {img_path}")

                except json.JSONDecodeError:
                    print(f"Skipping {filename}: Not a valid JSON file.")

    print(f"\nTask complete! URIs saved to {output_file} and images are in the 'qrcodes' folder.")


if __name__ == "__main__":

   main()
import qrcode as qr
from PIL import Image


Qr = qr.QRCode(version=1, error_correction=qr.constants.ERROR_CORRECT_H, box_size=10, border=4)


Qr.add_data("https://www.instagram.com/sushil_kandel123/")

Qr.make(fit=True)

image = Qr.make_image(fill_color="red", back_color="blue")

image.save("Chad GPT.jpg")
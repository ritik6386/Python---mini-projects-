import qrcode 
# firrst install required pakages using cmmmand pip install qrcode Image

def generate_qrcode(text):
    qr=qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(text)
    qr.make(fit=True)
    img=qr.make_image(fill_color="black", back_color="white")
    img.save("my_qrcode.png")
    
url=input("https://youtu.be/RLJ7NnJ75VMqYyOSv4MHhHrKRpo?si=")
generate_qrcode(url)
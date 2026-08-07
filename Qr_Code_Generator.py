import qrcode

text = input("Enter text or URL to generate QR code: ")

qr = qrcode.make(text)

filename = "qr_code.png"

qr.save(filename)

print("QR Code Save As", filename)

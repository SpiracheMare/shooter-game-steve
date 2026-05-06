from PIL import Image, ImageFilter


class ImageEditor():
    def __init__(self, filename):
        self.filename = filename
        self.original_image = None
    def open(self):
        self.original_image = Image.open(self.filename)
        self.original_image.show()
    def do_left(self):
        self.original_image=self.original_image.transpose(Image.ROTATE_90)
        self.original_image.show()
    def blur(self):
        self.original_image=self.original_image.filter(ImageFilter.BLUR)
        self.original_image.show()

a = ImageEditor("download.jpg")
for i in range(0, 1):
    a.open()
    a.do_left()
    a.blur()

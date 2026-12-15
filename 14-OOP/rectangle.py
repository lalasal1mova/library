class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width +self.height)

    def is_square(self):
        if self.width == self.height:
            return True

        else:
            return False

    def scale(self, factor):
        self.width *= factor
        self.height *= factor

rec_1 = Rectangle(4, 6)
rec_2 = Rectangle(2, 10)
rec_3 = Rectangle(5, 5)

recs = [rec_1, rec_2, rec_3]

max_area =  recs[0].area()

for rec in recs:
    if rec.area() > max_area:
        max_area = rec.area()

print(max_area)
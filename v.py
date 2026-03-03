class Rc:
    def __init__(self,width,height):
        self._width = width
        self._height = height

    @property
    def width(self):
        return f"{self._width:.1f}cm"

    @property
    def height(self):
        return f"{self._height:.1f}cm"

    @width.setter
    def width(self,wi):
        if wi >0:
            self._width = wi
        else:
            print("Width must be greater than 0")

    @height.setter
    def height(self,hi):
        if hi >0:
            self._height = hi
        else:
            print("Height must be greater than 0")

    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")

    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")

ra = Rc(4,3)
ra.width = 1
ra.height = 1

del ra.width
del ra.height

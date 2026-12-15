class Rectangle:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        
    @property
    def area(self):
        return self.width * self.height
    
    @classmethod
    def from_square(cls, side: float):
        return cls(side, side)
    
sq = Rectangle.from_square(4)

print(sq.area())
class Subject:
    def __init__(self, name:str, pages: int=0):
        self.name = name
        self.pages = pages
        
    def __str__(self):
        return f"{self.name}:{self.pages}"
    
    def __len__(self):
        return self.pages
    
    def __repr__(self):
        return f"Subject: ({self.name}:{self.pages})"
    
    def __eq__(self, other):
        return self.pages == other.pages
    
    def result(self, other):
        return self.pages - other.pages
    
    
sb1 = Subject("math", 2)
sb2 = Subject("english")

print(sb1)
print(sb2)
print(len(sb1))
print(len(sb2))
print(repr(sb1))
print(repr(sb2))
print(sb1 == sb2)

print(sb1.result(sb2))
print("hed")

print("Кінець")
class NhaCungCap:
    def __init__(self, ma: str, ten: str, lien_he: str):
        self.ma = ma
        self.ten = ten
        self.lien_he = lien_he

    def __str__(self):
        return f"NhaCungCap {self.ma} {self.ten} {self.lien_he}"
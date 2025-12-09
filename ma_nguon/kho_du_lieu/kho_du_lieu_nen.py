from abc import ABC, abstractmethod

class KhoDuLieuNen(ABC):
    @abstractmethod
    def them(self, obj): pass

    @abstractmethod
    def cap_nhat(self, ma, **truong): pass

    @abstractmethod
    def xoa(self, ma): pass

    @abstractmethod
    def lay(self, ma): pass

    @abstractmethod
    def lay_tat_ca(self): pass

    @abstractmethod
    def tim_kiem(self, dieu_kien_fn): pass
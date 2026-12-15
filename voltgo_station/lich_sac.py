"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so):
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()

    def huy_lich(self, bien_so):
        try:
            vi_tri = self.ds_lich.index(bien_so)
        except ValueError:
            return False
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy", bien_so, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "dat":
            _, bien_so = thao_tac
            self.ds_lich.remove(bien_so)
        else:
            _, bien_so, vi_tri = thao_tac
            self.ds_lich.insert(vi_tri, bien_so)
        self._lam_lai.push(thao_tac)
        return thao_tac[1]

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
            _, bien_so = thao_tac
            self.ds_lich.append(bien_so)
        else:
            _, bien_so, vi_tri = thao_tac
            self.ds_lich.pop(vi_tri)
        self._lich_su.push(thao_tac)
        return thao_tac[1]

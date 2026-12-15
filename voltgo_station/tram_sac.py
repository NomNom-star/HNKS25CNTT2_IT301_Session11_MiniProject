"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một trạm sạc."""
from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20
TOI_DA_UU_TIEN_LIEN_TIEP = 3
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    """Chuẩn hoá biển số và kiểm tra định dạng."""
    if not isinstance(text, str):
        raise ValueError("Biển số không hợp lệ")
    bs = text.strip().upper()
    ok = (len(bs) == 10 and bs[:2].isdigit() and bs[2].isalpha() and bs[2].isascii()
          and bs[3] == "-" and bs[4:7].isdigit() and bs[7] == "." and bs[8:].isdigit())
    if not ok:
        raise ValueError("Biển số không hợp lệ")
    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        try:
            if isinstance(pin_text, bool) or not isinstance(pin_text, (str, int)):
                raise ValueError
            if isinstance(pin_text, str) and not pin_text.strip().isdigit():
                raise ValueError
            pin = int(pin_text)
            if not 0 <= pin <= 100:
                raise ValueError
        except (TypeError, ValueError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        current = self.hang_uu_tien.head
        while current is not None:
            if current.value == bien_so:
                raise ValueError("Xe đã có trong hàng chờ")
            current = current.next
        current = self.hang_thuong.head
        while current is not None:
            if current.value == bien_so:
                raise ValueError("Xe đã có trong hàng chờ")
            current = current.next
        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None
        if (self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP
                and not self.hang_thuong.is_empty()):
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0
        elif not self.hang_uu_tien.is_empty():
            bien_so = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1
        else:
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0
        self.gan_day.append(bien_so)
        return bien_so

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)

    def so_xe_cho(self):
        return self.hang_uu_tien.size(), self.hang_thuong.size()

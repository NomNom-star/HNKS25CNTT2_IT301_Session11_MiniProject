"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tính tiền theo bậc bằng đệ quy."""
    if isinstance(kwh, bool) or not isinstance(kwh, int) or kwh < 0:
        raise ValueError("Số kWh phải là số nguyên không âm")
    if kwh == 0:
        return 0
    if not bang_gia:
        raise ValueError("Bảng giá không hợp lệ")
    gioi_han, don_gia = bang_gia[0]
    if gioi_han is None:
        return kwh * don_gia
    if gioi_han <= 0:
        raise ValueError("Bảng giá không hợp lệ")
    if kwh <= gioi_han:
        return kwh * don_gia
    return gioi_han * don_gia + tien_sac(kwh - gioi_han, bang_gia[1:])


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".") + "đ"

"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    text = text.strip()
    if len(text) != 10 or text[4] != "-" or text[7] != "-":
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    parts = text.split("-")
    if len(parts) != 3:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    if not all(part.isdigit() for part in parts):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    year = int(parts[0])
    month = int(parts[1])
    day = int(parts[2])
    if year < 2020 or year > 2040 or month < 1 or month > 12 or day < 1 or day > 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    return text

def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    code = code.strip().upper()
    drug = drug.strip()
    if code == "":
        raise ValueError("Mã lô không được để trống")
    if drug == "":
        raise ValueError("Tên thuốc không được để trống")
    for lot in lots:
        if lot[0].upper() == code:
            raise ValueError(f"Mã lô đã có: {code}")
    date_text = check_date(date_text)
    lots.append([code, drug, date_text])
    return code

def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    result = [lot[:] for lot in lots]
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and (result[j][2] > key[2] or
                          (result[j][2] == key[2] and result[j][0] > key[0])):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result

def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if len(lots) == 0:
        raise ValueError("Kho trống")
    ordered = sort_by_expiry(lots)
    first_lot = ordered[0]
    lots.remove(first_lot)
    return first_lot

def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today_text = check_date(today_text)
    result = []
    for lot in lots:
        if lot[2] < today_text:
            result.append(lot)
    return sort_by_expiry(result)
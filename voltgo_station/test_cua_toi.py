"""Tự kiểm thử FR-01 đến FR-03 bằng assert và try/except.""" 
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0
    try:
        q.dequeue()
        assert False
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"
    q.enqueue("A")
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("B")
    assert q.peek() == "B"


def test_queue_roi_dau_giua_cuoi():
    q = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.roi_hang("C") is True
    assert q.roi_hang("D") is True
    assert q.to_list() == ["B"]
    assert q.head is q.tail and q.size() == 1
    assert q.roi_hang("X") is False
    assert q.dequeue() == "B"
    assert q.head is None and q.tail is None


def test_queue_xoa_node_duy_nhat_va_them_lai():
    q = LinkedQueue()
    q.enqueue(1)
    assert q.roi_hang(1) is True
    assert q.head is None and q.tail is None
    q.enqueue(2)
    assert q.dequeue() == 2


def test_stack_lifo_va_clear():
    s = LinkedStack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and s.size() == 2
    assert s.pop() == 2
    s.clear()
    assert s.is_empty() and s.size() == 0
    try:
        s.pop()
        assert False
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"


def test_stack_peek_rong():
    s = LinkedStack()
    try:
        s.peek()
        assert False
    except IndexError as loi:
        assert str(loi) == "ngăn xếp rỗng"


def test_lich_dat_huy_va_hoan_tac():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.huy_lich("A") is True
    assert lich.ds_lich == ["B"]
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A", "B"]


def test_lich_hoan_tac_lam_lai_dat():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["A"]


def test_lich_thao_tac_moi_xoa_redo_va_trung():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    try:
        lich.dat_lich("B")
        assert False
    except ValueError as loi:
        assert str(loi) == "Xe đã có lịch sạc"

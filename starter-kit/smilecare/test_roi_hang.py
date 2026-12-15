"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục smilecare: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    hang = LinkedQueue()
    hang.enqueue("BN001")
    hang.enqueue("BN002")
    hang.enqueue("BN003")

    # Bệnh nhân cuối hàng rời đi
    assert hang.roi_hang("BN003") is True

    # Thêm bệnh nhân mới: nếu tail không lùi về BN002 thì BN004 sẽ bị mất
    hang.enqueue("BN004")

    assert hang.to_list() == ["BN001", "BN002", "BN004"]


def test_roi_benh_nhan_dau_hang():
    hang = LinkedQueue()
    hang.enqueue("BN001")
    hang.enqueue("BN002")

    # Bệnh nhân đầu hàng rời đi phải trả True (không bị bỏ qua)
    assert hang.roi_hang("BN001") is True

    # Người được gọi khám tiếp theo là BN002, và hàng đã hết người
    assert hang.dequeue() == "BN002"
    assert hang.is_empty()
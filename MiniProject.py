import logging

# Yêu cầu 2: Cấu hình lại basicConfig để hiển thị đầy đủ từ DEBUG đến ERROR
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def get_discount_rate(tier: str, quantity: int) -> float:
    """Tính toán tỷ lệ chiết khấu dựa trên hạng thành viên và số lượng mua.

    Tuân thủ Clean Code, PEP 8 và xử lý ngoại lệ nghiêm ngặt.
    """
    logger.debug(f"Đang tính toán chiết khấu cho hạng {tier} với số lượng {quantity}")

    # Yêu cầu 2: Ném ngoại lệ ValueError chặn dữ liệu sai thay vì trả về 0.0
    if quantity <= 0:
        logger.error(f"Lỗi runtime: Số lượng nhập vào không hợp lệ ({quantity})")
        raise ValueError("Quantity must be positive")

    # Xác định tỷ lệ chiết khấu cơ sở theo từng hạng thành viên
    tier = tier.lower().strip()  # Chuẩn hóa chuỗi tránh lỗi khoảng trắng/chữ hoa
    if tier == "silver":
        rate = 0.05
    elif tier == "gold":
        rate = 0.10
    elif tier == "diamond":
        rate = 0.15
    else:
        rate = 0.0
        logger.warning(f"Hạng thành viên '{tier}' không tồn tại trong hệ thống.")

    # Yêu cầu 2: Khắc phục lỗi logic tính chiết khấu biên (Sử dụng +=)
    if quantity >= 50:
        rate += 0.05
        logger.debug(f"Đại lý đạt mốc số lượng lớn (>=50). Thưởng thêm 5% chiết khấu.")

    return rate


def calculate_agency_total(price: float, quantity: int, tier: str) -> float:
    """Tính tổng tiền sau khi đã áp dụng chiết khấu cho đại lý."""
    if price < 0:
        logger.error(f"Lỗi đầu vào: Đơn giá âm ({price})")
        raise ValueError("Đơn giá không được âm")

    # Gọi hàm tính tỷ lệ chiết khấu (có thể ném ra lỗi nếu quantity <= 0)
    rate = get_discount_rate(tier, quantity)

    final_price = price * (1 - rate) * quantity
    logger.info(
        f"Xử lý thành công | Hạng: {tier} | SL: {quantity} | "
        f"Tỷ lệ CK: {rate*100}% | Tổng tiền: {final_price:.2f}"
    )
    return final_price


if __name__ == "__main__":
    logger.info("--- BẮT ĐẦU CHẠY KIỂM THỬ HỆ THỐNG ---")

    # Case 1: Kiểm tra lỗi logic biên (Hạng Gold, SL 50) -> Kỳ vọng CK đạt 10% + 5% = 15%
    try:
        calculate_agency_total(100, 50, "gold")
    except ValueError as e:
        logger.error(f"Case 1 thất bại do ngoại lệ: {e}")

    # Case 2: Kiểm tra dữ liệu đầu vào lỗi (SL âm) -> Kỳ vọng ném lỗi ValueError chặn chương trình
    try:
        calculate_agency_total(100, -5, "silver")
    except ValueError as e:
        logger.info(f"Chặn thành công dữ liệu sai thông qua ngoại lệ: {e}")

    logger.info("--- KẾT THÚC KIỂM THỬ ---")
import unittest
import math
# Hàm nghiệp vụ xử lý logic tính giá đơn hàng động của hệ thống E-commerce SPA
def calculate_ecomm_price(price: float, vip: str, prepay: bool) -> float:
    # Nguyên tắc Clean Code: Kiểm tra tính hợp lệ dữ liệu đầu vào (Defensiveness)
    if price < 0:
        raise ValueError("Giá trị đơn hàng đầu vào không được phép là số âm.")[cite: 5] 
    reduction_percentage = 0
    # 1. Phân tích phân vùng tương đương cho giá trị đơn hàng gốc
    if price >= 200:
        reduction_percentage = 8
    elif price >= 100 and price < 200:
        reduction_percentage = 4
        
    # 2. Xử lý gộp trạng thái VIP của khách hàng
    if vip == 'normal':
        reduction_percentage += 1
    elif vip == 'premium':
        reduction_percentage += 3
    elif vip == 'none':
        reduction_percentage += 0
    # 3. Xử lý gộp ưu đãi cho phương thức thanh toán trước trực tuyến
    if prepay:
        reduction_percentage += 3
    # Tính toán số tiền thực tế khách hàng phải trả cuối cùng
    total_payable = price * (100 - reduction_percentage) / 100
    # Đảm bảo độ chính xác euro cents bằng cách làm tròn 2 chữ số thập phân[cite: 4]
    return round(total_payable, 2)
# Lớp kiểm thử đơn vị tự động áp dụng kỹ thuật tham số hóa đầu vào nâng cao
class TestEcommPricingSystem(unittest.TestCase):
    def test_pricing_decision_table_and_boundaries(self):
        # Bộ dữ liệu kịch bản được thiết kế khoa học từ bảng quyết định và giá trị biên
        test_suite_cases = [
            {"id": "TC-PRICING-01", "price": 50.0, "vip": "none", "prepay": False, "expected": 50.0},
            {"id": "TC-PRICING-02", "price": 99.99, "vip": "none", "prepay": False, "expected": 99.99},
            {"id": "TC-PRICING-03", "price": 100.0, "vip": "none", "prepay": False, "expected": 96.0},
            {"id": "TC-PRICING-04", "price": 150.0, "vip": "normal", "prepay": False, "expected": 142.5},
            {"id": "TC-PRICING-05", "price": 200.0, "vip": "none", "prepay": False, "expected": 184.0},
            {"id": "TC-PRICING-06", "price": 250.0, "vip": "none", "prepay": True, "expected": 222.5},
            {"id": "TC-PRICING-07", "price": 300.0, "vip": "normal", "prepay": True, "expected": 264.0},
            {"id": "TC-PRICING-08", "price": 500.0, "vip": "premium", "prepay": True, "expected": 430.0},
        ]
        # Duyệt qua từng kịch bản kiểm thử độc lập trong tập dữ liệu suite[cite: 5]
        for test_case in test_suite_cases:
            with self.subTest(case_id=test_case["id"]):
                actual_result = calculate_ecomm_price(
                    test_case["price"], 
                    test_case["vip"], 
                    test_case["prepay"]
                )
                # Thực hiện khẳng định tự động (Assertion) để kiểm tra tính đúng đắn hệ thống[cite: 2, 5]
                self.assertEqual(
                    actual_result, 
                    test_case["expected"], 
                    f"Thất bại lỗi tại kịch bản {test_case['id']}: Kỳ vọng {test_case['expected']} nhưng thực tế nhận về {actual_result}"
                )
if __name__ == "__main__":
    unittest.main()
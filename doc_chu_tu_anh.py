# --- BƯỚC 1: NHẬP CÁC "CÔNG CỤ" (THƯ VIỆN) CẦN THIẾT ---
# Dòng này để nhập công cụ xử lý ảnh từ thư viện Pillow.
from PIL import Image
# Dòng này để nhập công cụ "phiên dịch" nói chuyện với Tesseract.
import pytesseract

# --- BƯỚC 2: CÀI ĐẶT ĐƯỜNG DẪN TỚI TESSERACT (CHỈ CẦN NẾU BƯỚC 1.1 KHÔNG THÀNH CÔNG) ---
# Em có thể bỏ qua dòng này vì Tesseract của em đã chạy tốt ở Command Prompt.
pytesseract.pytesseract.tesseract_cmd = r'C:\Users\Xi Trum\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

# --- BƯỚC 3: MỞ ẢNH VÀ TRÍCH XUẤT CHỮ ---
try:
    # Em hãy thay 'hinhanh.png' bằng tên file ảnh của em.
    # Nhớ là file ảnh và file code này phải nằm CÙNG MỘT THƯ MỤC nhé!
    duong_dan_anh = 'hinhanh.png'

    # Dùng công cụ Image để mở file ảnh từ đường dẫn ở trên.
    anh_can_doc = Image.open(duong_dan_anh)

    # Dùng "người phiên dịch" pytesseract để biến ảnh thành chữ.
    # lang='vie+eng' nghĩa là nhờ Tesseract đọc cả Tiếng Việt và Tiếng Anh.
    chu_trich_xuat = pytesseract.image_to_string(anh_can_doc, lang='vie+eng')

    # --- BƯỚC 4: IN KẾT QUẢ RA MÀN HÌNH ---
    print("--- CHỮ ĐỌC ĐƯỢC TỪ ẢNH ---")
    print(chu_trich_xuat)
    print("-----------------------------")

# Dùng để báo lỗi nếu không tìm thấy file ảnh.
except FileNotFoundError:
    print(f"Lỗi: Không tìm thấy file ảnh có tên là '{duong_dan_anh}'.")
    print("Mẹo: Em hãy kiểm tra lại tên file và đảm bảo file ảnh ở cùng thư mục với file code nhé!")
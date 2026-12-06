Bạn chỉ cần làm theo 4 bước sau:
Bước 1:Tải file về
Bước 2:Lưu ảnh bạn muốn nén với đuôi jpg vào cùng tệp với file vừa tải
Bước 3:Mở VS Code → chọn File → Open Folder(nhớ cài môi trường)
Bước 4:Mở svd_compress.py và sửa 2 dòng ở cuối file:
  Copy ảnh (ví dụ anh_cua_toi.jpg) vào cùng thư mục svd_image_compression, rồi sửa:
  IMAGE_PATH = "anh_cua_toi.jpg"
  GRAYSCALE = False  # Để False nếu là ảnh màu, True nếu muốn nén ảnh đen trắng
Bước 5:Nhấn CTRL S để lưu file rồi chạy

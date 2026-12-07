# Nén ảnh bằng Truncated SVD

Chương trình Python minh họa nén ảnh (ảnh xám hoặc ảnh màu RGB) bằng phương pháp phân tích giá trị kỳ dị cắt cụt (**Truncated SVD**), kèm tính toán các chỉ số đánh giá (`CR`, tỷ lệ tiết kiệm dung lượng, năng lượng giữ lại, `MSE`, `PSNR`) và trực quan hóa bằng `matplotlib`.

## Yêu cầu hệ thống

- Python 3.9 trở lên

## Hướng dẫn cài đặt và chạy

### 1. Clone repository

```bash
git clone https://github.com/NguyenDuong-data/SVD.git
cd SVD
```

### 2. Tạo và kích hoạt môi trường ảo

**Trên Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Trên macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Cài đặt thư viện cần thiết

```bash
pip install -r requirements.txt
```

### 4. Chạy chương trình

```bash
python svd_compress.py
```

Hoặc truyền trực tiếp đường dẫn ảnh của bạn qua dòng lệnh:

```bash
python svd_compress.py duong_dan_toi_anh.jpg
```

## Tùy chỉnh ảnh đầu vào

Mở file `svd_compress.py` và chỉnh sửa phần `if __name__ == "__main__":`:

- `IMAGE_PATH = None`: Chạy với ảnh mẫu 512x512 tự tạo.
- `IMAGE_PATH = "duong_dan_toi_anh.jpg"`: Chạy với file ảnh của riêng bạn.
- `GRAYSCALE = True`: Nén ảnh xám (1 kênh) hoặc đổi thành `False` để nén ảnh màu RGB (3 kênh).

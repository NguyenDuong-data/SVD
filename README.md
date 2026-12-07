# Nén ảnh bằng Truncated SVD

Chương trình Python minh họa nén ảnh (ảnh xám hoặc ảnh màu RGB) bằng phương pháp phân tích giá trị kỳ dị cắt cụt (**Truncated SVD**), kèm tính toán các chỉ số đánh giá (`CR`, tỷ lệ tiết kiệm dung lượng, năng lượng giữ lại, `MSE`, `PSNR`) và trực quan hóa bằng `matplotlib`.

## Yêu cầu hệ thống

- Python 3.9 trở lên

## Chạy nhanh 1-click trên Windows (khuyên dùng)

1. Bấm **`<> Code`** → **Download ZIP** và giải nén (hoặc `git clone https://github.com/NguyenDuong-data/SVD.git`).
2. **Bấm đúp chuột vào file `run.bat`** — chương trình sẽ tự động thiết lập Python 3.12 (nếu máy chưa cài Python), tạo `.venv`, cài thư viện ở lần chạy đầu và mở kết quả ngay.
3. **Nén ảnh riêng của bạn:** Kéo-thả trực tiếp file ảnh của bạn lên biểu tượng file `run.bat`!

---

## Hướng dẫn chạy thủ công (Windows / macOS / Linux)

### Bước 1: Tải mã nguồn về máy

**Cách 1 — Không dùng Git (tải trực tiếp từ GitHub):**
1. Bấm nút **`<> Code`** trên trang GitHub → chọn **Download ZIP**.
2. Giải nén file vừa tải ra một thư mục (ví dụ `SVD-main`).
3. Mở thư mục đó bằng **VS Code** (hoặc mở **Terminal / PowerShell** ngay trong thư mục vừa giải nén).

**Cách 2 — Dùng Git:**
```bash
git clone https://github.com/NguyenDuong-data/SVD.git
cd SVD
```

### Bước 2: Tạo và kích hoạt môi trường ảo (khuyên dùng)

**Trên Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
> *Lưu ý:* Nếu PowerShell báo lỗi chặn chạy script, bạn có thể dùng CMD chạy `.venv\Scripts\activate.bat`, hoặc dùng thẳng `.\.venv\Scripts\python.exe` thay cho `python` ở các bước bên dưới.

**Trên macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Bước 3: Cài đặt thư viện cần thiết

```bash
pip install -r requirements.txt
```

### Bước 4: Chạy chương trình

```bash
python svd_compress.py
```

Chương trình sẽ tự động chạy với ảnh mẫu `sample.jpg`, in bảng đánh giá định lượng ra Terminal và hiển thị 3 cửa sổ biểu đồ trực quan.

## Chạy bằng ảnh riêng của bạn

- **Cách 1 (không cần sửa code):** Truyền đường dẫn ảnh trực tiếp qua dòng lệnh:
  ```bash
  python svd_compress.py duong_dan_toi_anh.jpg
  ```
- **Cách 2 (trong VS Code):** Copy ảnh vào cùng thư mục dự án, mở `svd_compress.py` và chỉnh sửa phần `if __name__ == "__main__":`:
  - `IMAGE_PATH = "sample.jpg"` → đổi thành tên file ảnh của bạn (hoặc `None` để dùng ảnh toán học 512x512 tự tạo).
  - `GRAYSCALE = False` → giữ `False` để nén ảnh màu RGB (3 kênh), hoặc đổi thành `True` để nén ảnh xám (1 kênh).
  - Lưu file (`Ctrl + S`) rồi bấm nút **▶ (Run Python File)**.

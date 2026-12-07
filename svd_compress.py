import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import os
import sys


def create_sample_image(size=512):
    """Tạo ảnh mẫu có cấu trúc hình học và chuyển sắc nếu người dùng chưa truyền file ảnh."""
    x = np.linspace(-3, 3, size)
    y = np.linspace(-3, 3, size)
    X, Y = np.meshgrid(x, y)
    R = np.sqrt(X**2 + Y**2)
    img = (
        127.5
        + 60 * np.sin(3 * R) * np.exp(-0.2 * R)
        + 40 * np.cos(2 * X) * np.sin(2 * Y)
        + 25 * ((X**2 + Y**2 < 1.5).astype(float))
    )
    return np.clip(img, 0, 255).astype(np.float64)


def load_image(image_path=None, grayscale=True):
    """Đọc ảnh từ đường dẫn hoặc tạo ảnh mẫu nếu không có file."""
    if image_path:
        resolved_path = image_path
        if not os.path.exists(resolved_path):
            script_dir_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)), image_path
            )
            if os.path.exists(script_dir_path):
                resolved_path = script_dir_path
        if os.path.exists(resolved_path):
            img = Image.open(resolved_path)
            if grayscale:
                img = img.convert("L")
            else:
                img = img.convert("RGB")
            return np.array(img, dtype=np.float64)
    print("Không tìm thấy file ảnh đầu vào -> Sử dụng ảnh mẫu 512x512.")
    sample = create_sample_image(512)
    if grayscale:
        return sample
    return np.stack([sample, np.rot90(sample), np.flipud(sample)], axis=-1)


def svd_compress_channel(channel, k):
    """Nén một kênh ma trận 2D bằng Truncated SVD hạng k."""
    U, S, Vt = np.linalg.svd(channel, full_matrices=False)
    reconstructed = (U[:, :k] * S[:k]) @ Vt[:k, :]
    return np.clip(reconstructed, 0, 255), S


def compute_metrics(original, reconstructed, singular_values_list, k):
    """Tính toán các chỉ số nén và chất lượng ảnh."""
    m, n = original.shape[:2]
    num_channels = 1 if original.ndim == 2 else original.shape[2]

    # Dung lượng lưu trữ
    orig_params = m * n * num_channels
    comp_params = k * (m + n + 1) * num_channels
    compression_ratio = orig_params / comp_params
    space_saving = (1 - comp_params / orig_params) * 100

    # Năng lượng giữ lại (trung bình trên các kênh)
    energies = []
    for S in singular_values_list:
        energies.append(np.sum(S[:k] ** 2) / np.sum(S**2) * 100)
    energy_retained = np.mean(energies)

    # Sai số MSE, PSNR và sai số tương đối Frobenius
    mse = np.mean((original - reconstructed) ** 2)
    psnr = float("inf") if mse == 0 else 10 * np.log10((255.0**2) / mse)
    rel_frob_error = np.linalg.norm(original - reconstructed) / np.linalg.norm(original) * 100

    return {
        "k": k,
        "comp_params": comp_params,
        "cr": compression_ratio,
        "saving_pct": space_saving,
        "energy_pct": energy_retained,
        "mse": mse,
        "psnr": psnr,
        "rel_error_pct": rel_frob_error,
    }


def compress_image(img, k_values):
    """Thực hiện nén ảnh theo danh sách các giá trị k."""
    is_gray = img.ndim == 2
    channels = [img] if is_gray else [img[:, :, c] for c in range(3)]

    # Tính SVD một lần cho mỗi kênh để tối ưu tốc độ
    svd_cache = [np.linalg.svd(ch, full_matrices=False) for ch in channels]
    singular_values_list = [S for (_, S, _) in svd_cache]

    results = {}
    metrics_list = []

    for k in k_values:
        rec_channels = []
        for U, S, Vt in svd_cache:
            rec = (U[:, :k] * S[:k]) @ Vt[:k, :]
            rec_channels.append(np.clip(rec, 0, 255))

        rec_img = rec_channels[0] if is_gray else np.stack(rec_channels, axis=-1)
        results[k] = rec_img
        metrics_list.append(compute_metrics(img, rec_img, singular_values_list, k))

    return results, metrics_list, singular_values_list


def print_evaluation_table(metrics_list, img_shape):
    """In bảng đánh giá định lượng."""
    m, n = img_shape[:2]
    c = 1 if len(img_shape) == 2 else img_shape[2]
    print(f"\nKích thước ảnh gốc: {m} x {n} (số kênh: {c}, tổng số phần tử: {m*n*c:,})")
    print("-" * 92)
    print(
        f"{'k':>5} | {'Phần tử lưu':>12} | {'Tỷ lệ nén (CR)':>14} | "
        f"{'Tiết kiệm (%)':>13} | {'Năng lượng (%)':>14} | {'MSE':>8} | {'PSNR (dB)':>9}"
    )
    print("-" * 92)
    for m_item in metrics_list:
        print(
            f"{m_item['k']:>5} | {m_item['comp_params']:>12,} | {m_item['cr']:>13.2f}x | "
            f"{m_item['saving_pct']:>12.2f}% | {m_item['energy_pct']:>13.4f}% | "
            f"{m_item['mse']:>8.2f} | {m_item['psnr']:>9.2f}"
        )
    print("-" * 92)


def plot_results(original, results, metrics_list, singular_values_list):
    """Vẽ 3 hình trực quan hóa kết quả nén và sự đánh đổi."""
    is_gray = original.ndim == 2
    k_values = [m["k"] for m in metrics_list]

    # Hình 1: So sánh trực quan ảnh gốc và các ảnh khôi phục
    n_plots = len(k_values) + 1
    cols = 3
    rows = int(np.ceil(n_plots / cols))
    fig1, axes = plt.subplots(rows, cols, figsize=(14, 4.5 * rows))
    axes = axes.flatten()

    if is_gray:
        axes[0].imshow(original, cmap="gray", vmin=0, vmax=255)
    else:
        axes[0].imshow(original.astype(np.uint8))
    axes[0].set_title(f"Ảnh gốc ({original.shape[0]}x{original.shape[1]})")
    axes[0].axis("off")

    for idx, m_item in enumerate(metrics_list, start=1):
        k = m_item["k"]
        rec = results[k]
        if is_gray:
            axes[idx].imshow(rec, cmap="gray", vmin=0, vmax=255)
        else:
            axes[idx].imshow(rec.astype(np.uint8))
        axes[idx].set_title(
            f"k = {k} | CR = {m_item['cr']:.2f}x\n"
            f"PSNR = {m_item['psnr']:.2f} dB | E = {m_item['energy_pct']:.2f}%"
        )
        axes[idx].axis("off")

    for j in range(n_plots, len(axes)):
        axes[j].axis("off")
    plt.tight_layout()

    # Hình 2: Phân bố giá trị kỳ dị (log scale) và Năng lượng tích lũy
    S = singular_values_list[0]
    cum_energy = np.cumsum(S**2) / np.sum(S**2) * 100

    fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.5))
    ax1.semilogy(np.arange(1, len(S) + 1), S, color="navy", linewidth=1.8)
    ax1.set_title("Phân bố giá trị kỳ dị $\\sigma_i$ (thang log)")
    ax1.set_xlabel("Chỉ số $i$")
    ax1.set_ylabel("$\\sigma_i$")
    ax1.grid(True, linestyle="--", alpha=0.5)

    ax2.plot(np.arange(1, len(S) + 1), cum_energy, color="darkorange", linewidth=2)
    ax2.axhline(99, color="green", linestyle="--", label="Ngưỡng 99% năng lượng")
    ax2.set_title("Tỷ lệ năng lượng tích lũy theo $k$")
    ax2.set_xlabel("Số thành phần kỳ dị giữ lại ($k$)")
    ax2.set_ylabel("Năng lượng giữ lại (%)")
    ax2.legend()
    ax2.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    # Hình 3: Đánh đổi giữa Tỷ lệ nén (CR) và Chất lượng ảnh (PSNR)
    crs = [m["cr"] for m in metrics_list]
    psnrs = [m["psnr"] for m in metrics_list]

    fig3, ax3 = plt.subplots(figsize=(8, 5))
    ax3.plot(k_values, psnrs, "o-", color="teal", linewidth=2, label="PSNR (dB)")
    ax3.set_xlabel("Hạng xấp xỉ $k$")
    ax3.set_ylabel("PSNR (dB)", color="teal")
    ax3.tick_params(axis="y", labelcolor="teal")
    ax3.grid(True, linestyle="--", alpha=0.5)

    ax4 = ax3.twinx()
    ax4.plot(k_values, crs, "s--", color="crimson", linewidth=2, label="Tỷ lệ nén (CR)")
    ax4.set_ylabel("Tỷ lệ nén CR (lần)", color="crimson")
    ax4.tick_params(axis="y", labelcolor="crimson")

    plt.title("Sự đánh đổi giữa Chất lượng ảnh (PSNR) và Tỷ lệ nén (CR) theo $k$")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # Thay đường dẫn ảnh của bạn vào IMAGE_PATH (ví dụ: "lena.jpg"), hoặc để None để chạy ảnh mẫu
    # Hoặc truyền trực tiếp qua dòng lệnh: python svd_compress.py duong_dan_anh.jpg
    IMAGE_PATH = sys.argv[1] if len(sys.argv) > 1 else None
    GRAYSCALE = False  # Đổi thành True nếu muốn nén ảnh xám (1 kênh)

    img = load_image(IMAGE_PATH, grayscale=GRAYSCALE)
    max_k = min(img.shape[0], img.shape[1])

    # Chọn các mức k phù hợp với kích thước ảnh
    k_values = [k for k in [5, 15, 30, 60, 120] if k < max_k]

    results, metrics_list, singular_values_list = compress_image(img, k_values)
    print_evaluation_table(metrics_list, img.shape)
    plot_results(img, results, metrics_list, singular_values_list)

import argparse
from pathlib import Path
import cv2
import numpy as np


def tespit_yatay_izdusum(img_bgr: np.ndarray, roi_box: tuple[float, float, float, float]) -> float:
    h, w, _ = img_bgr.shape
    x1, y1, x2, y2 = [
        int(roi_box[0] * w),
        int(roi_box[1] * h),
        int(roi_box[2] * w),
        int(roi_box[3] * h),
    ]
    roi = img_bgr[max(0, y1) : min(h, y2), max(0, x1) : min(w, x2)]
    if roi.size == 0:
        return 0.5

    b, g, r = cv2.split(roi.astype(np.float32))
    sinyal = cv2.GaussianBlur(np.abs(r - b), (9, 9), 0)
    yatay_profil = np.mean(sinyal, axis=1)
    gradyan = np.abs(np.diff(yatay_profil))
    if gradyan.size == 0:
        return 0.5
    satir_idx = int(np.argmax(gradyan))
    return satir_idx / max(1, roi.shape[0] - 1)


def tespit_yatay_kenar(img_bgr: np.ndarray, roi_box: tuple[float, float, float, float]) -> float:
    h, w, _ = img_bgr.shape
    x1, y1, x2, y2 = [
        int(roi_box[0] * w),
        int(roi_box[1] * h),
        int(roi_box[2] * w),
        int(roi_box[3] * h),
    ]
    roi = img_bgr[max(0, y1) : min(h, y2), max(0, x1) : min(w, x2)]
    if roi.size == 0:
        return 0.5

    gri = cv2.GaussianBlur(cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY), (7, 7), 0)
    sobel_y = np.abs(cv2.Sobel(gri, cv2.CV_32F, 0, 1, ksize=3))
    profil = cv2.GaussianBlur(np.mean(sobel_y, axis=1).reshape(-1, 1), (1, 15), 0).flatten()
    satir_idx = int(np.argmax(profil))
    return satir_idx / max(1, roi.shape[0] - 1)


def siniflandir(doluluk_orani: float, eksik_esik: float, fazla_esik: float) -> str:
    if doluluk_orani > eksik_esik:
        return "eksik"
    if doluluk_orani < fazla_esik:
        return "fazla"
    return "uygun"


def calistir(veri_klasoru: Path, split_adi: str, yontem: str, eksik_esik: float, fazla_esik: float) -> None:
    roi_box = (0.30, 0.20, 0.70, 0.85)
    klasor = veri_klasoru / split_adi
    uzantilar = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
    dosyalar = sorted(
        [p for p in klasor.iterdir() if p.is_file() and p.suffix.lower() in uzantilar]
    )

    if not dosyalar:
        print(f"{klasor} icinde goruntu bulunamadi.")
        return

    sayac = {"eksik": 0, "uygun": 0, "fazla": 0}
    for p in dosyalar:
        img = cv2.imread(str(p))
        if img is None:
            continue
        oran = tespit_yatay_kenar(img, roi_box) if yontem == "kenar" else tespit_yatay_izdusum(img, roi_box)
        tahmin = siniflandir(oran, eksik_esik, fazla_esik)
        sayac[tahmin] += 1
        print(f"{p.name}: oran={oran:.3f} -> {tahmin}")

    print(f"\nToplam okunan ({split_adi}): {sum(sayac.values())} | {sayac}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--split", type=str, default="dev", choices=["dev", "test"])
    parser.add_argument("--method", type=str, default="izdusum", choices=["izdusum", "kenar"])
    parser.add_argument("--eksik-esik", type=float, default=0.65)
    parser.add_argument("--fazla-esik", type=float, default=0.35)
    args = parser.parse_args()
    calistir(args.data_dir, args.split, args.method, args.eksik_esik, args.fazla_esik)
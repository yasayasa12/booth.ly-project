"""Konfigurasi global booth.ly: ukuran strip, daftar frame, warna, filter."""
from dataclasses import dataclass
from pathlib import Path

# ---------- Path ----------
BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
FRAMES_DIR = ASSETS_DIR / "frames"
FONTS_DIR = ASSETS_DIR / "fonts"      # opsional: taruh .ttf di sini
GALLERY_DIR = BASE_DIR / "gallery"
STRIPS_DIR = GALLERY_DIR / "strips"
PHOTOS_DIR = GALLERY_DIR / "photos"
DB_PATH = GALLERY_DIR / "gallery.db"

# ---------- Window & font ----------
APP_TITLE = "booth.ly"
WINDOW_SIZE = "1100x760"
MIN_WINDOW = (1000, 720)
FONT_SERIF = "Georgia"        # ganti ke "Playfair Display" kalau sudah terinstall
FONT_SANS = "Segoe UI"        # ganti ke "Plus Jakarta Sans" kalau sudah terinstall

COLORS = {
    "bg": "#FDF9F6",
    "card": "#FFFFFF",
    "text": "#2C2220",
    "sub": "#7D6E68",
    "accent": "#B05263",
    "accent_hover": "#964556",
    "border": "#E6DDD5",
    "soft": "#F7EDEA",
    "danger": "#B3402F",
}

# ---------- Strip (ukuran asli PNG frame) ----------
STRIP_SIZE = (180, 560)
SLOT_SIZE = (148, 106)
SLOT_POSITIONS = [(16, 16), (16, 132), (16, 248), (16, 364)]   # (x, y) kiri-atas tiap slot
FOOTER_TOP = 470            # area kosong di bawah slot (untuk teks frame classic)
EXPORT_SCALE = 3            # hasil export = 540 x 1680 px

# ---------- Kamera & sesi foto ----------
CAMERA_INDEX = 0
PREVIEW_SIZE = (586, 420)   # rasio sama dengan slot foto, jadi preview = hasil akhir
COUNTDOWN_OPTIONS = (3, 5)
DEFAULT_COUNTDOWN = 3
INTERVAL_SECONDS = 5        # jeda antar foto
FLASH_MS = 600


@dataclass(frozen=True)
class Frame:
    id: str
    name: str
    category: str           # "classic" | "aesthetic"
    file: str               # nama file di assets/frames
    description: str


@dataclass(frozen=True)
class ClassicColor:
    id: str
    label: str
    bg: str
    border: str
    text: str
    sub: str


@dataclass(frozen=True)
class FilterOption:
    id: str
    label: str
    description: str


FRAMES = [
    Frame("classic", "Classic Frame", "classic", "classic frame.png",
          "Bingkai minimalis. Pilih warna White, Pink, Cream, atau Black setelah foto."),
    Frame("koala", "Koala", "aesthetic", "koala.png", "Illustrated studio edition"),
    Frame("pinkcake", "Pink Cake", "aesthetic", "pinkcake.png", "Illustrated studio edition"),
    Frame("pinky-strips", "Pinky Strips", "aesthetic", "pinky strips.png", "Illustrated studio edition"),
    Frame("polkadot", "Polkadot Bunga Hitam", "aesthetic", "polkadot bunga hitam.png", "Illustrated studio edition"),
    Frame("red-circus", "Red Circus", "aesthetic", "red circus.png", "Illustrated studio edition"),
    Frame("stars-pink", "Stars Pink", "aesthetic", "stars pink.png", "Illustrated studio edition"),
    Frame("strip-choco", "Strip Choco", "aesthetic", "strip choco.png", "Illustrated studio edition"),
]

CLASSIC_COLORS = [
    ClassicColor("white", "Pure White", "#FFFFFF", "#E8DFD8", "#2C2220", "#7D6E68"),
    ClassicColor("pink", "Blush Pink", "#F7DDE1", "#E9C4CB", "#4E2A30", "#87575F"),
    ClassicColor("cream", "Warm Cream", "#F5EDE3", "#E3D5C5", "#3B2F2A", "#7A6B63"),
    ClassicColor("black", "Noir Black", "#231E1D", "#3A3230", "#F7F1EC", "#B8ACA6"),
]

FILTERS = [
    FilterOption("natural", "Natural", "True-to-life warmth"),
    FilterOption("vintage", "Vintage", "Golden film tones"),
    FilterOption("soft", "Soft", "Airy pastel glow"),
    FilterOption("bw", "Black & White", "Editorial monochrome"),
]


def get_frame(frame_id: str) -> Frame:
    return next((f for f in FRAMES if f.id == frame_id), FRAMES[0])


def get_classic_color(color_id: str) -> ClassicColor:
    return next((c for c in CLASSIC_COLORS if c.id == color_id), CLASSIC_COLORS[0])


def get_filter(filter_id: str) -> FilterOption:
    return next((f for f in FILTERS if f.id == filter_id), FILTERS[0])

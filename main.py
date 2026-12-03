"""booth.ly: photobooth desktop app (customtkinter). Jalankan: python main.py"""
import customtkinter as ctk

import config
from components.navbar import Navbar
from pages.camera_studio import CameraStudioPage
from pages.edit_download import EditDownloadPage
from pages.frame_selection import FrameSelectionPage
from pages.gallery import GalleryPage
import pages.retake
from pages.welcome import WelcomePage
from utils import gallery_db
from utils.camera import Camera

CAMERA_PAGES = ("camera_studio", "retake")


class BoothApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("light")
        self.title(config.APP_TITLE)
        self.geometry(config.WINDOW_SIZE)
        self.minsize(*config.MIN_WINDOW)
        self.configure(fg_color=config.COLORS["bg"])

        gallery_db.init_db()
        self.camera = Camera()

        # ---- state yang dibagi antar halaman ----
        self.selected_frame_id = config.FRAMES[0].id
        self.classic_color = "white"
        self.filter_id = "natural"
        self.countdown = config.DEFAULT_COUNTDOWN
        self.mirrored = True
        self.captured = [None] * 4
        self.current_page = None
        self._fullscreen = False

        self.navbar = Navbar(self, on_home=lambda: self.show("welcome"),
                             on_gallery=lambda: self.show("gallery"), on_start=self.start_booth)
        self.container = ctk.CTkFrame(self, fg_color=config.COLORS["bg"], corner_radius=0)
        self.container.pack(fill="both", expand=True)

        self.pages = {
            "welcome": WelcomePage(self.container, self),
            "frame_selection": FrameSelectionPage(self.container, self),
            "camera_studio": CameraStudioPage(self.container, self),
            "retake": pages.retake.RetakePage(self.container, self),
            "edit_download": EditDownloadPage(self.container, self),
            "gallery": GalleryPage(self.container, self),
        }
        for page in self.pages.values():
            page.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.bind("<F11>", self._toggle_fullscreen)
        self.bind("<Escape>", lambda _e: self._set_fullscreen(False))
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.show("welcome")

    # ---------- navigasi ----------
    def show(self, name, **kwargs):
        if self.current_page:
            self.pages[self.current_page].on_hide()
        if name not in CAMERA_PAGES:
            self.camera.release()       # matikan webcam kalau keluar dari alur kamera
        self.current_page = name
        if name == "welcome":
            self.navbar.pack_forget()
        else:
            self.navbar.pack(side="top", fill="x", before=self.container)
        self.pages[name].tkraise()
        self.pages[name].on_show(**kwargs)

    def start_booth(self):
        self.classic_color = "white"
        self.filter_id = "natural"
        self.captured = [None] * 4
        self.show("frame_selection")

    def go_to_camera(self):
        self.show("camera_studio")

    def finish_session(self, photos):
        self.captured = photos
        self.show("retake")

    def retake(self, slot):
        self.show("camera_studio", retake_slot=slot)

    def finish_retake(self, slot, photo):
        self.captured[slot] = photo
        self.show("retake")

    # ---------- window ----------
    def _set_fullscreen(self, value):
        self._fullscreen = value
        self.attributes("-fullscreen", value)

    def _toggle_fullscreen(self, _e=None):
        self._set_fullscreen(not self._fullscreen)

    def _on_close(self):
        self.camera.release()
        self.destroy()


if __name__ == "__main__":
    BoothApp().mainloop()
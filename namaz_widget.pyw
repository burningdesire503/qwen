#!/usr/bin/env python3
"""
Namaz Widget — A sleek, frameless, resizable desktop widget for Islamic
prayer times & local weather.  Serene Islamic Aesthetic: warm parchment,
deep jade, antique gold accents.
Supports Normal mode, Minimal mode, per-type font customisation,
window controls, and free resizing from all edges / corners.

Dependencies: customtkinter, requests
Run:  python namaz_widget.py
"""

import customtkinter as ctk
import requests
import json
import os
import threading
from datetime import datetime
from zoneinfo import ZoneInfo


# ──────────────────────────────────────────────────────────────────────────────
# 1. CONFIG
# ──────────────────────────────────────────────────────────────────────────────
class Config:
    """Single source of truth for colours, icons, cities, fonts, and paths."""

    # ── Colour palette  (light, dark) ──────────────────────────────────────
    BG            = ("#F7F5F0", "#141A15")
    CARD          = ("#FFFFFF", "#1C241E")
    TEXT          = ("#2C3E2D", "#E8E4D8")
    SUBTEXT       = ("#829383", "#8A968C")
    ACCENT        = ("#B89968", "#D4AF37")
    BORDER        = ("#E6E0D4", "#2A362D")
    ACTIVE_ROW    = ("#EBE6DA", "#242E26")

    # ── Prayer definitions (key, display name, emoji, icon colour) ──
    PRAYERS = [
        ("Tahajjud",  "Tahajjud",  "🕋", "#9B59B6"),
        ("Fajr",      "Fajr",      "🌅", "#3498DB"),
        ("Sunrise",   "Sunrise",   "🌄", "#E67E22"),
        ("Dhuhr",     "Dhuhr",     "☀️", "#F1C40F"),
        ("Asr",       "Asr",       "🌤️", "#D4AC0D"),
        ("Maghrib",   "Maghrib",   "🌇", "#E74C3C"),
        ("Isha",      "Isha",      "🌙", "#27AE60"),
    ]

    WEATHER_ICONS = {
        0: "☀",  1: "🌤", 2: "⛅",  3: "☁",
        45: "🌫", 48: "🌫", 51: "🌦", 53: "🌦", 55: "🌧",
        61: "🌧", 63: "🌧", 65: "🌧", 66: "🌧", 67: "🌧",
        71: "🌨", 73: "🌨", 75: "❄",  77: "❄",
        80: "🌦", 81: "🌧", 82: "⛈", 85: "🌨", 86: "❄",
        95: "⛈", 96: "⛈", 99: "⛈",
    }

    CITIES = [
        ("Bagerhat",       "Bangladesh", 22.49, 89.79,  "Asia/Dhaka"),
        ("Bandarban",      "Bangladesh", 22.19, 92.22,  "Asia/Dhaka"),
        ("Barguna",        "Bangladesh", 22.00, 90.13,  "Asia/Dhaka"),
        ("Barishal",       "Bangladesh", 22.70, 90.37,  "Asia/Dhaka"),
        ("Bhola",          "Bangladesh", 22.69, 90.64,  "Asia/Dhaka"),
        ("Bogura",         "Bangladesh", 24.85, 89.37,  "Asia/Dhaka"),
        ("Brahmanbaria",   "Bangladesh", 23.96, 91.11,  "Asia/Dhaka"),
        ("Chandpur",       "Bangladesh", 23.23, 90.65,  "Asia/Dhaka"),
        ("Chapainawabganj","Bangladesh", 24.60, 88.27,  "Asia/Dhaka"),
        ("Chattogram",     "Bangladesh", 22.36, 91.80,  "Asia/Dhaka"),
        ("Chuadanga",      "Bangladesh", 23.64, 88.84,  "Asia/Dhaka"),
        ("Cumilla",        "Bangladesh", 23.46, 91.18,  "Asia/Dhaka"),
        ("Cox's Bazar",   "Bangladesh", 21.44, 91.97,  "Asia/Dhaka"),
        ("Dhaka",          "Bangladesh", 23.81, 90.41,  "Asia/Dhaka"),
        ("Dinajpur",       "Bangladesh", 25.63, 88.64,  "Asia/Dhaka"),
        ("Faridpur",       "Bangladesh", 23.61, 89.84,  "Asia/Dhaka"),
        ("Feni",           "Bangladesh", 23.02, 91.42,  "Asia/Dhaka"),
        ("Gaibandha",      "Bangladesh", 25.33, 89.55,  "Asia/Dhaka"),
        ("Gazipur",        "Bangladesh", 23.96, 90.43,  "Asia/Dhaka"),
        ("Gopalganj",      "Bangladesh", 23.00, 89.82,  "Asia/Dhaka"),
        ("Habiganj",       "Bangladesh", 24.38, 91.41,  "Asia/Dhaka"),
        ("Jamalpur",       "Bangladesh", 24.94, 89.95,  "Asia/Dhaka"),
        ("Jashore",        "Bangladesh", 23.17, 89.20,  "Asia/Dhaka"),
        ("Jhalokati",      "Bangladesh", 22.64, 90.27,  "Asia/Dhaka"),
        ("Jhenaidah",      "Bangladesh", 23.54, 89.16,  "Asia/Dhaka"),
        ("Joypurhat",      "Bangladesh", 25.10, 89.03,  "Asia/Dhaka"),
        ("Khagrachhari",   "Bangladesh", 23.12, 91.97,  "Asia/Dhaka"),
        ("Khulna",         "Bangladesh", 22.82, 89.56,  "Asia/Dhaka"),
        ("Kishoreganj",    "Bangladesh", 24.43, 90.78,  "Asia/Dhaka"),
        ("Kurigram",       "Bangladesh", 25.81, 89.64,  "Asia/Dhaka"),
        ("Kushtia",        "Bangladesh", 23.90, 89.12,  "Asia/Dhaka"),
        ("Lakshmipur",     "Bangladesh", 22.94, 90.84,  "Asia/Dhaka"),
        ("Lalmonirhat",    "Bangladesh", 25.91, 89.45,  "Asia/Dhaka"),
        ("Madaripur",      "Bangladesh", 23.18, 90.19,  "Asia/Dhaka"),
        ("Magura",         "Bangladesh", 23.50, 89.42,  "Asia/Dhaka"),
        ("Manikganj",      "Bangladesh", 23.86, 89.97,  "Asia/Dhaka"),
        ("Meherpur",       "Bangladesh", 23.76, 88.63,  "Asia/Dhaka"),
        ("Moulvibazar",    "Bangladesh", 24.49, 91.77,  "Asia/Dhaka"),
        ("Munshiganj",     "Bangladesh", 23.54, 90.53,  "Asia/Dhaka"),
        ("Mymensingh",     "Bangladesh", 24.75, 90.41,  "Asia/Dhaka"),
        ("Naogaon",        "Bangladesh", 24.79, 88.95,  "Asia/Dhaka"),
        ("Narail",         "Bangladesh", 23.17, 89.51,  "Asia/Dhaka"),
        ("Narayanganj",    "Bangladesh", 23.62, 90.50,  "Asia/Dhaka"),
        ("Narsingdi",      "Bangladesh", 23.93, 90.72,  "Asia/Dhaka"),
        ("Natore",         "Bangladesh", 24.42, 88.95,  "Asia/Dhaka"),
        ("Netrokona",      "Bangladesh", 24.88, 90.73,  "Asia/Dhaka"),
        ("Nilphamari",     "Bangladesh", 25.93, 88.83,  "Asia/Dhaka"),
        ("Noakhali",       "Bangladesh", 22.83, 91.09,  "Asia/Dhaka"),
        ("Pabna",          "Bangladesh", 24.01, 89.24,  "Asia/Dhaka"),
        ("Panchagarh",     "Bangladesh", 26.34, 88.56,  "Asia/Dhaka"),
        ("Patuakhali",     "Bangladesh", 22.36, 90.37,  "Asia/Dhaka"),
        ("Pirojpur",       "Bangladesh", 22.58, 89.98,  "Asia/Dhaka"),
        ("Rajbari",        "Bangladesh", 23.76, 89.65,  "Asia/Dhaka"),
        ("Rajshahi",       "Bangladesh", 24.37, 88.60,  "Asia/Dhaka"),
        ("Rangamati",      "Bangladesh", 22.66, 92.20,  "Asia/Dhaka"),
        ("Rangpur",        "Bangladesh", 25.75, 89.25,  "Asia/Dhaka"),
        ("Satkhira",       "Bangladesh", 22.72, 89.08,  "Asia/Dhaka"),
        ("Shariatpur",     "Bangladesh", 23.22, 90.34,  "Asia/Dhaka"),
        ("Sherpur",        "Bangladesh", 25.02, 90.06,  "Asia/Dhaka"),
        ("Sirajganj",      "Bangladesh", 24.45, 89.72,  "Asia/Dhaka"),
        ("Sunamganj",      "Bangladesh", 25.07, 91.40,  "Asia/Dhaka"),
        ("Sylhet",         "Bangladesh", 24.89, 91.87,  "Asia/Dhaka"),
        ("Tangail",        "Bangladesh", 24.25, 89.92,  "Asia/Dhaka"),
        ("Thakurgaon",     "Bangladesh", 26.03, 88.47,  "Asia/Dhaka"),
        ("Dubai",    "UAE",       25.20, 55.27,  "Asia/Dubai"),
        ("London",   "UK",        51.51, -0.13,  "Europe/London"),
        ("Mecca",    "Saudi Arabia", 21.43, 39.83, "Asia/Riyadh"),
        ("Medina",   "Saudi Arabia", 24.47, 39.61, "Asia/Riyadh"),
        ("New York", "USA",       40.71, -74.01, "America/New_York"),
    ]
    CITIES.sort(key=lambda c: c[0])

    DEFAULT_CITY = "Chattogram"
    SETTINGS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "namaz_settings.json")

    FONT_CATEGORIES = [
        ("date",      "Date",        ("Georgia",    16, "bold")),
        ("hijri",     "Hijri Date",  ("Georgia",    13, "bold")),
        ("clock",     "Clock",       ("Georgia",    28, "bold")),
        ("city",      "City Name",   ("Segoe UI",   11)),
        ("prayer",    "Prayer Name", ("Segoe UI",   13)),
        ("time",      "Prayer Time", ("Segoe UI",   13)),
        ("weather",   "Weather",     ("Georgia",    13, "bold")),
    ]

    FONT_FAMILIES = [
        "Georgia", "Segoe UI", "Calibri", "Cambria", "Consolas",
        "Courier New", "Times New Roman", "Trebuchet MS", "Verdana",
        "Arial", "Palatino", "Garamond", "Book Antiqua",
    ]

    FONT_SERIF_BOLD = ("Georgia", 16, "bold")
    FONT_SERIF_MED  = ("Georgia", 13, "bold")
    FONT_SANS       = ("Segoe UI", 13)
    FONT_SANS_BOLD  = ("Segoe UI", 13, "bold")
    FONT_SANS_SM    = ("Segoe UI", 11)
    FONT_SANS_XS    = ("Segoe UI", 10)

    WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
    PRAYER_URL  = "https://api.aladhan.com/v1/timings"

    # Default geometry — wider rectangular shape
    WIDGET_W_DEFAULT = 420
    WIDGET_H_DEFAULT = 460
    WIDGET_W_MINI    = 220
    WIDGET_H_MINI    = 180
    MIN_W  = 300          # absolute minimum resize width
    MIN_H  = 350          # absolute minimum resize height
    RESIZE_BORDER = 5     # thickness of invisible resize grips

    @staticmethod
    def city_by_name(name: str):
        for c in Config.CITIES:
            if c[0] == name:
                return c
        for c in Config.CITIES:
            if c[0] == Config.DEFAULT_CITY:
                return c
        return Config.CITIES[0]

    @staticmethod
    def c(light_dark_tuple, mode_index: int) -> str:
        return light_dark_tuple[mode_index]

    @staticmethod
    def default_fonts() -> dict:
        return {key: tuple(default) for key, _label, default in Config.FONT_CATEGORIES}


# ──────────────────────────────────────────────────────────────────────────────
# 2. DATAAPI
# ──────────────────────────────────────────────────────────────────────────────
class DataAPI:
    @staticmethod
    def fetch_weather(lat: float, lon: float, tz: str) -> dict | None:
        try:
            params = {
                "latitude": lat, "longitude": lon, "timezone": tz,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code",
            }
            r = requests.get(Config.WEATHER_URL, params=params, timeout=8)
            r.raise_for_status()
            cur = r.json().get("current", {})
            return {
                "temp":       round(cur.get("temperature_2m", 0)),
                "feels_like": round(cur.get("apparent_temperature", 0)),
                "humidity":   cur.get("relative_humidity_2m", 0),
                "code":       cur.get("weather_code", 0),
            }
        except Exception as exc:
            print(f"[DataAPI] Weather error: {exc}")
            return None

    @staticmethod
    def fetch_prayer_times(lat: float, lon: float, method: int = 1) -> dict | None:
        try:
            today = datetime.now().strftime("%d-%m-%Y")
            params = {"latitude": lat, "longitude": lon, "method": method, "date": today}
            r = requests.get(Config.PRAYER_URL, params=params, timeout=8)
            r.raise_for_status()
            data = r.json().get("data", {})
            timings = data.get("timings", {})
            hijri   = data.get("date", {}).get("hijri", {})
            return {
                "timings": timings,
                "hijri": {
                    "day":   hijri.get("day", ""),
                    "month": hijri.get("month", {}).get("en", ""),
                    "year":  hijri.get("year", ""),
                },
            }
        except Exception as exc:
            print(f"[DataAPI] Prayer error: {exc}")
            return None

    @staticmethod
    def weather_icon(code: int) -> str:
        return Config.WEATHER_ICONS.get(code, "🌡️")

    @staticmethod
    def to_12h(time_24h: str) -> str:
        try:
            h, m = map(int, time_24h.split(":"))
            period = "AM" if h < 12 else "PM"
            h12 = h % 12 or 12
            return f"{h12}:{m:02d} {period}"
        except (ValueError, AttributeError):
            return time_24h

    @staticmethod
    def compute_tahajjud(fajr_time: str, isha_time: str) -> str | None:
        try:
            ih, im = map(int, isha_time.split(":"))
            fh, fm = map(int, fajr_time.split(":"))
            isha_mins = ih * 60 + im
            fajr_mins = fh * 60 + fm
            if fajr_mins <= isha_mins:
                fajr_mins += 24 * 60
            night = fajr_mins - isha_mins
            tah = (isha_mins + (2 * night) // 3) % (24 * 60)
            return f"{tah // 60}:{tah % 60:02d}"
        except (ValueError, AttributeError):
            return None


# ──────────────────────────────────────────────────────────────────────────────
# 3. THEMECONTROLLER
# ──────────────────────────────────────────────────────────────────────────────
class ThemeController:
    def __init__(self, widget_ref):
        self.widget = widget_ref
        self._mode = "auto"
        self._last_check: datetime | None = None
        self._last_applied: str | None = None

    @property
    def mode(self):
        return self._mode

    @mode.setter
    def mode(self, value: str):
        self._mode = value
        self._force_apply()

    def _resolved_mode(self) -> str:
        if self._mode == "auto":
            return ctk.get_appearance_mode().lower()
        return self._mode

    def _force_apply(self):
        target = self._resolved_mode()
        if target != self._last_applied:
            ctk.set_appearance_mode(target)
            self._last_applied = target
        self._last_check = datetime.now()

    def tick(self) -> bool:
        """Check if appearance mode needs updating (rate-limited to once/min).
        Returns True if the resolved mode actually changed, False otherwise."""
        now = datetime.now()
        if self._last_check and (now - self._last_check).total_seconds() < 60:
            return False
        target = self._resolved_mode()
        changed = False
        if target != self._last_applied:
            ctk.set_appearance_mode(target)
            self._last_applied = target
            changed = True
        self._last_check = now
        return changed

    def colour_index(self) -> int:
        return 0 if self._resolved_mode() == "light" else 1


# ──────────────────────────────────────────────────────────────────────────────
# 4. SETTINGSDIALOG
# ──────────────────────────────────────────────────────────────────────────────
class SettingsDialog(ctk.CTkToplevel):
    def __init__(self, master, current_city: str, current_theme: str,
                 current_fonts: dict, on_save):
        super().__init__(master)
        self.title("Settings")
        self.geometry("400x620")
        self.resizable(False, False)
        self.transient(master)
        self.grab_set()

        self._original_city  = current_city
        self._original_theme = current_theme
        self._original_fonts = dict(current_fonts)
        self._selected_city  = current_city
        self._selected_theme = current_theme
        self._selected_fonts = dict(current_fonts)
        self._city_buttons: dict[str, ctk.CTkButton] = {}
        self._font_widgets: dict[str, dict] = {}
        self._save_callback  = on_save
        self._already_saved  = False

        self._build_ui(current_theme)
        self.after(50, self._highlight_city, current_city)
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self, current_theme: str):
        ci = self._ci
        hdr = ctk.CTkFrame(self, fg_color="transparent")
        hdr.pack(fill="x", padx=20, pady=(18, 4))
        ctk.CTkLabel(hdr, text="⚙  Settings", font=Config.FONT_SERIF_MED,
                     text_color=Config.c(Config.ACCENT, ci)).pack(side="left")
        ctk.CTkButton(hdr, text="Done", width=60, font=Config.FONT_SANS_SM,
                      fg_color=Config.c(Config.ACCENT, ci),
                      hover_color=Config.c(Config.ACTIVE_ROW, ci),
                      text_color=Config.c(Config.BG, ci), corner_radius=8,
                      command=self._on_close).pack(side="right")

        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=12, pady=(4, 8))

        # Theme
        t_frame = ctk.CTkFrame(scroll, fg_color=Config.c(Config.CARD, ci),
                               corner_radius=10, border_width=1,
                               border_color=Config.c(Config.BORDER, ci))
        t_frame.pack(fill="x", pady=(4, 6))
        ctk.CTkLabel(t_frame, text="Theme", font=Config.FONT_SANS_BOLD,
                     text_color=Config.c(Config.TEXT, ci)).pack(anchor="w", padx=14, pady=(10, 2))
        self._theme_seg = ctk.CTkSegmentedButton(
            t_frame, values=["Light", "Auto", "Dark"],
            command=lambda v: setattr(self, "_selected_theme", v.lower()),
            font=Config.FONT_SANS_SM,
            selected_color=Config.c(Config.ACCENT, ci),
            selected_hover_color=Config.c(Config.ACCENT, ci),
            unselected_color=Config.c(Config.BG, ci),
            unselected_hover_color=Config.c(Config.ACTIVE_ROW, ci),
            text_color=Config.c(Config.TEXT, ci))
        self._theme_seg.set(current_theme.capitalize())
        self._theme_seg.pack(padx=14, pady=(0, 12), fill="x")

        # City
        c_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        c_frame.pack(fill="x", pady=(0, 4))
        ctk.CTkLabel(c_frame, text="City", font=Config.FONT_SANS_BOLD,
                     text_color=Config.c(Config.TEXT, ci)).pack(anchor="w", pady=(4, 4))
        self._search_var = ctk.StringVar()
        self._search_var.trace_add("write", self._filter_cities)
        ctk.CTkEntry(c_frame, placeholder_text="Search city…",
                     textvariable=self._search_var, font=Config.FONT_SANS_SM,
                     fg_color=Config.c(Config.CARD, ci),
                     border_color=Config.c(Config.BORDER, ci),
                     text_color=Config.c(Config.TEXT, ci)).pack(fill="x", pady=(0, 4))
        self._scroll = ctk.CTkScrollableFrame(
            c_frame, fg_color=Config.c(Config.CARD, ci), height=130,
            corner_radius=10, border_width=1,
            border_color=Config.c(Config.BORDER, ci))
        self._scroll.pack(fill="x", pady=(0, 4))
        self._populate_cities("")

        # Fonts
        f_frame = ctk.CTkFrame(scroll, fg_color=Config.c(Config.CARD, ci),
                               corner_radius=10, border_width=1,
                               border_color=Config.c(Config.BORDER, ci))
        f_frame.pack(fill="x", pady=(4, 4))
        ctk.CTkLabel(f_frame, text="Fonts", font=Config.FONT_SANS_BOLD,
                     text_color=Config.c(Config.TEXT, ci)).pack(anchor="w", padx=14, pady=(10, 2))
        for fkey, flabel, fdefault in Config.FONT_CATEGORIES:
            row = ctk.CTkFrame(f_frame, fg_color="transparent")
            row.pack(fill="x", padx=14, pady=2)
            ctk.CTkLabel(row, text=flabel, font=Config.FONT_SANS_SM, width=90,
                         text_color=Config.c(Config.TEXT, ci)).pack(side="left")
            current = self._selected_fonts.get(fkey, tuple(fdefault))
            fam_var = ctk.StringVar(value=current[0])
            ctk.CTkOptionMenu(row, variable=fam_var, values=Config.FONT_FAMILIES,
                              width=120, font=Config.FONT_SANS_XS,
                              fg_color=Config.c(Config.BG, ci),
                              button_color=Config.c(Config.ACCENT, ci),
                              text_color=Config.c(Config.TEXT, ci)).pack(side="left", padx=(4, 4))
            size_var = ctk.StringVar(value=str(current[1]))
            sizes = [str(s) for s in range(8, 37)]
            ctk.CTkOptionMenu(row, variable=size_var, values=sizes, width=52,
                              font=Config.FONT_SANS_XS,
                              fg_color=Config.c(Config.BG, ci),
                              button_color=Config.c(Config.ACCENT, ci),
                              text_color=Config.c(Config.TEXT, ci)).pack(side="left", padx=(0, 4))
            bold_var = ctk.BooleanVar(value="bold" in str(current[2:]) if len(current) > 2 else False)
            ctk.CTkCheckBox(row, text="B", width=36, font=Config.FONT_SANS_SM,
                            variable=bold_var,
                            fg_color=Config.c(Config.ACCENT, ci),
                            hover_color=Config.c(Config.ACTIVE_ROW, ci),
                            text_color=Config.c(Config.TEXT, ci),
                            border_color=Config.c(Config.BORDER, ci),
                            checkbox_width=18, checkbox_height=18).pack(side="left")
            self._font_widgets[fkey] = {"family": fam_var, "size": size_var, "bold": bold_var}
        ctk.CTkLabel(f_frame, text="", height=8).pack()

    @property
    def _ci(self):
        return 0 if ctk.get_appearance_mode().lower() == "light" else 1

    def _populate_cities(self, filter_text: str):
        for w in self._scroll.winfo_children():
            w.destroy()
        self._city_buttons.clear()
        ci = self._ci
        fl = filter_text.lower()
        for city_tuple in Config.CITIES:
            name = city_tuple[0]
            if fl and fl not in name.lower():
                continue
            btn = ctk.CTkButton(self._scroll, text=name, anchor="w",
                                font=Config.FONT_SANS_SM, fg_color="transparent",
                                hover_color=Config.c(Config.ACTIVE_ROW, ci),
                                text_color=Config.c(Config.TEXT, ci),
                                corner_radius=6, height=28,
                                command=lambda n=name: self._on_city_select(n))
            btn.pack(fill="x", pady=1)
            self._city_buttons[name] = btn
        self.after(30, self._highlight_city, self._selected_city)

    def _filter_cities(self, *_):
        self._populate_cities(self._search_var.get())

    def _highlight_city(self, city_name: str):
        ci = self._ci
        for name, btn in self._city_buttons.items():
            if name == city_name:
                btn.configure(fg_color=Config.c(Config.ACTIVE_ROW, ci), font=Config.FONT_SANS_BOLD)
            else:
                btn.configure(fg_color="transparent", font=Config.FONT_SANS_SM)

    def _on_city_select(self, name: str):
        self._selected_city = name
        self._highlight_city(name)

    def _collect_fonts(self) -> dict:
        fonts = {}
        for fkey, wdg in self._font_widgets.items():
            fam = wdg["family"].get()
            try:
                sz = int(wdg["size"].get())
            except ValueError:
                sz = 13
            bold = wdg["bold"].get()
            fonts[fkey] = (fam, sz, "bold") if bold else (fam, sz)
        return fonts

    def _on_close(self):
        if self._already_saved:
            super().destroy()
            return
        self._already_saved = True
        self._selected_fonts = self._collect_fonts()
        city_changed  = self._selected_city  != self._original_city
        theme_changed = self._selected_theme != self._original_theme
        fonts_changed = self._selected_fonts != self._original_fonts
        self._save_callback(
            self._selected_city, self._selected_theme, self._selected_fonts,
            city_changed=city_changed, theme_changed=theme_changed,
            fonts_changed=fonts_changed)
        super().destroy()


# ──────────────────────────────────────────────────────────────────────────────
# 5. NAMAZWIDGET
# ──────────────────────────────────────────────────────────────────────────────
class NamazWidget(ctk.CTk):
    """Frameless, always-on-top, resizable widget for Namaz times & weather.
    Supports Normal and Minimal display modes with free edge/corner resizing."""

    def __init__(self):
        super().__init__()
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        self.attributes("-alpha", 0.96)

        # ── State ───────────────────────────────────────────────────────
        self._update_scheduled = False
        self._drag_x = 0
        self._drag_y = 0
        self._prayer_times: dict = {}
        self._hijri_info: dict  = {}
        self._weather_info: dict = {}
        self._active_prayer: str = ""
        self._fetch_counter: int = 0
        self._is_minimal: bool = False
        self._resize_data: dict | None = None   # for resize drag

        # ── Theme ───────────────────────────────────────────────────────
        self._theme = ThemeController(self)

        # ── Load settings ───────────────────────────────────────────────
        settings = self._load_settings()
        self._current_city_name = settings.get("city", Config.DEFAULT_CITY)
        self._theme.mode = settings.get("theme", "auto")
        self._fonts = settings.get("fonts", Config.default_fonts())
        self._is_minimal = settings.get("minimal", False)
        saved_w = settings.get("width", Config.WIDGET_W_DEFAULT)
        saved_h = settings.get("height", Config.WIDGET_H_DEFAULT)

        # ── Geometry ────────────────────────────────────────────────────
        if self._is_minimal:
            w, h = Config.WIDGET_W_MINI, Config.WIDGET_H_MINI
        else:
            w, h = saved_w, saved_h
        sw = self.winfo_screenwidth()
        self.geometry(f"{w}x{h}+{sw - w - 20}+20")
        self.minsize(Config.MIN_W, Config.MIN_H)

        # ── Build ───────────────────────────────────────────────────────
        self._build_ui()
        self._create_resize_handles()

        # ── Bind drag on main content ───────────────────────────────────
        self._bind_drag(self._main_frame)

        # ── Data & loop ─────────────────────────────────────────────────
        self._fetch_data()
        self._schedule_update()

    # ════════════════════════════════════════════════════════════════════
    #  HELPERS
    # ════════════════════════════════════════════════════════════════════
    def _ci(self) -> int:
        return self._theme.colour_index()

    def _font(self, key: str):
        f = self._fonts.get(key)
        if f:
            return tuple(f) if isinstance(f, (list, tuple)) else f
        for fk, _, fdef in Config.FONT_CATEGORIES:
            if fk == key:
                return tuple(fdef)
        return ("Segoe UI", 13)

    def _make_bold(self, key: str):
        f = list(self._font(key))
        if len(f) == 2:
            f.append("bold")
        else:
            f[2] = "bold"
        return tuple(f)

    def _bind_drag(self, widget):
        """Bind move-drag to a widget (for repositioning the window)."""
        widget.bind("<ButtonPress-1>",   self._start_drag, add="+")
        widget.bind("<B1-Motion>",       self._do_drag, add="+")

    # ════════════════════════════════════════════════════════════════════
    #  RESIZE HANDLES  (all 8 directions on a frameless window)
    # ════════════════════════════════════════════════════════════════════
    def _create_resize_handles(self):
        """Place invisible resize grips around the window perimeter.
        NOTE: customtkinter requires width/height in the CTkFrame constructor,
        not in the place() call.  We use a large fixed size for edge grips so
        they stretch across the window; corner grips are B×B squares."""
        B  = Config.RESIZE_BORDER
        LH = 4000   # large height for horizontal edge grips
        LW = 4000   # large width for vertical edge grips

        # (name, cursor, constructor_width, constructor_height, place_kwargs)
        specs = [
            ("top",          "top_side",           LW, B,  dict(relx=0, rely=0, x=0, y=0)),
            ("bottom",       "bottom_side",        LW, B,  dict(relx=0, rely=1, x=0, y=-B)),
            ("left",         "left_side",          B,  LH, dict(relx=0, rely=0, x=0, y=0)),
            ("right",        "right_side",         B,  LH, dict(relx=1, rely=0, x=-B, y=0)),
            ("top_left",     "top_left_corner",    B,  B,  dict(relx=0, rely=0, x=0, y=0)),
            ("top_right",    "top_right_corner",   B,  B,  dict(relx=1, rely=0, x=-B, y=0)),
            ("bottom_left",  "bottom_left_corner", B,  B,  dict(relx=0, rely=1, x=0, y=-B)),
            ("bottom_right", "bottom_right_corner",B,  B,  dict(relx=1, rely=1, x=-B, y=-B)),
        ]
        for name, cursor, w, h, place_kw in specs:
            grip = ctk.CTkFrame(self, fg_color="transparent",
                                cursor=cursor, width=w, height=h)
            grip.place(**place_kw)
            grip.bind("<ButtonPress-1>",   lambda e, n=name: self._resize_start(e, n))
            grip.bind("<B1-Motion>",       self._resize_move)
            grip.bind("<ButtonRelease-1>", self._resize_end)

    def _resize_start(self, event, handle: str):
        self._resize_data = {
            "handle": handle,
            "start_x": event.x_root,
            "start_y": event.y_root,
            "start_w": self.winfo_width(),
            "start_h": self.winfo_height(),
            "start_win_x": self.winfo_x(),
            "start_win_y": self.winfo_y(),
        }

    def _resize_move(self, event):
        if not self._resize_data:
            return
        d = self._resize_data
        dx = event.x_root - d["start_x"]
        dy = event.y_root - d["start_y"]
        handle = d["handle"]

        new_w = d["start_w"]
        new_h = d["start_h"]
        new_x = d["start_win_x"]
        new_y = d["start_win_y"]

        # Horizontal
        if "right" in handle:
            new_w = max(Config.MIN_W, d["start_w"] + dx)
        if "left" in handle:
            proposed_w = d["start_w"] - dx
            if proposed_w >= Config.MIN_W:
                new_w = proposed_w
                new_x = d["start_win_x"] + dx
            else:
                new_w = Config.MIN_W
                new_x = d["start_win_x"] + (d["start_w"] - Config.MIN_W)

        # Vertical
        if "bottom" in handle:
            new_h = max(Config.MIN_H, d["start_h"] + dy)
        if "top" in handle:
            proposed_h = d["start_h"] - dy
            if proposed_h >= Config.MIN_H:
                new_h = proposed_h
                new_y = d["start_win_y"] + dy
            else:
                new_h = Config.MIN_H
                new_y = d["start_win_y"] + (d["start_h"] - Config.MIN_H)

        self.geometry(f"{new_w}x{new_h}+{new_x}+{new_y}")

    def _resize_end(self, _event):
        if self._resize_data and not self._is_minimal:
            self._save_size()
        self._resize_data = None

    def _save_size(self):
        """Persist current window size so it's remembered next launch."""
        try:
            with open(Config.SETTINGS_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            data = {}
        data["width"]  = self.winfo_width()
        data["height"] = self.winfo_height()
        try:
            with open(Config.SETTINGS_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except Exception:
            pass

    # ════════════════════════════════════════════════════════════════════
    #  UI CONSTRUCTION
    # ════════════════════════════════════════════════════════════════════
    def _build_ui(self):
        for w in self.winfo_children():
            if not isinstance(w, ctk.CTkFrame) or w.cget("cursor") != "":
                # Keep resize grips (they have cursors set)
                try:
                    cur = w.cget("cursor")
                    if cur and cur != "arrow" and cur != "":
                        continue
                except Exception:
                    pass
            w.destroy()
        # Actually, it's safer to just destroy everything and recreate resize handles after
        for w in self.winfo_children():
            w.destroy()

        if self._is_minimal:
            self._build_minimal_ui()
        else:
            self._build_normal_ui()

        # Re-create resize handles after UI rebuild
        self._create_resize_handles()

    # ── NORMAL MODE (responsive layout) ─────────────────────────────────
    def _build_normal_ui(self):
        ci = self._ci()

        # Outer wrapper — holds everything
        self._main_frame = ctk.CTkFrame(
            self, fg_color=Config.c(Config.BG, ci),
            corner_radius=16, border_width=1,
            border_color=Config.c(Config.BORDER, ci))
        self._main_frame.pack(fill="both", expand=True, padx=4, pady=4)

        # ── Title bar ───────────────────────────────────────────────────
        self._title_bar = ctk.CTkFrame(self._main_frame, fg_color="transparent", height=26)
        self._title_bar.pack(fill="x", padx=10, pady=(6, 0))
        self._title_bar.pack_propagate(False)

        self._btn_minimal = ctk.CTkButton(
            self._title_bar, text="◾", width=22, height=22,
            font=("Segoe UI", 8), fg_color="transparent",
            hover_color=Config.c(Config.ACTIVE_ROW, ci),
            text_color=Config.c(Config.SUBTEXT, ci), corner_radius=5,
            command=self._toggle_minimal)
        self._btn_minimal.pack(side="left", padx=(2, 0))

        self._btn_close = ctk.CTkButton(
            self._title_bar, text="✕", width=22, height=22,
            font=("Segoe UI", 9), fg_color="transparent",
            hover_color="#C0392B",
            text_color=Config.c(Config.SUBTEXT, ci), corner_radius=5,
            command=self._close_window)
        self._btn_close.pack(side="right", padx=(0, 2))

        self._btn_minimize = ctk.CTkButton(
            self._title_bar, text="─", width=22, height=22,
            font=("Segoe UI", 9), fg_color="transparent",
            hover_color=Config.c(Config.ACTIVE_ROW, ci),
            text_color=Config.c(Config.SUBTEXT, ci), corner_radius=5,
            command=self._minimize_window)
        self._btn_minimize.pack(side="right", padx=(0, 2))

        # Bind drag on title bar for moving
        self._bind_drag(self._title_bar)

        # ── Bottom nav (pack FIRST with side="bottom" so it's always visible) ──
        self._bottom = ctk.CTkFrame(self._main_frame, fg_color="transparent")
        self._bottom.pack(fill="x", padx=16, pady=(4, 10), side="bottom")

        self._btn_settings = ctk.CTkButton(
            self._bottom, text="⚙ Settings", width=110, height=30,
            font=Config.FONT_SANS_SM,
            fg_color=Config.c(Config.ACCENT, ci),
            hover_color=Config.c(Config.ACTIVE_ROW, ci),
            text_color=Config.c(Config.BG, ci),
            border_width=1, border_color=Config.c(Config.ACCENT, ci),
            corner_radius=8, command=self._open_settings)
        self._btn_settings.pack(side="left")

        self._lbl_source = ctk.CTkLabel(
            self._bottom, text="Aladhan · Open-Meteo",
            font=Config.FONT_SANS_XS,
            text_color=Config.c(Config.SUBTEXT, ci))
        self._lbl_source.pack(side="right")

        # ── Scrollable content area (fills remaining space) ──────────────
        self._content = ctk.CTkScrollableFrame(
            self._main_frame, fg_color="transparent",
            corner_radius=0, scrollbar_button_color=Config.c(Config.ACCENT, ci),
            scrollbar_button_hover_color=Config.c(Config.ACTIVE_ROW, ci))
        self._content.pack(fill="both", expand=True, padx=2, pady=(0, 0))

        # ── Header: Date & Hijri ────────────────────────────────────────
        self._header = ctk.CTkFrame(self._content, fg_color="transparent")
        self._header.pack(fill="x", padx=12, pady=(6, 2))

        self._lbl_date = ctk.CTkLabel(
            self._header, text="", font=self._font("date"),
            text_color=Config.c(Config.TEXT, ci))
        self._lbl_date.pack(anchor="w")

        self._lbl_hijri = ctk.CTkLabel(
            self._header, text="", font=self._font("hijri"),
            text_color=Config.c(Config.ACCENT, ci))
        self._lbl_hijri.pack(anchor="w", pady=(0, 0))

        self._lbl_clock = ctk.CTkLabel(
            self._header, text="", font=self._font("clock"),
            text_color=Config.c(Config.TEXT, ci))
        self._lbl_clock.pack(anchor="w", pady=(0, 2))

        self._lbl_city = ctk.CTkLabel(
            self._header, text=self._current_city_name,
            font=self._font("city"),
            text_color=Config.c(Config.SUBTEXT, ci))
        self._lbl_city.pack(anchor="w")

        # ── Separator ───────────────────────────────────────────────────
        self._sep1 = ctk.CTkFrame(self._content, height=1,
                                  fg_color=Config.c(Config.BORDER, ci))
        self._sep1.pack(fill="x", padx=12, pady=(4, 4))

        # ── Weather card ────────────────────────────────────────────────
        self._weather_card = ctk.CTkFrame(
            self._content, fg_color=Config.c(Config.CARD, ci),
            corner_radius=10, border_width=1,
            border_color=Config.c(Config.BORDER, ci))
        self._weather_card.pack(fill="x", padx=12, pady=(0, 4))

        wf = ctk.CTkFrame(self._weather_card, fg_color="transparent")
        wf.pack(fill="x", padx=12, pady=8)

        self._lbl_weather_icon = ctk.CTkLabel(
            wf, text="🌤", font=("Segoe UI Emoji", 26),
            text_color=Config.c(Config.ACCENT, ci))
        self._lbl_weather_icon.pack(side="left", padx=(0, 8))

        left_col = ctk.CTkFrame(wf, fg_color="transparent")
        left_col.pack(side="left", fill="y")
        self._lbl_weather_temp = ctk.CTkLabel(
            left_col, text="--°C", font=self._font("weather"),
            text_color=Config.c(Config.TEXT, ci))
        self._lbl_weather_temp.pack(anchor="w")
        self._lbl_weather_feels = ctk.CTkLabel(
            left_col, text="Feels --°C", font=Config.FONT_SANS_XS,
            text_color=Config.c(Config.SUBTEXT, ci))
        self._lbl_weather_feels.pack(anchor="w")

        self._lbl_weather_detail = ctk.CTkLabel(
            wf, text="", font=Config.FONT_SANS_SM,
            text_color=Config.c(Config.SUBTEXT, ci))
        self._lbl_weather_detail.pack(side="right")

        # ── Separator ───────────────────────────────────────────────────
        self._sep2 = ctk.CTkFrame(self._content, height=1,
                                  fg_color=Config.c(Config.BORDER, ci))
        self._sep2.pack(fill="x", padx=12, pady=(2, 4))

        # ── Prayer times list ───────────────────────────────────────────
        self._prayer_frame = ctk.CTkFrame(self._content, fg_color="transparent")
        self._prayer_frame.pack(fill="x", padx=8, pady=(0, 4))

        self._prayer_rows: dict[str, dict] = {}
        for key, display, icon, icon_color in Config.PRAYERS:
            row = ctk.CTkFrame(self._prayer_frame, fg_color="transparent",
                               corner_radius=8)
            row.pack(fill="x", pady=1)

            left = ctk.CTkFrame(row, fg_color="transparent")
            left.pack(side="left", padx=(8, 0), pady=4)
            lbl_icon = ctk.CTkLabel(left, text=icon, font=("Segoe UI Emoji", 16),
                                    text_color=icon_color)
            lbl_icon.pack(side="left", padx=(0, 6))
            lbl_name = ctk.CTkLabel(left, text=display, font=self._font("prayer"),
                                    text_color=Config.c(Config.TEXT, ci))
            lbl_name.pack(side="left")

            lbl_time = ctk.CTkLabel(row, text="--:--", font=self._font("time"),
                                    text_color=Config.c(Config.TEXT, ci))
            lbl_time.pack(side="right", padx=(0, 10), pady=4)

            self._prayer_rows[key] = {"row": row, "icon": lbl_icon,
                                      "name": lbl_name, "time": lbl_time}

    # ── MINIMAL MODE ────────────────────────────────────────────────────
    def _build_minimal_ui(self):
        ci = self._ci()
        self._main_frame = ctk.CTkFrame(
            self, fg_color=Config.c(Config.BG, ci),
            corner_radius=14, border_width=1,
            border_color=Config.c(Config.BORDER, ci))
        self._main_frame.pack(fill="both", expand=True, padx=3, pady=3)

        self._btn_expand = ctk.CTkButton(
            self._main_frame, text="◇", width=20, height=20,
            font=("Segoe UI", 8), fg_color="transparent",
            hover_color=Config.c(Config.ACTIVE_ROW, ci),
            text_color=Config.c(Config.BORDER, ci), corner_radius=4,
            command=self._toggle_minimal)
        self._btn_expand.place(relx=1.0, rely=0.0, x=-6, y=4, anchor="ne")

        content = ctk.CTkFrame(self._main_frame, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=14, pady=(10, 10))

        top = ctk.CTkFrame(content, fg_color="transparent")
        top.pack(fill="x")
        self._lbl_mini_icon = ctk.CTkLabel(
            top, text="🌙", font=("Segoe UI Emoji", 20),
            text_color=Config.c(Config.ACCENT, ci))
        self._lbl_mini_icon.pack(side="left", padx=(0, 6))
        self._lbl_mini_waqt = ctk.CTkLabel(
            top, text="--", font=("Georgia", 16, "bold"),
            text_color=Config.c(Config.TEXT, ci))
        self._lbl_mini_waqt.pack(side="left")

        self._lbl_mini_countdown = ctk.CTkLabel(
            content, text="--:--:--", font=("Segoe UI", 14),
            text_color=Config.c(Config.SUBTEXT, ci))
        self._lbl_mini_countdown.pack(anchor="w", pady=(2, 6))

        wrow = ctk.CTkFrame(content, fg_color="transparent")
        wrow.pack(fill="x")
        self._lbl_mini_temp = ctk.CTkLabel(
            wrow, text="--°C", font=("Georgia", 13, "bold"),
            text_color=Config.c(Config.TEXT, ci))
        self._lbl_mini_temp.pack(side="left")
        self._lbl_mini_hum = ctk.CTkLabel(
            wrow, text="💧 --%", font=Config.FONT_SANS_SM,
            text_color=Config.c(Config.SUBTEXT, ci))
        self._lbl_mini_hum.pack(side="right")

    # ════════════════════════════════════════════════════════════════════
    #  WINDOW CONTROLS
    # ════════════════════════════════════════════════════════════════════
    def _close_window(self):
        if not self._is_minimal:
            self._save_size()
        self.destroy()

    def _minimize_window(self):
        self.iconify()

    def _toggle_minimal(self):
        self._is_minimal = not self._is_minimal
        settings = self._load_settings()
        settings["minimal"] = self._is_minimal
        self._save_settings_dict(settings)

        if self._is_minimal:
            self.geometry(f"{Config.WIDGET_W_MINI}x{Config.WIDGET_H_MINI}")
        else:
            w = settings.get("width", Config.WIDGET_W_DEFAULT)
            h = settings.get("height", Config.WIDGET_H_DEFAULT)
            self.geometry(f"{w}x{h}")

        self._build_ui()
        self._bind_drag(self._main_frame)

        self._refresh_clock()
        if self._prayer_times:
            self._refresh_prayer_ui()
        if self._weather_info:
            self._refresh_weather_ui()

    # ════════════════════════════════════════════════════════════════════
    #  DRAG (move window)
    # ════════════════════════════════════════════════════════════════════
    def _start_drag(self, event):
        self._drag_x = event.x
        self._drag_y = event.y

    def _do_drag(self, event):
        # Only move if not resizing
        if self._resize_data:
            return
        x = self.winfo_x() + event.x - self._drag_x
        y = self.winfo_y() + event.y - self._drag_y
        self.geometry(f"+{x}+{y}")

    # ════════════════════════════════════════════════════════════════════
    #  DATA FETCHING
    # ════════════════════════════════════════════════════════════════════
    def _fetch_data(self):
        city = Config.city_by_name(self._current_city_name)
        lat, lon, tz = city[2], city[3], city[4]
        threading.Thread(target=self._fetch_prayer, args=(lat, lon), daemon=True).start()
        threading.Thread(target=self._fetch_weather, args=(lat, lon, tz), daemon=True).start()

    def _fetch_prayer(self, lat, lon):
        result = DataAPI.fetch_prayer_times(lat, lon)
        if result:
            self._prayer_times = result["timings"]
            self._hijri_info   = result["hijri"]
            self.after(0, self._refresh_prayer_ui)

    def _fetch_weather(self, lat, lon, tz):
        result = DataAPI.fetch_weather(lat, lon, tz)
        if result:
            self._weather_info = result
            self.after(0, self._refresh_weather_ui)

    # ════════════════════════════════════════════════════════════════════
    #  UI REFRESH
    # ════════════════════════════════════════════════════════════════════
    def _refresh_prayer_ui(self):
        api_map = {"Tahajjud": None, "Fajr": "Fajr", "Sunrise": "Sunrise",
                   "Dhuhr": "Dhuhr", "Asr": "Asr", "Maghrib": "Maghrib", "Isha": "Isha"}
        fajr_raw = self._prayer_times.get("Fajr", "").split(" ")[0]
        isha_raw = self._prayer_times.get("Isha", "").split(" ")[0]
        if fajr_raw and isha_raw:
            tah = DataAPI.compute_tahajjud(fajr_raw, isha_raw)
            if tah:
                self._prayer_times["Tahajjud"] = tah

        if not self._is_minimal:
            for key, _, _, _ in Config.PRAYERS:
                api_key = api_map.get(key)
                lookup = api_key or key
                if lookup in self._prayer_times:
                    raw = self._prayer_times[lookup]
                    time_24h = raw.split(" ")[0] if " " in raw else raw
                    self._prayer_rows[key]["time"].configure(text=DataAPI.to_12h(time_24h))

        self._update_active_prayer()

    def _update_active_prayer(self):
        now = datetime.now()
        now_mins = now.hour * 60 + now.minute
        ordered_keys = ["Tahajjud", "Fajr", "Sunrise", "Dhuhr", "Asr", "Maghrib", "Isha"]
        prayer_mins: list[tuple[int, str]] = []
        for key in ordered_keys:
            if key in self._prayer_times:
                raw = self._prayer_times[key].split(" ")[0]
                try:
                    h, m = map(int, raw.split(":"))
                    prayer_mins.append((h * 60 + m, key))
                except ValueError:
                    pass
        prayer_mins.sort(key=lambda x: x[0])

        active = ""
        fajr_mins_val = None
        if prayer_mins:
            for mins, key in prayer_mins:
                if key == "Fajr":
                    fajr_mins_val = mins
            if fajr_mins_val is not None and now_mins < fajr_mins_val:
                active = "Tahajjud" if "Tahajjud" in self._prayer_times else "Isha"
            else:
                for mins, key in prayer_mins:
                    if now_mins >= mins:
                        active = key
                    else:
                        break
        self._active_prayer = active

        if not self._is_minimal:
            ci = self._ci()
            for key, widgets in self._prayer_rows.items():
                if key == active:
                    widgets["row"].configure(fg_color=Config.c(Config.ACTIVE_ROW, ci))
                    widgets["name"].configure(font=self._make_bold("prayer"))
                    widgets["time"].configure(font=self._make_bold("time"))
                else:
                    widgets["row"].configure(fg_color="transparent")
                    widgets["name"].configure(font=self._font("prayer"))
                    widgets["time"].configure(font=self._font("time"))

        if self._is_minimal:
            self._refresh_mini_waqt()

    def _refresh_mini_waqt(self):
        if not self._is_minimal:
            return
        for key, display, icon, _ in Config.PRAYERS:
            if key == self._active_prayer:
                self._lbl_mini_icon.configure(text=icon)
                self._lbl_mini_waqt.configure(text=display)
                break

        now = datetime.now()
        now_mins = now.hour * 60 + now.minute
        ordered_keys = ["Fajr", "Sunrise", "Dhuhr", "Asr", "Maghrib", "Isha"]
        prayer_mins: list[tuple[int, str]] = []
        for key in ordered_keys:
            if key in self._prayer_times:
                raw = self._prayer_times[key].split(" ")[0]
                try:
                    h, m = map(int, raw.split(":"))
                    prayer_mins.append((h * 60 + m, key))
                except ValueError:
                    pass
        prayer_mins.sort(key=lambda x: x[0])
        next_mins = None
        for mins, key in prayer_mins:
            if mins > now_mins:
                next_mins = mins
                break
        if next_mins is None and prayer_mins:
            next_mins = prayer_mins[0][0] + 24 * 60
        if next_mins is not None:
            diff = next_mins - now_mins
            if diff < 0:
                diff += 24 * 60
            hh = diff // 60
            mm = diff % 60
            self._lbl_mini_countdown.configure(text=f"Next in {hh}h {mm:02d}m")
        else:
            self._lbl_mini_countdown.configure(text="")

    def _refresh_weather_ui(self):
        w = self._weather_info
        if not w:
            return
        icon  = DataAPI.weather_icon(w.get("code", 0))
        temp  = w.get("temp", 0)
        feels = w.get("feels_like", 0)
        hum   = w.get("humidity", 0)

        if self._is_minimal:
            self._lbl_mini_temp.configure(text=f"{temp}°C")
            self._lbl_mini_hum.configure(text=f"💧 {hum}%")
        else:
            self._lbl_weather_icon.configure(text=icon)
            self._lbl_weather_temp.configure(text=f"{temp}°C")
            self._lbl_weather_feels.configure(text=f"Feels {feels}°C")
            self._lbl_weather_detail.configure(text=f"💧 {hum}%")

    def _refresh_clock(self):
        city = Config.city_by_name(self._current_city_name)
        tz = ZoneInfo(city[4])
        now = datetime.now(tz)

        if self._is_minimal:
            self._refresh_mini_waqt()
            return

        self._lbl_date.configure(text=now.strftime("%A, %B %d, %Y"))
        self._lbl_clock.configure(text=now.strftime("%I:%M %p"))
        h = self._hijri_info
        if h:
            self._lbl_hijri.configure(
                text=f"{h.get('day', '')} {h.get('month', '')} {h.get('year', '')} AH")

    # ════════════════════════════════════════════════════════════════════
    #  UPDATE LOOP
    # ════════════════════════════════════════════════════════════════════
    def _schedule_update(self):
        self.after(1000, self._update_loop)

    def _update_loop(self):
        if self._update_scheduled:
            return
        self._update_scheduled = True
        try:
            self._refresh_clock()
            if self._prayer_times:
                self._update_active_prayer()

            # Auto-theme tick — if system theme changed, rebuild entire UI
            if self._theme.tick():
                self._rebuild_ui()

            self._fetch_counter += 1
            if self._fetch_counter >= 600:
                self._fetch_counter = 0
                self._fetch_data()
        except Exception as exc:
            print(f"[NamazWidget] Update error: {exc}")
        finally:
            self._update_scheduled = False
            self.after(1000, self._update_loop)

    # ════════════════════════════════════════════════════════════════════
    #  SETTINGS
    # ════════════════════════════════════════════════════════════════════
    def _open_settings(self):
        SettingsDialog(
            self, current_city=self._current_city_name,
            current_theme=self._theme.mode,
            current_fonts=dict(self._fonts),
            on_save=self._apply_settings)

    def _apply_settings(self, city: str, theme: str, fonts: dict,
                        city_changed: bool = True,
                        theme_changed: bool = True,
                        fonts_changed: bool = True):
        self._current_city_name = city
        self._fonts = fonts

        # If theme or fonts changed, rebuild the entire UI from scratch.
        # This is the ONLY reliable way to guarantee every single widget
        # picks up the new colours — manual per-widget recolouring always
        # misses inner frames, scrollable containers, hover states, etc.
        if theme_changed or fonts_changed:
            if theme_changed:
                self._theme.mode = theme
            self._rebuild_ui()

        self._save_settings(city, theme)

        if city_changed:
            self._prayer_times = {}
            self._hijri_info   = {}
            self._weather_info = {}
            self._fetch_data()

    def _rebuild_ui(self):
        """Completely rebuild the UI from scratch.
        This is the ONLY reliable way to apply theme/font changes —
        manual per-widget recolouring always misses inner frames,
        scrollable containers, hover states, and nested widgets.
        After rebuild, all live data is re-populated."""
        # Remember current geometry
        cur_w = self.winfo_width()
        cur_h = self.winfo_height()
        cur_x = self.winfo_x()
        cur_y = self.winfo_y()

        # Destroy and rebuild
        self._build_ui()
        self._bind_drag(self._main_frame)

        # Restore geometry (build_ui might have changed it)
        if not self._is_minimal:
            self.geometry(f"{cur_w}x{cur_h}+{cur_x}+{cur_y}")

        # Re-populate all live data into the fresh widgets
        self._refresh_clock()
        if self._prayer_times:
            self._refresh_prayer_ui()
        if self._weather_info:
            self._refresh_weather_ui()

    # ════════════════════════════════════════════════════════════════════
    #  PERSISTENCE
    # ════════════════════════════════════════════════════════════════════
    def _load_settings(self) -> dict:
        try:
            if os.path.exists(Config.SETTINGS_PATH):
                with open(Config.SETTINGS_PATH, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if "fonts" not in data:
                    data["fonts"] = Config.default_fonts()
                else:
                    merged = Config.default_fonts()
                    merged.update(data["fonts"])
                    data["fonts"] = merged
                if "minimal" not in data:
                    data["minimal"] = False
                if "width" not in data:
                    data["width"] = Config.WIDGET_W_DEFAULT
                if "height" not in data:
                    data["height"] = Config.WIDGET_H_DEFAULT
                return data
        except Exception as exc:
            print(f"[NamazWidget] Load settings error: {exc}")
        return {"city": Config.DEFAULT_CITY, "theme": "auto",
                "fonts": Config.default_fonts(), "minimal": False,
                "width": Config.WIDGET_W_DEFAULT, "height": Config.WIDGET_H_DEFAULT}

    def _save_settings(self, city: str, theme: str):
        try:
            data = {
                "city": city, "theme": theme,
                "fonts": self._fonts, "minimal": self._is_minimal,
                "width": self.winfo_width(), "height": self.winfo_height(),
            }
            with open(Config.SETTINGS_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except Exception as exc:
            print(f"[NamazWidget] Save settings error: {exc}")

    def _save_settings_dict(self, data: dict):
        try:
            with open(Config.SETTINGS_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except Exception as exc:
            print(f"[NamazWidget] Save settings error: {exc}")


# ──────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")
    app = NamazWidget()
    app.mainloop()

import customtkinter as ctk
import tkinter as tk
import textwrap
import re
from datetime import datetime, timedelta
from PIL import Image
import os

# --- ЦВЕТА И СТИЛИ ---
PRIMARY_COLOR = "#409187"
SECONDARY_COLOR = "#f0f0f0"
TEXT_COLOR = "#333333"
HIGHLIGHT_COLOR = "#FFC07F"
ACTIVE_BUTTON_COLOR = "#2e7066"
DIVIDER_COLOR = "#d0d0d0"

# Новые цвета для статусов
ORANGE_STATUS = "#FFC07F"
EXAM_COLOR = "#7FC0FF"
ZOOM_COLOR = "#004D9A"

# Темные версии для кнопок
DARK_PRIMARY_COLOR = "#2e7066"
DARK_ORANGE_COLOR = "#d47500"
DARK_EXAM_COLOR = "#004d9a"
DARK_ZOOM_COLOR = "#003261"
DARK_HOVER_PRIMARY = "#255c52"
DARK_HOVER_ORANGE = "#ab5b00"
DARK_HOVER_EXAM = "#2C5D8B"
DARK_HOVER_ZOOM = "#002342"

# --- ШРИФТЫ ---
HEADER_FONT = ("Helvetica", 18, "bold")
LESSON_TITLE_FONT = ("Helvetica", 14, "bold")
LESSON_INFO_FONT = ("Helvetica", 12)
STATUS_FONT = ("Helvetica", 16, "bold")
TYPE_FONT = ("Helvetica", 14, "bold")

# --- ИКОНКИ И ФОН ---
bg_image = None
zoom_camera_icon = None

# Загружаем все 4 версии логотипа и их "прицельные" аналоги
powerapps_green_logo = None
powerapps_orange_logo = None
powerapps_blue_logo = None
powerapps_dark_blue_logo = None
powerapps_green_aiming_logo = None
powerapps_orange_aiming_logo = None
powerapps_blue_aiming_logo = None
powerapps_dark_blue_aiming_logo = None


try:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    bg_image_path = os.path.join(current_dir, "powerapps_green.png")
    if os.path.exists(bg_image_path):
        bg_image = ctk.CTkImage(light_image=Image.open(bg_image_path), size=(400, 600))
    
    camera_image_path = os.path.join(current_dir, "camera_icon.png")
    if os.path.exists(camera_image_path):
        zoom_camera_icon = ctk.CTkImage(light_image=Image.open(camera_image_path), size=(35, 35))

    # Загрузка обычных логотипов
    powerapps_green_logo_path = os.path.join(current_dir, "powerapps_green.png")
    if os.path.exists(powerapps_green_logo_path):
        powerapps_green_logo = ctk.CTkImage(light_image=Image.open(powerapps_green_logo_path), size=(35, 35))

    powerapps_orange_logo_path = os.path.join(current_dir, "powerapps_orange.png")
    if os.path.exists(powerapps_orange_logo_path):
        powerapps_orange_logo = ctk.CTkImage(light_image=Image.open(powerapps_orange_logo_path), size=(35, 35))

    powerapps_blue_logo_path = os.path.join(current_dir, "powerapps_blue.png")
    if os.path.exists(powerapps_blue_logo_path):
        powerapps_blue_logo = ctk.CTkImage(light_image=Image.open(powerapps_blue_logo_path), size=(35, 35))

    powerapps_dark_blue_logo_path = os.path.join(current_dir, "powerapps_dark_blue.png")
    if os.path.exists(powerapps_dark_blue_logo_path):
        powerapps_dark_blue_logo = ctk.CTkImage(light_image=Image.open(powerapps_dark_blue_logo_path), size=(35, 35))

    # Загрузка "прицельных" логотипов
    powerapps_green_aiming_logo_path = os.path.join(current_dir, "powerapps_green_aiming.png")
    if os.path.exists(powerapps_green_aiming_logo_path):
        powerapps_green_aiming_logo = ctk.CTkImage(light_image=Image.open(powerapps_green_aiming_logo_path), size=(35, 35))

    powerapps_orange_aiming_logo_path = os.path.join(current_dir, "powerapps_orange_aiming.png")
    if os.path.exists(powerapps_orange_aiming_logo_path):
        powerapps_orange_aiming_logo = ctk.CTkImage(light_image=Image.open(powerapps_orange_aiming_logo_path), size=(35, 35))

    powerapps_blue_aiming_logo_path = os.path.join(current_dir, "powerapps_blue_aiming.png")
    if os.path.exists(powerapps_blue_aiming_logo_path):
        powerapps_blue_aiming_logo = ctk.CTkImage(light_image=Image.open(powerapps_blue_aiming_logo_path), size=(35, 35))

    powerapps_dark_blue_aiming_logo_path = os.path.join(current_dir, "powerapps_dark_blue_aiming.png")
    if os.path.exists(powerapps_dark_blue_aiming_logo_path):
        powerapps_dark_blue_aiming_logo = ctk.CTkImage(light_image=Image.open(powerapps_dark_blue_aiming_logo_path), size=(35, 35))

except Exception as e:
    print(f"❌ Произошла ошибка при загрузке изображений: {e}")

# --- ПРИЛОЖЕНИЕ ---
current_daily_date = datetime.now()

def update_daily_view(date):
    global current_daily_date
    current_daily_date = date
    
    today_label.configure(text=date.strftime("%d %B, %A"))
    
    for widget in daily_schedule_frame.winfo_children():
        widget.destroy()

    is_today = (date.date() == datetime.now().date())
    lessons_for_day = [lesson for lesson in all_lessons if lesson['date'].date() == date.date()]
    
    if not lessons_for_day:
        no_lessons_label = ctk.CTkLabel(daily_schedule_frame, text="Сегодня нет занятий", font=LESSON_TITLE_FONT, fg_color="transparent", text_color="white")
        no_lessons_label.pack(pady=20)
    else:
        for lesson in lessons_for_day:
            create_lesson_block(daily_schedule_frame, lesson["time"], lesson["full_title"], lesson["teacher"], lesson["full_location"], is_today)


def update_weekly_view(date):
    global current_daily_date
    current_daily_date = date
    
    for widget in weekly_schedule_frame.winfo_children():
        widget.destroy()
    
    start_of_week = date - timedelta(days=date.weekday())
    
    for i in range(7):
        day_date = start_of_week + timedelta(days=i)
        day_name = day_date.strftime("%A, %d %B")
        
        lessons = [lesson for lesson in all_lessons if lesson['date'].date() == day_date.date()]
        
        create_collapsible_day(weekly_schedule_frame, day_name, lessons)


def next_day():
    update_daily_view(current_daily_date + timedelta(days=1))

def prev_day():
    update_daily_view(current_daily_date - timedelta(days=1))

def next_week():
    update_weekly_view(current_daily_date + timedelta(weeks=1))
    
def prev_week():
    update_weekly_view(current_daily_date - timedelta(weeks=1))

def update_view(view):
    global current_daily_date
    
    if view == "daily":
        current_daily_date = datetime.now()
    
    for f in [daily_frame, weekly_frame, monthly_frame]:
        f.pack_forget()
    
    if view == "daily":
        daily_frame.pack(fill="both", expand=True)
        update_daily_view(current_daily_date)
        set_active_button(day_btn)
    elif view == "weekly":
        weekly_frame.pack(fill="both", expand=True)
        update_weekly_view(current_daily_date)
        set_active_button(week_btn)
    elif view == "monthly":
        monthly_frame.pack(fill="both", expand=True)
        set_active_button(month_btn)

def set_active_button(button):
    for btn in [day_btn, week_btn, month_btn]:
        btn.configure(fg_color=PRIMARY_COLOR, hover_color=ACTIVE_BUTTON_COLOR)
    button.configure(fg_color=ACTIVE_BUTTON_COLOR)

def create_lesson_block(parent, time, full_title, teacher, full_location, show_check_in_button=False):
    block = ctk.CTkFrame(parent, fg_color="white", border_width=1, corner_radius=10) 
    block.pack(fill="x", padx=10, pady=5)
    
    is_remote = "Rem." in full_location or "Zoom" in full_location
    
    if 'Pr.' in full_title:
        lesson_type = "Prac."
        title = full_title.replace("Pr. ", "").strip()
        status_color = ORANGE_STATUS
    elif 'Lect.' in full_title:
        lesson_type = "Lect."
        title = full_title.replace("Lect. ", "").strip()
        status_color = PRIMARY_COLOR
    elif 'Lab.' in full_title:
        lesson_type = "Lab."
        title = full_title.replace("Lab. ", "").strip()
        status_color = EXAM_COLOR
    else:
        lesson_type = ""
        title = full_title
        status_color = PRIMARY_COLOR

    current_logo = None
    hover_logo = None
    
    # Изначальный цвет кнопки "e-learning", который может быть прозрачным
    e_learning_btn_color_initial = None 
    
    if is_remote:
        status_color = ZOOM_COLOR
        current_logo = powerapps_dark_blue_logo
        hover_logo = powerapps_dark_blue_aiming_logo
        text_on_bandana_color = "white"
        e_learning_btn_color = ZOOM_COLOR # Это для hover
        e_learning_btn_hover = DARK_HOVER_ZOOM
        
        # Для Zoom-конференций кнопка PowerApp не отображается, так что не нужен начальный цвет
        e_learning_btn_color_initial = "transparent" # Устанавливаем прозрачным, но кнопка все равно будет скрыта
        
    elif status_color == PRIMARY_COLOR:
        current_logo = powerapps_green_logo
        hover_logo = powerapps_green_aiming_logo
        text_on_bandana_color = "white"
        e_learning_btn_color = PRIMARY_COLOR
        e_learning_btn_hover = DARK_HOVER_PRIMARY
        e_learning_btn_color_initial = PRIMARY_COLOR
    elif status_color == ORANGE_STATUS:
        current_logo = powerapps_orange_logo
        hover_logo = powerapps_orange_aiming_logo
        text_on_bandana_color = TEXT_COLOR
        e_learning_btn_color = ORANGE_STATUS
        e_learning_btn_hover = DARK_HOVER_ORANGE
        e_learning_btn_color_initial = ORANGE_STATUS
    elif status_color == EXAM_COLOR:
        current_logo = powerapps_blue_logo
        hover_logo = powerapps_blue_aiming_logo
        text_on_bandana_color = TEXT_COLOR
        e_learning_btn_color = EXAM_COLOR
        e_learning_btn_hover = DARK_HOVER_EXAM
        e_learning_btn_color_initial = "transparent" # Фон кнопки "e-learning" для синей банданы - прозрачный
    else:
        current_logo = powerapps_green_logo
        hover_logo = powerapps_green_aiming_logo
        text_on_bandana_color = TEXT_COLOR
        e_learning_btn_color = TEXT_COLOR
        e_learning_btn_hover = DIVIDER_COLOR
        e_learning_btn_color_initial = TEXT_COLOR

    status_block = ctk.CTkFrame(block, fg_color=status_color, corner_radius=0)
    status_block.pack(fill="x", side="top", pady=(0, 5)) 
    
    status_block.grid_columnconfigure(0, weight=1)
    status_block.grid_columnconfigure(1, weight=1)
    status_block.grid_columnconfigure(2, weight=1)
    
    type_frame = ctk.CTkFrame(status_block, fg_color=status_color)
    type_frame.grid(row=0, column=0, padx=10, pady=8, sticky="w")
    
    if lesson_type:
        type_label = ctk.CTkLabel(type_frame, text=lesson_type, font=TYPE_FONT, fg_color=status_color, text_color=text_on_bandana_color)
        type_label.pack(side="left")
    
    if is_remote and zoom_camera_icon:
        camera_label = ctk.CTkLabel(type_frame, text="", image=zoom_camera_icon, fg_color=status_color)
        camera_label.pack(side="left", padx=(5, 0))

    time_label = ctk.CTkLabel(status_block, text=time, font=STATUS_FONT, fg_color=status_color, text_color=text_on_bandana_color)
    time_label.grid(row=0, column=1, padx=10, pady=8, sticky="nsew")
    
    # Кнопка PowerApp (check_in_btn) не отображается для Zoom-конференций
    if show_check_in_button and current_logo and not is_remote:
        check_in_btn = ctk.CTkButton(status_block, text="", image=current_logo, command=lambda: print("Отметка присутствия"), 
                                    width=45, height=45, corner_radius=10, 
                                    fg_color=e_learning_btn_color_initial, # Используем начальный цвет фона
                                    hover_color=e_learning_btn_hover,
                                    text_color="white")
        
        if hover_logo:
            def on_enter(e):
                check_in_btn.configure(image=hover_logo)
            def on_leave(e):
                check_in_btn.configure(image=current_logo)
            check_in_btn.bind("<Enter>", on_enter)
            check_in_btn.bind("<Leave>", on_leave)

        check_in_btn.grid(row=0, column=2, padx=10, pady=5, sticky="e")
    
    info_frame = ctk.CTkFrame(block, fg_color="white") 
    info_frame.pack(side="left", fill="both", expand=True, padx=10, pady=(0, 10))

    documents_btn = ctk.CTkButton(block, text="e-learning", command=lambda: print("Открыть e-learning"), 
                                  fg_color=e_learning_btn_color_initial, # Теперь кнопка "e-learning" также использует начальный цвет
                                  hover_color=e_learning_btn_hover,
                                  text_color="white", corner_radius=10, width=100, font=("Helvetica", 10, "bold"))
    documents_btn.pack(side="right", padx=10, pady=(0, 10))
    
    wrapped_title = textwrap.fill(title, width=30)
    title_label = ctk.CTkLabel(info_frame, text=wrapped_title, font=LESSON_TITLE_FONT, fg_color="white", text_color=TEXT_COLOR)
    title_label.pack(anchor="w", padx=0, pady=(2, 0))

    teacher_label = ctk.CTkLabel(info_frame, text=f"Prof.: {teacher}", font=LESSON_INFO_FONT, fg_color="white", text_color=TEXT_COLOR)
    teacher_label.pack(anchor="w", padx=0, pady=2)

    if is_remote:
        remote_label = ctk.CTkLabel(info_frame, text="Online (Zoom)", font=LESSON_INFO_FONT, fg_color="white", text_color=ZOOM_COLOR)
        remote_label.pack(anchor="w", padx=0, pady=2)
    else:
        room = "N/A"
        address = "Aze. 12-"
        
        match = re.search(r'(\d{3})\*', full_location)
        if match:
            room = match.group(1)
        else:
            room = "102/103"
        
        location_label = ctk.CTkLabel(info_frame, text=f"Loc.: {address}", font=LESSON_INFO_FONT, fg_color="white", text_color=TEXT_COLOR)
        location_label.pack(anchor="w", padx=0, pady=2)
        
        room_label = ctk.CTkLabel(info_frame, text=f"Room: {room}", font=LESSON_INFO_FONT, fg_color="white", text_color=TEXT_COLOR)
        room_label.pack(anchor="w", padx=0, pady=2)
    
    divider_frame = ctk.CTkFrame(parent, fg_color=DIVIDER_COLOR, height=2)
    divider_frame.pack(fill="x", padx=10, pady=5)

def create_collapsible_day(parent, day, lessons):
    day_frame = ctk.CTkFrame(parent, fg_color="transparent") 
    day_frame.pack(fill="x", pady=5)
    
    content_frame = ctk.CTkFrame(day_frame, fg_color="transparent") 
    
    def toggle_content():
        if content_frame.winfo_ismapped():
            content_frame.pack_forget()
            day_button.configure(text=f"▶ {day}")
        else:
            content_frame.pack(fill="x")
            day_button.configure(text=f"▼ {day}")

    day_button = ctk.CTkButton(day_frame, text=f"▶ {day}", command=toggle_content, fg_color=PRIMARY_COLOR, text_color="white", font=LESSON_TITLE_FONT, corner_radius=10)
    day_button.pack(fill="x", pady=2)

    if not lessons:
        no_lessons_label = ctk.CTkLabel(content_frame, text="Нет занятий", font=LESSON_INFO_FONT, fg_color="transparent", text_color=TEXT_COLOR)
        no_lessons_label.pack(pady=10)
    else:
        for lesson in lessons:
            create_lesson_block(content_frame, lesson["time"], lesson["full_title"], lesson["teacher"], lesson["full_location"])

# --- ИНИЦИАЛИЗАЦИЯ ПРИЛОЖЕНИЯ ---
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

root = ctk.CTk()
root.title("Мой Ortus")
root.geometry("400x600")
root.resizable(False, False)

main_frame = ctk.CTkFrame(root, fg_color="transparent") 
main_frame.pack(fill="both", expand=True)

if bg_image:
    bg_label = ctk.CTkLabel(main_frame, image=bg_image, text="")
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    
nav_frame = ctk.CTkFrame(main_frame, fg_color="transparent", corner_radius=0)
nav_frame.pack(fill="x", pady=5)
nav_frame.grid_columnconfigure(0, weight=1)
nav_frame.grid_columnconfigure(1, weight=1)
nav_frame.grid_columnconfigure(2, weight=1)

day_btn = ctk.CTkButton(nav_frame, text="День", command=lambda: update_view("daily"), 
                        fg_color=PRIMARY_COLOR, hover_color=ACTIVE_BUTTON_COLOR, 
                        text_color="white", font=LESSON_TITLE_FONT, corner_radius=10)
day_btn.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

week_btn = ctk.CTkButton(nav_frame, text="Неделя", command=lambda: update_view("weekly"), 
                         fg_color=PRIMARY_COLOR, hover_color=ACTIVE_BUTTON_COLOR, 
                         text_color="white", font=LESSON_TITLE_FONT, corner_radius=10)
week_btn.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

month_btn = ctk.CTkButton(nav_frame, text="Месяц", command=lambda: update_view("monthly"), 
                          fg_color=PRIMARY_COLOR, hover_color=ACTIVE_BUTTON_COLOR, 
                          text_color="white", font=LESSON_TITLE_FONT, corner_radius=10)
month_btn.grid(row=0, column=2, sticky="nsew", padx=5, pady=5)

daily_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
weekly_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
monthly_frame = ctk.CTkFrame(main_frame, fg_color="transparent")

nav_arrows_frame = ctk.CTkFrame(daily_frame, fg_color="transparent")
nav_arrows_frame.pack(fill="x", pady=10)
nav_arrows_frame.grid_columnconfigure(0, weight=1)
nav_arrows_frame.grid_columnconfigure(1, weight=1)
nav_arrows_frame.grid_columnconfigure(2, weight=1)

left_arrow = ctk.CTkButton(nav_arrows_frame, text="<", width=30, command=prev_day, font=HEADER_FONT, fg_color="transparent", text_color="white", hover_color=DIVIDER_COLOR)
today_label = ctk.CTkLabel(nav_arrows_frame, text="", font=HEADER_FONT, fg_color="transparent", text_color="white")
right_arrow = ctk.CTkButton(nav_arrows_frame, text=">", width=30, command=next_day, font=HEADER_FONT, fg_color="transparent", text_color="white", hover_color=DIVIDER_COLOR)

left_arrow.grid(row=0, column=0, sticky="w", padx=5)
today_label.grid(row=0, column=1, sticky="nsew")
right_arrow.grid(row=0, column=2, sticky="e", padx=5)

daily_schedule_frame = ctk.CTkScrollableFrame(daily_frame, fg_color="transparent")
daily_schedule_frame.pack(fill="both", expand=True)

weekly_schedule_frame = ctk.CTkScrollableFrame(weekly_frame, fg_color="transparent")
weekly_schedule_frame.pack(fill="both", expand=True)

monthly_label = ctk.CTkLabel(monthly_frame, text="Месячное расписание\n(реализация будет позже)", font=HEADER_FONT, fg_color="transparent", text_color="white")
monthly_label.pack(pady=20)

all_lessons = [
    {"date": datetime(2025, 9, 17), "time": "08:30 - 10:05", "full_title": "Lect. Programming for Beginners", "teacher": "K.Bikseniece", "full_location": "Aze. 12-102*"},
    {"date": datetime(2025, 9, 17), "time": "10:15 - 11:50", "full_title": "Lab. Computer Networks", "teacher": "M.Fraimans", "full_location": "Rem. -Zoom*"},
    {"date": datetime(2025, 9, 17), "time": "12:30 - 14:05", "full_title": "Lect. Computer Networks", "teacher": "I.Meijers", "full_location": "Rem. -Zoom*"},
    {"date": datetime(2025, 9, 17), "time": "14:30 - 16:05", "full_title": "Pr. Algorithmization and Programming of Solutions", "teacher": "E.Masalskis", "full_location": "Aze. 12-103*"},
    {"date": datetime(2025, 9, 17), "time": "16:15 - 17:50", "full_title": "Lect. Database Systems", "teacher": "V.Šķēle", "full_location": "Aze. 12-102*"},
    {"date": datetime(2025, 9, 18), "time": "08:30 - 10:05", "full_title": "Lect. Mobile App Development", "teacher": "J.Kozlovs", "full_location": "Rem. -Zoom*"},
    {"date": datetime(2025, 9, 18), "time": "10:15 - 11:50", "full_title": "Pr. Mobile App Development", "teacher": "J.Kozlovs", "full_location": "Rem. -Zoom*"},
    {"date": datetime(2025, 9, 18), "time": "12:30 - 14:05", "full_title": "Lab. Data Structures", "teacher": "I.Freibergs", "full_location": "Aze. 12-205*"},
    {"date": datetime(2025, 9, 18), "time": "14:30 - 16:05", "full_title": "Lect. Software Engineering", "teacher": "A.Pētersons", "full_location": "Aze. 12-102*"},
    {"date": datetime(2025, 9, 19), "time": "10:15 - 11:50", "full_title": "Pr. Mathematics", "teacher": "G.Dubkeviča", "full_location": "Zun. 10-305 (D/305)*"},
    {"date": datetime(2025, 9, 19), "time": "12:30 - 14:05", "full_title": "Lect. Artificial Intelligence", "teacher": "A.Vilciņš", "full_location": "Rem. -Zoom*"},
    {"date": datetime(2025, 9, 19), "time": "14:30 - 16:05", "full_title": "Lab. Computer Graphics", "teacher": "D.Zariņš", "full_location": "Aze. 12-301*"},
    {"date": datetime(2025, 9, 20), "time": "08:30 - 10:05", "full_title": "Pr. Cybersecurity", "teacher": "E.Ozoliņš", "full_location": "Aze. 12-102*"},
    {"date": datetime(2025, 9, 20), "time": "10:15 - 11:50", "full_title": "Lect. Cybersecurity", "teacher": "E.Ozoliņš", "full_location": "Aze. 12-102*"},
]

update_view("daily")
root.mainloop()
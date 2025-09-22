import customtkinter as ctk
import tkinter as tk
import textwrap
import re
from datetime import datetime, timedelta
from PIL import Image, ImageTk, ImageFilter, ImageGrab
import os
import random

# --- ЦВЕТА И СТИЛИ ---
ctk.set_appearance_mode("light")

PRIMARY_COLOR = "#409187"
SECONDARY_COLOR = "#E0E0E0"
BLOCK_COLOR = "#ffffff"
TEXT_COLOR = "#333333"
DIVIDER_COLOR = "#d0d0d0"
LECT_COLOR = "#409187"
PRAC_COLOR = "#FFC07F"
LAB_COLOR = "#004D9A"
EXAM_COLOR = "#7FC0FF"
ZOOM_COLOR = "#004D9A"
ACTIVE_BUTTON_COLOR = "#2e7066"
BUTTON_COLOR = "#e8e8e8"
BUTTON_HOVER_COLOR = "#d0d0d0"
SELECTION_BORDER_COLOR = "#2e7066"
DARK_GREEN_HOVER = "#2e7066"
FADED_WHITE = "#ffffff"

# --- ШРИФТЫ ---
HEADER_FONT = ("Helvetica", 18, "bold")
LESSON_TITLE_FONT = ("Helvetica", 14, "bold")
LESSON_INFO_FONT = ("Helvetica", 12)
STATUS_FONT = ("Helvetica", 16, "bold")
TYPE_FONT = ("Helvetica", 14, "bold")
VIZITKA_FONT = ("Helvetica", 24, "bold")
SUBHEADER_FONT = ("Helvetica", 12, "bold")
CENTERED_FONT = ("Helvetica", 14)
WEEK_DOT_FONT = ("Helvetica", 20)

# --- ИКОНКИ ---
zoom_camera_icon = None
powerapps_green_logo = None
powerapps_orange_logo = None
powerapps_blue_logo = None
powerapps_dark_blue_logo = None
powerapps_exam_logo = None

try:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    def load_image(filename, size=(35, 35)):
        path = os.path.join(current_dir, filename)
        if os.path.exists(path):
            return ctk.CTkImage(light_image=Image.open(path), size=size)
        return None

    powerapps_green_logo = load_image("powerapps_green.png")
    powerapps_orange_logo = load_image("powerapps_orange.png")
    powerapps_blue_logo = load_image("powerapps_blue.png")
    powerapps_dark_blue_logo = load_image("powerapps_dark_blue.png")
    powerapps_exam_logo = load_image("powerapps_exam.png")
    zoom_camera_icon = load_image("camera_icon.png")

except Exception as e:
    print(f"❌ Произошла ошибка при загрузке изображений: {e}")

# --- ДАННЫЕ РАСПИСАНИЯ ---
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

def generate_future_lessons(start_date, num_weeks):
    future_lessons = []
    lesson_titles = ["Lect. Data Science", "Pr. Machine Learning", "Lab. Web Development", "Lect. Software Testing"]
    teachers = ["A.Bērziņš", "I.Jansons", "E.Ozoliņš"]
    locations = ["Aze. 12-102*", "Rem. -Zoom*", "Aze. 12-301*"]
    times = ["08:30 - 10:05", "10:15 - 11:50", "12:30 - 14:05", "14:30 - 16:05"]
    for i in range(1, num_weeks * 7 + 1):
        day_date = start_date + timedelta(days=i)
        if day_date.weekday() < 5:
            num_lessons = random.randint(1, 3)
            for _ in range(num_lessons):
                lesson = {
                    "date": day_date,
                    "time": random.choice(times),
                    "full_title": random.choice(lesson_titles),
                    "teacher": random.choice(teachers),
                    "full_location": random.choice(locations)
                }
                future_lessons.append(lesson)
    return future_lessons

all_lessons.extend(generate_future_lessons(datetime(2025, 9, 21), 2))
all_exams = [
    {"date": datetime(2025, 9, 25), "time": "10:00 - 12:00", "full_title": "Exam: Final Exam in Computer Networks", "teacher": "I.Meijers", "full_location": "Aze. 12-102*"},
]

all_lessons.extend([
    {"date": datetime.now(), "time": "09:00 - 10:35", "full_title": "Pr. Test Subject 1", "teacher": "T.L. Test", "full_location": "Aze. 12-105*"},
    {"date": datetime.now(), "time": "10:45 - 12:20", "full_title": "Lect. Test Subject 2", "teacher": "A.P. Test", "full_location": "Rem. -Zoom*"},
])

# --- ГЛОБАЛЬНЫЕ ПЕРЕМЕННЫЕ ---
current_daily_date = datetime.now()
schedule_view_frame = None
overlay_frame = None
popup_menu_root = None

def get_screenshot(widget, blur_radius=10):
    try:
        x, y, width, height = widget.winfo_rootx(), widget.winfo_rooty(), widget.winfo_width(), widget.winfo_height()
        
        if width <= 0 or height <= 0:
            return None

        img = ImageGrab.grab(bbox=(x, y, x + width, y + height))
        if blur_radius > 0:
            img = img.filter(ImageFilter.GaussianBlur(blur_radius))
        return ImageTk.PhotoImage(img)
    except Exception as e:
        return None

def show_popup_menu(choice, button):
    global popup_menu_root
    
    if popup_menu_root and popup_menu_root.winfo_exists():
        return

    popup_menu_root = ctk.CTkToplevel(root)
    popup_menu_root.overrideredirect(True)
    popup_menu_root.attributes("-alpha", 0) 
    
    root_x = root.winfo_x()
    root_y = root.winfo_y()
    root_width = root.winfo_width()
    root_height = root.winfo_height()
    
    popup_menu_root.geometry(f"{root_width}x{root_height}+{root_x}+{root_y}")
    
    bg_label = ctk.CTkLabel(popup_menu_root, text="", fg_color="#ffffff", corner_radius=0)
    bg_label.place(relx=0, rely=0, relwidth=1, relheight=1)

    menu_frame = ctk.CTkFrame(bg_label, fg_color=FADED_WHITE, corner_radius=10, width=250, border_color=PRIMARY_COLOR, border_width=2)
    menu_frame.place(relx=0.5, rely=0.5, anchor="center")

    ctk.CTkLabel(menu_frame, text=f"Выбрать {choice}", font=HEADER_FONT, text_color=TEXT_COLOR).pack(pady=10)
    
    options = ["2025/2026 Autumn", "2026/2027 Spring"] if choice == "Семестр" else ["Computer Systems", "Software Engineering"]
    
    original_text = button.cget("text")
    
    def on_option_select(option_text):
        if option_text is not None:
            if choice == "Семестр":
                button.configure(text=f"{option_text} ▼")
            elif choice == "Программа":
                button.configure(text=f"{option_text} ▼")
        
        def fade_out():
            alpha = popup_menu_root.attributes("-alpha")
            if alpha > 0.1:
                alpha -= 0.1
                popup_menu_root.attributes("-alpha", alpha)
                popup_menu_root.after(20, fade_out)
            else:
                popup_menu_root.destroy()
        fade_out()

    for option in options:
        ctk.CTkButton(menu_frame, text=option, command=lambda o=option: on_option_select(o), 
                      fg_color=BUTTON_COLOR, hover_color=DARK_GREEN_HOVER, text_color=TEXT_COLOR).pack(fill="x", pady=5, padx=20)
    
    def close_popup(event):
        if popup_menu_root:
            x, y = event.x_root, event.y_root
            if not (menu_frame.winfo_rootx() <= x <= menu_frame.winfo_rootx() + menu_frame.winfo_width() and
                    menu_frame.winfo_rooty() <= y <= menu_frame.winfo_rooty() + menu_frame.winfo_height()):
                on_option_select(None)
    
    popup_menu_root.bind("<Button-1>", close_popup)
    
    def fade_in():
        alpha = popup_menu_root.attributes("-alpha")
        if alpha < 0.9:
            alpha += 0.1
            popup_menu_root.attributes("-alpha", alpha)
            popup_menu_root.after(20, fade_in)
        else:
            popup_menu_root.attributes("-alpha", 0.9)

    fade_in()


def update_daily_view(date):
    global current_daily_date
    current_daily_date = date
    for widget in schedule_view_frame.winfo_children():
        widget.destroy()
    date_str = date.strftime("%d. %b., %a")
    date_label.configure(text=date_str)
    is_today = (date.date() == datetime.now().date())
    lessons_and_exams = sorted([lesson for lesson in all_lessons + all_exams if lesson['date'].date() == date.date()], key=lambda x: datetime.strptime(x['time'].split(' - ')[0], "%H:%M"))
    if not lessons_and_exams:
        no_lessons_frame = ctk.CTkFrame(schedule_view_frame, fg_color="transparent", height=150)
        no_lessons_frame.pack(fill="x", expand=True)
        no_lessons_label = ctk.CTkLabel(no_lessons_frame, text="На сегодня занятий нет.", font=LESSON_TITLE_FONT, fg_color="transparent", text_color=TEXT_COLOR)
        no_lessons_label.pack(pady=20)
    else:
        for lesson in lessons_and_exams:
            create_lesson_block(schedule_view_frame, lesson["time"], lesson["full_title"], lesson["teacher"], lesson["full_location"], is_today)


def update_weekly_view(date):
    global current_daily_date
    current_daily_date = date
    # Очищаем все виджеты перед обновлением
    for widget in schedule_view_frame.winfo_children():
        widget.destroy()
    week_start = date - timedelta(days=date.weekday())
    week_end = week_start + timedelta(days=6)
    date_label.configure(text=f"{week_start.strftime('%d. %b.')} - {week_end.strftime('%d. %b.')}")
    for i in range(7):
        day_date = week_start + timedelta(days=i)
        day_name = day_date.strftime("%A, %d %B")
        lessons = sorted([lesson for lesson in all_lessons if lesson['date'].date() == day_date.date()], key=lambda x: datetime.strptime(x['time'].split(' - ')[0], "%H:%M"))
        create_collapsible_day(schedule_view_frame, day_name, lessons)


def update_monthly_view():
    global current_daily_date
    current_daily_date = datetime.now()
    for widget in schedule_view_frame.winfo_children():
        widget.destroy()
    
    first_day_of_month = current_daily_date.replace(day=1)
    last_day_of_month = (first_day_of_month.replace(month=first_day_of_month.month % 12 + 1, day=1) - timedelta(days=1))
    
    date_label.configure(text=f"{first_day_of_month.strftime('%d. %b.')} - {last_day_of_month.strftime('%d. %b.')}")
    
    monthly_label = ctk.CTkLabel(schedule_view_frame, text="Месячное расписание\n(реализация будет позже)", font=HEADER_FONT, fg_color="transparent", text_color=TEXT_COLOR)
    monthly_label.pack(pady=20)


def update_view(view):
    set_active_button(view)
    if view == "daily":
        today_label.configure(text="Сегодня:")
        left_arrow.configure(command=prev_day, state="normal")
        right_arrow.configure(command=next_day, state="normal")
        update_daily_view(datetime.now())
    elif view == "weekly":
        today_label.configure(text="Неделя:")
        left_arrow.configure(command=prev_week, state="normal")
        right_arrow.configure(command=next_week, state="normal")
        update_weekly_view(datetime.now())
    elif view == "monthly":
        today_label.configure(text="Месяц:")
        left_arrow.configure(command=lambda: None, state="disabled", fg_color="transparent", text_color="gray")
        right_arrow.configure(command=lambda: None, state="disabled", fg_color="transparent", text_color="gray")
        update_monthly_view()


def set_active_button(view_name):
    for btn in [day_btn, week_btn, month_btn]:
        btn.configure(fg_color=BUTTON_COLOR, hover_color=BUTTON_HOVER_COLOR, text_color=TEXT_COLOR)
    if view_name == "daily":
        day_btn.configure(fg_color=ACTIVE_BUTTON_COLOR, hover_color=ACTIVE_BUTTON_COLOR, text_color="white")
    elif view_name == "weekly":
        week_btn.configure(fg_color=ACTIVE_BUTTON_COLOR, hover_color=ACTIVE_BUTTON_COLOR, text_color="white")
    elif view_name == "monthly":
        month_btn.configure(fg_color=ACTIVE_BUTTON_COLOR, hover_color=ACTIVE_BUTTON_COLOR, text_color="white")


def next_day():
    update_daily_view(current_daily_date + timedelta(days=1))


def prev_day():
    update_daily_view(current_daily_date - timedelta(days=1))


def next_week():
    update_weekly_view(current_daily_date + timedelta(weeks=1))


def prev_week():
    update_weekly_view(current_daily_date - timedelta(weeks=1))


def create_lesson_block(parent, time, full_title, teacher, full_location, show_check_in_button=False):
    block = ctk.CTkFrame(parent, fg_color=BLOCK_COLOR, border_width=1, corner_radius=10, border_color=DIVIDER_COLOR)
    block.pack(fill="x", padx=10, pady=5)
    
    is_remote = "Rem." in full_location or "Zoom" in full_location
    lesson_type, title, status_color = "", full_title, LECT_COLOR

    if 'Pr.' in full_title:
        lesson_type, title, status_color = "Prac.", full_title.replace("Pr. ", "").strip(), PRAC_COLOR
    elif 'Lect.' in full_title:
        lesson_type, title, status_color = "Lect.", full_title.replace("Lect. ", "").strip(), LECT_COLOR
    elif 'Lab.' in full_title:
        lesson_type, title, status_color = "Lab.", full_title.replace("Lab. ", "").strip(), LAB_COLOR
    elif 'Exam' in full_title:
        lesson_type, title, status_color = "Exam.", full_title.replace("Exam: ", "").strip(), EXAM_COLOR
    
    if is_remote:
        status_color = ZOOM_COLOR

    current_logo = powerapps_green_logo
    if status_color == PRAC_COLOR and powerapps_orange_logo:
        current_logo = powerapps_orange_logo
    elif status_color == LECT_COLOR and powerapps_green_logo:
        current_logo = powerapps_green_logo
    elif status_color == LAB_COLOR and powerapps_blue_logo:
        current_logo = powerapps_blue_logo
    elif status_color == EXAM_COLOR and powerapps_exam_logo:
        current_logo = powerapps_exam_logo
    elif status_color == ZOOM_COLOR and powerapps_dark_blue_logo:
        current_logo = powerapps_dark_blue_logo
    
    text_on_bandana_color = "white" if status_color in [LECT_COLOR, LAB_COLOR, ZOOM_COLOR, EXAM_COLOR] else TEXT_COLOR
    
    status_block = ctk.CTkFrame(block, fg_color=status_color, corner_radius=10)
    status_block.pack(fill="x", pady=(0, 0), padx=0)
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
    
    if show_check_in_button and current_logo:
        check_in_btn = ctk.CTkButton(status_block, text="", image=current_logo, command=lambda: print("Отметка присутствия"), width=45, height=45, corner_radius=10, fg_color=status_color, hover_color=status_color, text_color="white")
        check_in_btn.grid(row=0, column=2, padx=10, pady=5, sticky="e")
    
    info_container = ctk.CTkFrame(block, fg_color=BLOCK_COLOR)
    info_container.pack(fill="x", padx=10, pady=(5, 10))

    info_frame = ctk.CTkFrame(info_container, fg_color=BLOCK_COLOR) 
    info_frame.pack(side="left", fill="both", expand=True)

    documents_btn = ctk.CTkButton(info_container, text="e-learning", command=lambda: print("Открыть e-learning"), 
                                  fg_color=status_color, hover_color=status_color, text_color="white", 
                                  corner_radius=10, width=100, font=("Helvetica", 10, "bold"))
    documents_btn.pack(side="right", padx=(10, 0))
    
    wrapped_title = textwrap.fill(title, width=30)
    title_label = ctk.CTkLabel(info_frame, text=wrapped_title, font=LESSON_TITLE_FONT, fg_color=BLOCK_COLOR, text_color=TEXT_COLOR)
    title_label.pack(anchor="w", padx=0, pady=(2, 0))
    
    teacher_label = ctk.CTkLabel(info_frame, text=f"Prof.: {teacher}", font=LESSON_INFO_FONT, fg_color=BLOCK_COLOR, text_color=TEXT_COLOR)
    teacher_label.pack(anchor="w", padx=0, pady=2)
    
    if is_remote:
        remote_label = ctk.CTkLabel(info_frame, text="Online (Zoom)", font=LESSON_INFO_FONT, fg_color=BLOCK_COLOR, text_color=ZOOM_COLOR)
        remote_label.pack(anchor="w", padx=0, pady=2)
    else:
        room = re.search(r'(\d{3})\*', full_location)
        room_num = room.group(1) if room else "N/A"
        location_label = ctk.CTkLabel(info_frame, text=f"Loc.: Aze. 12-{room_num}", font=LESSON_INFO_FONT, fg_color=BLOCK_COLOR, text_color=TEXT_COLOR)
        location_label.pack(anchor="w", padx=0, pady=2)
    
    divider_frame = ctk.CTkFrame(parent, fg_color=DIVIDER_COLOR, height=2)
    divider_frame.pack(fill="x", padx=10, pady=5)


def create_collapsible_day(parent, day, lessons):
    day_frame = ctk.CTkFrame(parent, fg_color="transparent")
    day_frame.pack(fill="x", pady=5)
    
    content_frame = ctk.CTkFrame(day_frame, fg_color="transparent")
    content_frame.is_open = False
    
    def toggle_content():
        if content_frame.is_open:
            content_frame.pack_forget()
            day_button.configure(text=f"▶ {day}")
            content_frame.is_open = False
        else:
            # Очищаем содержимое перед раскрытием
            for widget in content_frame.winfo_children():
                widget.destroy()
            if not lessons:
                no_lessons_label = ctk.CTkLabel(content_frame, text="Нет занятий", font=LESSON_INFO_FONT, fg_color="transparent", text_color=TEXT_COLOR)
                no_lessons_label.pack(pady=10)
            else:
                for lesson in lessons:
                    create_lesson_block(content_frame, lesson["time"], lesson["full_title"], lesson["teacher"], lesson["full_location"])
            content_frame.pack(fill="x")
            day_button.configure(text=f"▼ {day}")
            content_frame.is_open = True
    
    day_button = ctk.CTkButton(day_frame, text=f"▶ {day}", command=toggle_content, fg_color=PRIMARY_COLOR, text_color="white", font=LESSON_TITLE_FONT, corner_radius=10)
    day_button.pack(fill="x", pady=2)


def create_academic_calendar_block(parent):
    calendar_frame = ctk.CTkFrame(parent, fg_color=BLOCK_COLOR, corner_radius=10)
    calendar_frame.pack(fill="x", padx=10, pady=20)
    
    header_frame = ctk.CTkFrame(calendar_frame, fg_color=PRIMARY_COLOR, border_color=PRIMARY_COLOR, border_width=2)
    header_frame.pack(fill="x", pady=(0, 0), padx=0)
    ctk.CTkLabel(header_frame, text="ACADEMIC CALENDAR", font=HEADER_FONT, text_color="white").pack(pady=10)
    
    content_frame = ctk.CTkFrame(calendar_frame, fg_color=BLOCK_COLOR)
    content_frame.pack(fill="x", padx=10, pady=(10, 10))

    calendar_data = [
        {"period": "Autumn semester", "date_range": "01.09.2025. – 23.01.2026.", "bold": True, "centered": True},
    ]
    
    start_sem_date = datetime(2025, 9, 1)
    end_sem_date = datetime(2026, 1, 23)
    current_week_start = start_sem_date
    week_num = 1
    
    today = datetime.now().date()
    
    week_list = []
    while current_week_start <= end_sem_date:
        week_end = current_week_start + timedelta(days=6)
        
        if current_week_start >= datetime(2025,12,22) and current_week_start <= datetime(2026,1,2):
            current_week_start += timedelta(days=7)
            continue
        
        if week_end > end_sem_date:
            week_end = end_sem_date

        week_list.append({
            "period": f"{week_num} week", 
            "date_range": f"{current_week_start.strftime('%d.%m.%Y.')} – {week_end.strftime('%d.%m.%Y.')}", 
            "start_date": current_week_start
        })
        current_week_start += timedelta(days=7)
        week_num += 1

    week_list.append({"period": "Winter Holidays ❄️", "date_range": "22.12.2025. – 02.01.2026.", "bold": True, "centered": True})
    week_list.append({"period": "Winter semester", "date_range": "26.01.2026. – 06.02.2026.", "bold": True, "centered": True})

    for i, item in enumerate(week_list):
        if item.get("centered"):
            line_frame = ctk.CTkFrame(content_frame, fg_color=BLOCK_COLOR)
            line_frame.pack(fill="x", padx=0, pady=(10, 0))
            period_label = ctk.CTkLabel(line_frame, text=item["period"], font=("Helvetica", 12, "bold"), text_color=TEXT_COLOR)
            period_label.pack(side="top", anchor="center")
            date_label = ctk.CTkLabel(line_frame, text=item["date_range"], font=("Helvetica", 12, "bold"), text_color=TEXT_COLOR)
            date_label.pack(side="top", anchor="center")
            
            divider = ctk.CTkFrame(content_frame, fg_color=DIVIDER_COLOR, height=1)
            divider.pack(fill="x", pady=10)
        else:
            is_current_week = (item["start_date"].date() <= today <= (item["start_date"] + timedelta(days=6)).date())
            
            if is_current_week:
                top_divider = ctk.CTkFrame(content_frame, fg_color=PRIMARY_COLOR, height=2)
                top_divider.pack(fill="x", pady=(2, 0))
            
            line_frame = ctk.CTkFrame(content_frame, fg_color=BLOCK_COLOR)
            line_frame.pack(fill="x", padx=0, pady=0)
            
            dot_color = PRIMARY_COLOR if is_current_week else "gray"
            dot_label = ctk.CTkLabel(line_frame, text="●", font=WEEK_DOT_FONT, text_color=dot_color, fg_color="transparent")
            dot_label.pack(side="left", padx=(10, 5))
            
            period_label = ctk.CTkLabel(line_frame, text=item["period"], font=("Helvetica", 12), text_color=TEXT_COLOR)
            period_label.pack(side="left", padx=5, pady=5)
            
            date_label = ctk.CTkLabel(line_frame, text=item["date_range"], font=("Helvetica", 12), text_color=TEXT_COLOR)
            date_label.pack(side="right", padx=5, pady=5)
            
            bottom_divider = ctk.CTkFrame(content_frame, fg_color=PRIMARY_COLOR if is_current_week else DIVIDER_COLOR, height=2)
            bottom_divider.pack(fill="x", pady=(0, 2))


def fade_in_schedule(widget):
    widget.pack_forget()
    widget.attributes("-alpha", 0)
    widget.pack(fill="both", expand=True)
    def fade():
        alpha = widget.attributes("-alpha")
        if alpha < 1.0:
            alpha += 0.1
            widget.attributes("-alpha", min(alpha, 1.0))
            root.after(20, fade)
    fade()

# --- ГЛАВНОЕ ОКНО ---
root = ctk.CTk()
root.title("Мой Ortus")
root.geometry("400x600")
root.resizable(False, False)
root.configure(fg_color=SECONDARY_COLOR)

main_frame = ctk.CTkScrollableFrame(root, fg_color=SECONDARY_COLOR)
main_frame.pack(fill="both", expand=True)

# 1. Визитка
vizitka_frame = ctk.CTkFrame(main_frame, fg_color=PRIMARY_COLOR, corner_radius=10, border_color=SELECTION_BORDER_COLOR, border_width=2)
vizitka_frame.pack(fill="x", padx=10, pady=10)
ctk.CTkLabel(vizitka_frame, text="RTU", font=VIZITKA_FONT, text_color="white").pack(pady=(10, 0))
ctk.CTkLabel(vizitka_frame, text="РАСПИСАНИЕ ЗАНЯТИЙ", font=SUBHEADER_FONT, text_color="white").pack(pady=(0, 10))

# 2. График проверок
checking_frame = ctk.CTkFrame(main_frame, fg_color=BLOCK_COLOR, corner_radius=10)
checking_frame.pack(fill="x", padx=10, pady=10)
checking_header = ctk.CTkFrame(checking_frame, fg_color=PRIMARY_COLOR, border_color=PRIMARY_COLOR, border_width=2)
checking_header.pack(fill="x", pady=(0, 0), padx=0)
ctk.CTkLabel(checking_header, text="ГРАФИК ПРОВЕРОК", font=HEADER_FONT, text_color="white").pack(pady=10)
checking_content = ctk.CTkFrame(checking_frame, fg_color=BLOCK_COLOR)
checking_content.pack(fill="x", padx=10, pady=10)
semester_frame = ctk.CTkFrame(checking_content, fg_color="transparent")
semester_frame.pack(fill="x", pady=(0, 5))
ctk.CTkLabel(semester_frame, text="Семестр", font=LESSON_INFO_FONT, text_color=TEXT_COLOR).pack(side="left")
semester_button = ctk.CTkButton(semester_frame, text="2025/2026 Autumn Semester ▼", command=lambda: show_popup_menu("Семестр", semester_button), fg_color=BUTTON_COLOR, hover_color=BUTTON_HOVER_COLOR, text_color=TEXT_COLOR)
semester_button.pack(side="right")
program_frame = ctk.CTkFrame(checking_content, fg_color="transparent")
program_frame.pack(fill="x", pady=(0, 5))
ctk.CTkLabel(program_frame, text="Программа", font=LESSON_INFO_FONT, text_color=TEXT_COLOR).pack(side="left")
program_button = ctk.CTkButton(program_frame, text="Computer Systems (ADPRO) ▼", command=lambda: show_popup_menu("Программа", program_button), fg_color=BUTTON_COLOR, hover_color=BUTTON_HOVER_COLOR, text_color=TEXT_COLOR)
program_button.pack(side="right")
table_headers = ctk.CTkFrame(checking_content, fg_color=BLOCK_COLOR)
table_headers.pack(fill="x", pady=(10, 5))
table_headers.grid_columnconfigure(0, weight=1)
table_headers.grid_columnconfigure(1, weight=1)
table_headers.grid_columnconfigure(2, weight=1)
table_headers.grid_columnconfigure(3, weight=1)
headers = ["Date", "Time", "Title", "Room"]
for i, header in enumerate(headers):
    ctk.CTkLabel(table_headers, text=header, font=SUBHEADER_FONT, text_color=TEXT_COLOR).grid(row=0, column=i, sticky="nsew")
dash_frame = ctk.CTkFrame(checking_content, fg_color="transparent")
dash_frame.pack(fill="x")
for i in range(4):
    ctk.CTkLabel(dash_frame, text="-", font=LESSON_INFO_FONT, text_color=TEXT_COLOR).grid(row=0, column=i, padx=20, pady=10, sticky="nsew")
dash_frame.grid_columnconfigure(0, weight=1)
dash_frame.grid_columnconfigure(1, weight=1)
dash_frame.grid_columnconfigure(2, weight=1)
dash_frame.grid_columnconfigure(3, weight=1)

# 3. Расписание
schedule_frame = ctk.CTkFrame(main_frame, fg_color=BLOCK_COLOR, corner_radius=10)
schedule_frame.pack(fill="x", padx=10, pady=10)
schedule_header = ctk.CTkFrame(schedule_frame, fg_color=PRIMARY_COLOR, border_color=PRIMARY_COLOR, border_width=2)
schedule_header.pack(fill="x", pady=(0, 0), padx=0)
ctk.CTkLabel(schedule_header, text="РАСПИСАНИЕ", font=HEADER_FONT, text_color="white").pack(pady=10)
schedule_content = ctk.CTkFrame(schedule_frame, fg_color=BLOCK_COLOR)
schedule_content.pack(fill="x", padx=10, pady=10)
semester_frame_schedule = ctk.CTkFrame(schedule_content, fg_color="transparent")
semester_frame_schedule.pack(fill="x", pady=(0, 5))
ctk.CTkLabel(semester_frame_schedule, text="Семестр", font=LESSON_INFO_FONT, text_color=TEXT_COLOR).pack(side="left")
semester_button_schedule = ctk.CTkButton(semester_frame_schedule, text="2025/2026 Autumn Semester ▼", command=lambda: show_popup_menu("Семестр", semester_button_schedule), fg_color=BUTTON_COLOR, hover_color=BUTTON_HOVER_COLOR, text_color=TEXT_COLOR)
semester_button_schedule.pack(side="right")
program_frame_schedule = ctk.CTkFrame(schedule_content, fg_color="transparent")
program_frame_schedule.pack(fill="x", pady=(0, 5))
ctk.CTkLabel(program_frame_schedule, text="Программа", font=LESSON_INFO_FONT, text_color=TEXT_COLOR).pack(side="left")
program_button_schedule = ctk.CTkButton(program_frame_schedule, text="Computer Systems (ADPRO) ▼", command=lambda: show_popup_menu("Программа", program_button_schedule), fg_color=BUTTON_COLOR, hover_color=BUTTON_HOVER_COLOR, text_color=TEXT_COLOR)
program_button_schedule.pack(side="right")

nav_frame = ctk.CTkFrame(schedule_content, fg_color=BLOCK_COLOR, corner_radius=10)
nav_frame.pack(fill="x", padx=0, pady=10)
nav_frame.grid_columnconfigure(0, weight=1)
nav_frame.grid_columnconfigure(1, weight=1)
nav_frame.grid_columnconfigure(2, weight=1)
day_btn = ctk.CTkButton(nav_frame, text="День", command=lambda: update_view("daily"), font=LESSON_TITLE_FONT, corner_radius=10)
day_btn.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
week_btn = ctk.CTkButton(nav_frame, text="Неделя", command=lambda: update_view("weekly"), font=LESSON_TITLE_FONT, corner_radius=10)
week_btn.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
month_btn = ctk.CTkButton(nav_frame, text="Месяц", command=lambda: update_view("monthly"), font=LESSON_TITLE_FONT, corner_radius=10)
month_btn.grid(row=0, column=2, sticky="nsew", padx=5, pady=5)

nav_arrows_frame = ctk.CTkFrame(schedule_content, fg_color="transparent")
nav_arrows_frame.pack(fill="x", pady=(0, 10))
nav_arrows_frame.grid_columnconfigure(0, weight=1)
nav_arrows_frame.grid_columnconfigure(1, weight=1)
nav_arrows_frame.grid_columnconfigure(2, weight=1)
nav_arrows_frame.grid_columnconfigure(3, weight=1)
left_arrow = ctk.CTkButton(nav_arrows_frame, text="<", width=30, font=HEADER_FONT, fg_color="transparent", text_color=TEXT_COLOR, hover_color=DIVIDER_COLOR)
today_label = ctk.CTkLabel(nav_arrows_frame, text="Сегодня:", font=HEADER_FONT, fg_color="transparent", text_color=TEXT_COLOR)
date_label = ctk.CTkLabel(nav_arrows_frame, text="", font=HEADER_FONT, fg_color="transparent", text_color=TEXT_COLOR)
right_arrow = ctk.CTkButton(nav_arrows_frame, text=">", width=30, font=HEADER_FONT, fg_color="transparent", text_color=TEXT_COLOR, hover_color=DIVIDER_COLOR)
left_arrow.grid(row=0, column=0, sticky="w", padx=5)
today_label.grid(row=0, column=1, sticky="e")
date_label.grid(row=0, column=2, sticky="w")
right_arrow.grid(row=0, column=3, sticky="e", padx=5)

schedule_view_frame = ctk.CTkFrame(schedule_content, fg_color="transparent")
schedule_view_frame.pack(fill="both", expand=True)

# 4. Академический календарь
create_academic_calendar_block(main_frame)

update_view("daily")
root.mainloop()
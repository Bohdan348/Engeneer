import os
import tkinter as tk
from tkinter import messagebox
from fractions import Fraction

##############################################################################
# 1) DICTIONARIES FOR ENGLISH / UKRAINIAN TEXT
##############################################################################
LANG_EN = {
    "lang_en": "English",
    "lang_ua": "Ukrainian",
    "mode_drill": "Drill Selection",
    "mode_thread": "Thread Selection",
    "mode_calc": "Calculator",
    "mode_pipe": "Pipe Selection",
    "settings": "Mode Change",
    "label_enter_dimension": "Enter dimension:",
    "label_thread_diameter": "Thread diameter:",
    "label_thread_pitch": "Pitch / TPI:",
    "label_enter_temperature": "Temperature",
    "label_enter_pressure": "Pressure",
    "button_calculate": "Calculate",
    "apply": "Apply",
    "title_main": "Engineering AI",
    "error_title": "Error",
    "error_no_value_drill": "Please enter a value for DRILL mode!",
    "error_no_value_calc": "Please enter a value for CALCULATOR mode!",
    "error_no_value_thread": "Please enter DIAMETER and PITCH/TPI for THREAD mode!",
    "error_value_positive": "Value must be > 0!",
    "error_invalid_mm": "Invalid mm format!",
    "error_invalid_inch": "Invalid inch format!",
    "error_invalid_thread": "Invalid diameter/pitch for thread!",
    "error_no_value_pipe": "Please enter a value for PIPE mode!",
    "error_no_value_temp": "Please enter Temperature",
    "error_no_value_pressure": "Please enter Pressure",
    "mode_drill_info": "Mode: Drill Selection",
    "mode_calc_info": "Mode: Calculator",
    "mode_pipe_info": "Mode: Pipe Selection",
    "mode_thread_info": "Mode: Thread Selection",
    "mode_temperature_info": "Temperature mode",
    "mode_pressure_info": "Pressure mode",
    "section_missing": "Section is empty or missing.",
    "exact_match": "Exact match found!",
    "no_suitable": "No suitable values found.",
    "nearest_smaller": "Nearest smaller",
    "nearest_larger": "Nearest larger",
    "user_entered": "User entered",
    "equivalent": "Equivalent",
    "approx_fraction": "Approx fraction",
    "searching_in": "Searching in",
    "searching_in_pipes": "Searching in Pipes",
    "exact_diam_tpi_found": "Exact diameter + TPI found:",
    "exact_diam_found_pitch_not": "Exact diameter found, pitch/TPI not matched. Possible variants:",
    "no_exact_diam": "No exact diameter match. Two nearest:",
    "smaller_word": "Smaller",
    "larger_word": "Larger",
    "sizes": "Sizes",
    "temperature": "Temperature",
    "presure": "Pressure",
    "db_not_used": "Database not used in Calculator mode",
    "unit_mm": "mm",
    "unit_in": "in",
    "unit_celsius": "°C",
    "unit_fahrenheit": "°F",
    "unit_psi": "PSI",
    "unit_bar": "Bar",
    "switch_to_mini": "Switch to Mini",
    "switch_to_pro": "Switch to Pro",
    "mini_title": "Mini Converter"
}

LANG_UA = {
    "lang_en": "Англійська",
    "lang_ua": "Українська",
    "mode_drill": "Вибір свердла",
    "mode_thread": "Вибір різьби",
    "mode_calc": "Калькулятор",
    "mode_pipe": "Вибір труби",
    "settings": "Зміна Режиму",
    "label_enter_dimension": "Введіть значення:",
    "label_thread_diameter": "Діаметр різьби:",
    "label_thread_pitch": "Крок / TPI:",
    "label_enter_temperature": "Температура",
    "label_enter_pressure": "Тиск",
    "button_calculate": "Розрахувати",
    "apply": "Застосувати",
    "title_main": "Інженерний ІІ",
    "error_title": "Помилка",
    "error_no_value_drill": "Введіть значення для режиму СВЕРДЛО!",
    "error_no_value_calc": "Введіть значення для режиму КАЛЬКУЛЯТОР!",
    "error_no_value_thread": "Введіть ДІАМЕТР і КРОК/TPI для режиму РІЗЬБА!",
    "error_value_positive": "Значення повинно бути > 0!",
    "error_invalid_mm": "Некоректний формат (мм)!",
    "error_invalid_inch": "Некоректний формат (дюйми)!",
    "error_invalid_thread": "Некоректні діаметр/крок різьби!",
    "error_no_value_pipe": "Введіть значення для режиму ТРУБА!",
    "error_no_value_temp": "Введіть Температуру",
    "error_no_value_pressure": "Введіть Тиск",
    "mode_drill_info": "Режим: Вибір свердла",
    "mode_calc_info": "Режим: Калькулятор",
    "mode_pipe_info": "Режим: Вибір труби",
    "mode_thread_info": "Режим: Вибір різьби",
    "mode_temperature_info": "Конвертація температури",
    "mode_pressure_info": "Конвертація тиску",
    "section_missing": "Розділ відсутній або порожній.",
    "exact_match": "Знайдено точне співпадіння!",
    "no_suitable": "Не знайдено відповідних значень.",
    "nearest_smaller": "Найближче менше",
    "nearest_larger": "Найближче більше",
    "user_entered": "Ви ввели",
    "equivalent": "Еквівалент",
    "approx_fraction": "Приблизна дроба",
    "searching_in": "Пошук у",
    "searching_in_pipes": "Пошук у трубах",
    "exact_diam_tpi_found": "Знайдено точний діаметр + TPI:",
    "exact_diam_found_pitch_not": "Точний діаметр знайдено, крок/TPI не співпав. Можливі варіанти:",
    "no_exact_diam": "Нема точного діаметра. Два найближчі:",
    "smaller_word": "Менше",
    "larger_word": "Більше",
    "sizes": "Розміри",
    "temperature": "Температура",
    "presure": "Тиск",
    "db_not_used": "База даних не використовується в режимі КАЛЬКУЛЯТОР",
    "unit_mm": "мм",
    "unit_in": "дюйм",
    "unit_celsius": "°C",
    "unit_fahrenheit": "°F",
    "unit_psi": "PSI",
    "unit_bar": "Бар",
    "switch_to_mini": "Перейти в Міні",
    "switch_to_pro": "Перейти в Про",
    "mini_title": "Міні Конвертер"
}

current_lang = 'en'

def tr(key: str) -> str:
    if current_lang == 'en':
        return LANG_EN.get(key, f"?{key}?")
    else:
        return LANG_UA.get(key, f"?{key}?")

##############################################################################
# CORE CONVERSIONS
##############################################################################
def mm_to_inch(mm_val: float) -> float:
    return mm_val / 25.4

def inch_to_mm(in_val: float) -> float:
    return in_val * 25.4

def fraction_approx(in_val: float) -> str:
    allowed_den = [4, 8, 16, 32, 64]
    best_diff = float('inf')
    best_num = 0
    best_den = 1
    for d in allowed_den:
        n = round(in_val * d)
        cand = n / d
        diff = abs(cand - in_val)
        if diff < best_diff:
            best_diff = diff
            best_num = n
            best_den = d
    return f"{best_num}/{best_den}"

def parse_inch_str(s: str) -> float:
    s = s.strip()
    parts = s.split()
    if len(parts) == 2:
        try:
            w = float(parts[0])
            f = float(Fraction(parts[1]))
            return w + f
        except ValueError:
            pass
    if '/' in s:
        return float(Fraction(s))
    else:
        return float(s)

def parse_mm_str(s: str) -> float:
    return float(s)

def find_exact_or_nearest(value: float, data_list: list, tol=1e-6):
    for (orig, db_val) in data_list:
        if abs(db_val - value) <= tol:
            return (True, orig, db_val)
    low = None
    high = None
    last_under = None
    for (orig, db_val) in data_list:
        if db_val < value:
            last_under = (orig, db_val)
        elif db_val > value and high is None:
            high = (orig, db_val)
            break
    low = last_under
    return (False, low, high)

##############################################################################
# DATABASE PARSING (same as original)
##############################################################################
def parse_db_drills(file_path: str):
    drills_in = []
    drills_mm = []
    if not os.path.isfile(file_path):
        return (drills_in, drills_mm)
    cur_section = None
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith("[") and line.endswith("]"):
                sec = line[1:-1].strip()
                if sec == "Drillsize-in":
                    cur_section = "in"
                elif sec == "Drillsize-mm":
                    cur_section = "mm"
                else:
                    cur_section = None
                continue
            if cur_section == "in":
                try:
                    v_in = parse_inch_str(line)
                    drills_in.append((line, v_in))
                except ValueError:
                    pass
            elif cur_section == "mm":
                try:
                    v_mm = parse_mm_str(line)
                    drills_mm.append((line, v_mm))
                except ValueError:
                    pass
    drills_in.sort(key=lambda x: x[1])
    drills_mm.sort(key=lambda x: x[1])
    return (drills_in, drills_mm)

def parse_db_pipes(file_path: str):
    pipes_in = []
    pipes_mm = []
    if not os.path.isfile(file_path):
        return (pipes_in, pipes_mm)
    cur_section = None
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith("[") and line.endswith("]"):
                sec = line[1:-1].strip()
                if sec == "Pipes-in":
                    cur_section = "in"
                elif sec == "Pipes-mm":
                    cur_section = "mm"
                else:
                    cur_section = None
                continue
            if cur_section == "in":
                pipes_in.append((line, parse_inch_str(line)))
            elif cur_section == "mm":
                pipes_mm.append((line, parse_mm_str(line)))
    pipes_in.sort(key=lambda x: x[1])
    pipes_mm.sort(key=lambda x: x[1])
    return (pipes_in, pipes_mm)

def parse_db_threads(file_path: str):
    threads_in = []
    threads_mm = []
    if not os.path.isfile(file_path):
        return (threads_in, threads_mm)
    def parse_thread_inch(line: str):
        if '-' not in line:
            return None
        parts = line.split('-')
        if len(parts) != 2:
            return None
        d_str, t_str = parts
        try:
            d_in = parse_inch_str(d_str.strip())
            t = float(t_str.strip())
            return (d_in, t, line.strip())
        except:
            return None
    def parse_thread_mm(line: str):
        if 'x' not in line:
            return None
        parts = line.split('x')
        if len(parts) != 2:
            return None
        d_str, p_str = parts
        try:
            d_mm = float(d_str.strip())
            p_mm = float(p_str.strip())
            return (d_mm, p_mm, line.strip())
        except:
            return None
    cur_section = None
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith("[") and line.endswith("]"):
                sec = line[1:-1].strip()
                if sec == "Threads-in":
                    cur_section = "tin"
                elif sec == "Threads-mm":
                    cur_section = "tmm"
                else:
                    cur_section = None
                continue
            if cur_section == "tin":
                parsed = parse_thread_inch(line)
                if parsed:
                    threads_in.append(parsed)
            elif cur_section == "tmm":
                parsed = parse_thread_mm(line)
                if parsed:
                    threads_mm.append(parsed)
    threads_in.sort(key=lambda x: (x[0], x[1]))
    threads_mm.sort(key=lambda x: (x[0], x[1]))
    return (threads_in, threads_mm)

def mm_pitch_to_tpi(mm_pitch: float) -> float:
    return 25.4 / mm_pitch if mm_pitch > 0 else 0.0

def tpi_to_mm_pitch(tpi: float) -> float:
    return 25.4 / tpi if tpi > 0 else 0.0

def find_thread_in(diam_in, tpi_val, data_in, diam_tol=1e-5, pitch_tol=0.5):
    same_diam = [(d, t, s) for d, t, s in data_in if abs(d - diam_in) <= diam_tol]
    if same_diam:
        exact = [(d, t, s) for d, t, s in same_diam if abs(t - tpi_val) <= pitch_tol]
        return ("exact_both", exact) if exact else ("exact_diam_only", same_diam)
    smaller = next((item for item in reversed(data_in) if item[0] < diam_in), None)
    bigger = next((item for item in data_in if item[0] > diam_in), None)
    return ("no_diam", smaller, bigger)

def find_thread_mm(diam_mm, pitch_mm, data_mm, diam_tol=0.2, pitch_tol=0.2):
    same_diam = [(d, p, s) for d, p, s in data_mm if abs(d - diam_mm) <= diam_tol]
    if same_diam:
        exact = [(d, p, s) for d, p, s in same_diam if abs(p - pitch_mm) <= pitch_tol]
        return ("exact_both", exact) if exact else ("exact_diam_only", same_diam)
    smaller = next((item for item in reversed(data_mm) if item[0] < diam_mm), None)
    bigger = next((item for item in data_mm if item[0] > diam_mm), None)
    return ("no_diam", smaller, bigger)

##############################################################################
# MINI MODE IMPLEMENTATION
##############################################################################
mini_mode = False
mini_window = None
mini_input_var = None
mini_output_var = None
mini_unit_var = None
after_id = None

def update_mini_output(*args):
    global after_id
    if after_id:
        mini_window.after_cancel(after_id)
    after_id = mini_window.after(200, _do_mini_calc)

def _do_mini_calc():
    unit = mini_unit_var.get()
    text = mini_input_var.get().strip()
    if not text:
        mini_output_var.set("")
        return
    try:
        if unit == 'mm':
            val = float(text)
            if val <= 0: raise ValueError
            inch = mm_to_inch(val)
            frac = fraction_approx(inch)
            mini_output_var.set(f"{inch:.5f} in ≈ {frac}")
        elif unit == 'in':
            inch = parse_inch_str(text)
            if inch <= 0: raise ValueError
            mm = inch_to_mm(inch)
            mini_output_var.set(f"{mm:.3f} mm")
        elif unit == 'celsius':
            c = float(text)
            f = c * 9/5 + 32
            mini_output_var.set(f"{f:.2f} °F")
        elif unit == 'fahrenheit':
            f = float(text)
            c = (f - 32) * 5/9
            mini_output_var.set(f"{c:.2f} °C")
        elif unit == 'psi':
            psi = float(text)
            bar = psi * 0.0689476
            mini_output_var.set(f"{bar:.4f} Bar")
        elif unit == 'bar':
            bar = float(text)
            psi = bar * 14.5038
            mini_output_var.set(f"{psi:.2f} PSI")
    except Exception:
        mini_output_var.set("→ Invalid input")

def open_mini_mode():
    global mini_window, mini_input_var, mini_output_var, mini_unit_var, mini_mode, after_id
    if mini_window and mini_window.winfo_exists():
        mini_window.lift()
        return
    mini_mode = True
    mini_window = tk.Toplevel(root)
    mini_window.title(tr("mini_title"))
    mini_window.geometry("340x160")
    mini_window.configure(bg="#1e1e1e")
    mini_window.resizable(False, False)

    mini_input_var = tk.StringVar()
    mini_output_var = tk.StringVar()
    mini_unit_var = tk.StringVar(value='mm')

    # Unit selector
    frame_units = tk.Frame(mini_window, bg="#1e1e1e")
    frame_units.pack(pady=6)
    units = [("mm", "mm"), ("in", "in"), ("°C", "celsius"), ("°F", "fahrenheit"), ("PSI", "psi"), ("Bar", "bar")]
    for text, val in units:
        tk.Radiobutton(frame_units, text=text, variable=mini_unit_var, value=val,
                       bg="#1e1e1e", fg="white", selectcolor="#333", command=update_mini_output).pack(side=tk.LEFT, padx=2)

    # Input
    tk.Label(mini_window, text="Input:", bg="#1e1e1e", fg="white", font=("Arial", 9)).pack()
    entry = tk.Entry(mini_window, textvariable=mini_input_var, width=28, bg="#000", fg="white", insertbackground="white")
    entry.pack(pady=4)
    mini_input_var.trace_add("write", update_mini_output)

    # Output
    tk.Label(mini_window, text="Output:", bg="#1e1e1e", fg="white", font=("Arial", 9)).pack()
    tk.Label(mini_window, textvariable=mini_output_var, bg="#000", fg="#00ff88",
             font=("Courier", 10, "bold"), width=42, anchor="w", padx=5, pady=3).pack(pady=4)

    def on_mini_close():
        global mini_mode, mini_window
        mini_mode = False
        mini_window.destroy()
        mini_window = None
        switch_mode_btn.config(text=tr("switch_to_mini"))

    mini_window.protocol("WM_DELETE_WINDOW", on_mini_close)
    switch_mode_btn.config(text=tr("switch_to_pro"))

def toggle_mode():
    if mini_mode:
        if mini_window:
            mini_window.destroy()
        switch_mode_btn.config(text=tr("switch_to_mini"))
    else:
        open_mini_mode()

##############################################################################
# PRO MODE - MAIN APP LOGIC
##############################################################################
def msg_error(title_key: str, msg_key: str):
    messagebox.showwarning(tr(title_key), tr(msg_key))

def append_output(lines):
    text_result.config(state='normal')
    text_result.insert(tk.END, "\n".join(lines))
    text_result.insert(tk.END, "\n" + "-"*60 + "\n")
    text_result.config(state='disabled')
    text_result.yview(tk.END)

def clear_text():
    text_result.config(state='normal')
    text_result.delete("1.0", tk.END)
    text_result.config(state='disabled')

def switch_language():
    global current_lang
    current_lang = lang_var.get()
    root.title(tr("title_main"))
    rb_lang_en.config(text=tr("lang_en"))
    rb_lang_ua.config(text=tr("lang_ua"))
    rb_sub_mm.config(text=tr("unit_mm"))
    rb_sub_in.config(text=tr("unit_in"))
    lbl_input.config(text=tr("label_enter_dimension"))
    lbl_thread_diam.config(text=tr("label_thread_diameter"))
    lbl_thread_pitch.config(text=tr("label_thread_pitch"))
    btn_calc.config(text=tr("button_calculate"))
    btn_settings.config(text=tr("settings"))
    switch_mode_btn.config(text=tr("switch_to_mini") if not mini_mode else tr("switch_to_pro"))
    update_selected_mode()

def update_selected_mode(*args):
    mode_map = {
        'drill': tr("mode_drill"),
        'thread': tr("mode_thread"),
        'calc': tr("mode_calc"),
        'pipe': tr("mode_pipe"),
        'temperature': tr("temperature"),
        'pressure': tr("presure")
    }
    mode_name = mode_map.get(main_mode_var.get(), main_mode_var.get().capitalize())
    selected_mode_label.config(text=f"Mode: {mode_name}")

def update_fields():
    mode = main_mode_var.get()
    if mode == 'thread':
        lbl_input.config(text=tr("label_thread_diameter"))
        frame_thread.pack(padx=10, pady=5, anchor="w")
        entry_input.config(state="disabled")
    else:
        if mode == 'temperature':
            lbl_input.config(text=tr("label_enter_temperature"))
        elif mode == 'pressure':
            lbl_input.config(text=tr("label_enter_pressure"))
        else:
            lbl_input.config(text=tr("label_enter_dimension"))
        frame_thread.pack_forget()
        entry_input.config(state="normal")
    update_units()
    update_selected_mode()

def update_units():
    mode = main_mode_var.get()
    if mode in ['drill', 'thread', 'calc', 'pipe']:
        rb_sub_mm.config(state="normal"); rb_sub_in.config(state="normal")
        rb_sub_celsius.config(state="disabled"); rb_sub_fahrenheit.config(state="disabled")
        rb_sub_psi.config(state="disabled"); rb_sub_bar.config(state="disabled")
        if sub_mode_var.get() not in ["mm", "in"]:
            sub_mode_var.set("mm")
    elif mode == "temperature":
        rb_sub_mm.config(state="disabled"); rb_sub_in.config(state="disabled")
        rb_sub_celsius.config(state="normal"); rb_sub_fahrenheit.config(state="normal")
        rb_sub_psi.config(state="disabled"); rb_sub_bar.config(state="disabled")
        if sub_mode_var.get() not in ["celsius", "fahrenheit"]:
            sub_mode_var.set("celsius")
    elif mode == "pressure":
        rb_sub_mm.config(state="disabled"); rb_sub_in.config(state="disabled")
        rb_sub_celsius.config(state="disabled"); rb_sub_fahrenheit.config(state="disabled")
        rb_sub_psi.config(state="normal"); rb_sub_bar.config(state="normal")
        if sub_mode_var.get() not in ["psi", "bar"]:
            sub_mode_var.set("psi")

# Calculation functions (same logic as original)
def calc_drill():
    user_unit = sub_mode_var.get()
    user_text = entry_input.get().strip()
    if not user_text:
        msg_error("error_title", "error_no_value_drill"); return
    drills_in, drills_mm = parse_db_drills(DB_PATH)
    out = [tr("mode_drill_info")]
    if user_unit == 'mm':
        try:
            mm_val = float(user_text)
            if mm_val <= 0: raise ValueError
        except ValueError:
            msg_error("error_title", "error_invalid_mm"); return
        inch_val = mm_to_inch(mm_val)
        frac_str = fraction_approx(inch_val)
        out.extend([
            f"{tr('user_entered')}: {mm_val:.4f} mm",
            f"{tr('equivalent')}: {inch_val:.6f} in",
            f"{tr('approx_fraction')}: {frac_str}",
            f"--- {tr('searching_in')} [Drillsize-in] ---"
        ])
        if not drills_in:
            out.append(tr("section_missing"))
        else:
            result = find_exact_or_nearest(inch_val, drills_in)
            if result[0]:
                _, orig, db_in = result
                out.extend([tr("exact_match"), f"  {orig} (≈ {inch_to_mm(db_in):.4f} mm)"])
            else:
                _, low, high = result
                if low:
                    out.extend([f"{tr('nearest_smaller')}:", f"  {low[0]} (≈ {inch_to_mm(low[1]):.4f} mm)"])
                if high:
                    out.extend([f"{tr('nearest_larger')}:", f"  {high[0]} (≈ {inch_to_mm(high[1]):.4f} mm)"])
                if not low and not high:
                    out.append(tr("no_suitable"))
    else:
        try:
            inch_val = parse_inch_str(user_text)
            if inch_val <= 0: raise ValueError
        except ValueError:
            msg_error("error_title", "error_invalid_inch"); return
        mm_val = inch_to_mm(inch_val)
        out.extend([
            f"{tr('user_entered')}: {user_text} in (≈ {inch_val:.6f})",
            f"{tr('equivalent')}: {mm_val:.4f} mm",
            f"--- {tr('searching_in')} [Drillsize-mm] ---"
        ])
        if not drills_mm:
            out.append(tr("section_missing"))
        else:
            result = find_exact_or_nearest(mm_val, drills_mm)
            if result[0]:
                _, orig, db_mm = result
                out.extend([tr("exact_match"), f"  {orig} (≈ {mm_to_inch(db_mm):.6f} in)"])
            else:
                _, low, high = result
                if low:
                    out.extend([f"{tr('nearest_smaller')}:", f"  {low[0]} (≈ {mm_to_inch(low[1]):.6f} in)"])
                if high:
                    out.extend([f"{tr('nearest_larger')}:", f"  {high[0]} (≈ {mm_to_inch(high[1]):.6f} in)"])
                if not low and not high:
                    out.append(tr("no_suitable"))
    append_output(out)

def calc_pipe():
    user_unit = sub_mode_var.get()
    user_text = entry_input.get().strip()
    if not user_text:
        msg_error("error_title", "error_no_value_pipe"); return
    pipes_in, pipes_mm = parse_db_pipes(DB_PATH)
    out = [tr("mode_pipe_info")]
    if user_unit == 'mm':
        try:
            mm_val = float(user_text)
            if mm_val <= 0: raise ValueError
        except ValueError:
            msg_error("error_title", "error_invalid_mm"); return
        inch_val = mm_to_inch(mm_val)
        frac_str = fraction_approx(inch_val)
        out.extend([
            f"{tr('user_entered')}: {mm_val:.4f} mm",
            f"{tr('equivalent')}: {inch_val:.6f} in",
            f"{tr('approx_fraction')}: {frac_str}",
            f"--- {tr('searching_in_pipes')} [Pipes-in] ---"
        ])
        if not pipes_in:
            out.append(tr("section_missing"))
        else:
            result = find_exact_or_nearest(inch_val, pipes_in)
            if result[0]:
                _, orig, db_in = result
                out.extend([tr("exact_match"), f"  {orig} (≈ {inch_to_mm(db_in):.4f} mm)"])
            else:
                _, low, high = result
                if low:
                    out.extend([f"{tr('nearest_smaller')}:", f"  {low[0]} (≈ {inch_to_mm(low[1]):.4f} mm)"])
                if high:
                    out.extend([f"{tr('nearest_larger')}:", f"  {high[0]} (≈ {inch_to_mm(high[1]):.4f} mm)"])
                if not low and not high:
                    out.append(tr("no_suitable"))
    else:
        try:
            inch_val = parse_inch_str(user_text)
            if inch_val <= 0: raise ValueError
        except ValueError:
            msg_error("error_title", "error_invalid_inch"); return
        mm_val = inch_to_mm(inch_val)
        out.extend([
            f"{tr('user_entered')}: {user_text} in (≈ {inch_val:.6f})",
            f"{tr('equivalent')}: {mm_val:.4f} mm",
            f"--- Searching in [Pipes-mm] ---"
        ])
        if not pipes_mm:
            out.append(tr("section_missing"))
        else:
            result = find_exact_or_nearest(mm_val, pipes_mm)
            if result[0]:
                _, orig, db_mm = result
                out.extend([tr("exact_match"), f"  {orig} (≈ {mm_to_inch(db_mm):.6f} in)"])
            else:
                _, low, high = result
                if low:
                    out.extend([f"{tr('nearest_smaller')}:", f"  {low[0]} (≈ {mm_to_inch(low[1]):.6f} in)"])
                if high:
                    out.extend([f"{tr('nearest_larger')}:", f"  {high[0]} (≈ {mm_to_inch(high[1]):.6f} in)"])
                if not low and not high:
                    out.append(tr("no_suitable"))
    append_output(out)

def calc_calc():
    user_unit = sub_mode_var.get()
    user_text = entry_input.get().strip()
    if not user_text:
        msg_error("error_title", "error_no_value_calc"); return
    out = [tr("mode_calc_info")]
    if user_unit == 'mm':
        try:
            mm_val = float(user_text)
            if mm_val <= 0: raise ValueError
        except ValueError:
            msg_error("error_title", "error_invalid_mm"); return
        inch_val = mm_to_inch(mm_val)
        frac_str = fraction_approx(inch_val)
        frac_in = float(Fraction(frac_str))
        frac_mm = inch_to_mm(frac_in)
        out.extend([
            f"{tr('user_entered')}: {mm_val:.4f} mm",
            f"{tr('equivalent')}: {inch_val:.6f} in",
            f"{tr('approx_fraction')}: {frac_str} = {frac_mm:.4f} mm",
            f"--- {tr('db_not_used')} ---"
        ])
    else:
        try:
            inch_val = parse_inch_str(user_text)
            if inch_val <= 0: raise ValueError
        except ValueError:
            msg_error("error_title", "error_invalid_inch"); return
        mm_val = inch_to_mm(inch_val)
        frac_str = fraction_approx(inch_val)
        frac_in = float(Fraction(frac_str))
        frac_mm = inch_to_mm(frac_in)
        out.extend([
            f"{tr('user_entered')}: {user_text} in (≈ {inch_val:.6f})",
            f"{tr('equivalent')}: {mm_val:.4f} mm",
            f"{tr('approx_fraction')}: {frac_str} = {frac_mm:.4f} mm",
            f"--- {tr('db_not_used')} ---"
        ])
    append_output(out)

def calc_thread():
    d_str = entry_thread_diam.get().strip()
    p_str = entry_thread_pitch.get().strip()
    if not d_str or not p_str:
        msg_error("error_title", "error_no_value_thread"); return
    user_unit = sub_mode_var.get()
    threads_in, threads_mm = parse_db_threads(DB_PATH)
    out = [tr("mode_thread_info")]
    if user_unit == 'mm':
        try:
            diam_mm = float(d_str); pitch_mm = float(p_str)
            if diam_mm <= 0 or pitch_mm <= 0: raise ValueError
        except ValueError:
            msg_error("error_title", "error_invalid_thread"); return
        diam_in = mm_to_inch(diam_mm)
        tpi_val = mm_pitch_to_tpi(pitch_mm)
        out.extend([
            f"{tr('user_entered')} (mm): diam={diam_mm:.3f}, pitch={pitch_mm:.3f}",
            f"{tr('equivalent')}: diam={diam_in:.4f} in, TPI={tpi_val:.2f}",
            f"--- {tr('searching_in')} [Threads-in] ---"
        ])
        if not threads_in:
            out.append(tr("section_missing"))
        else:
            res = find_thread_in(diam_in, tpi_val, threads_in)
            if res[0] == "exact_both":
                out.append(tr("exact_diam_tpi_found"))
                for d, t, s in res[1]:
                    out.append(f"  {s} (≈ {inch_to_mm(d):.3f} mm / {tpi_to_mm_pitch(t):.3f} mm)")
            elif res[0] == "exact_diam_only":
                out.append(tr("exact_diam_found_pitch_not"))
                for d, t, s in res[1]:
                    out.append(f"  {s} (≈ {inch_to_mm(d):.3f} mm / {tpi_to_mm_pitch(t):.3f} mm)")
            else:
                out.append(tr("no_exact_diam"))
                if res[1]:
                    d, t, s = res[1]
                    out.append(f"  {tr('smaller_word')}: {s} (≈ {inch_to_mm(d):.3f} mm / {tpi_to_mm_pitch(t):.3f} mm)")
                if res[2]:
                    d, t, s = res[2]
                    out.append(f"  {tr('larger_word')}: {s} (≈ {inch_to_mm(d):.3f} mm / {tpi_to_mm_pitch(t):.3f} mm)")
    else:
        try:
            diam_in = parse_inch_str(d_str); tpi_val = float(p_str)
            if diam_in <= 0 or tpi_val <= 0: raise ValueError
        except ValueError:
            msg_error("error_title", "error_invalid_thread"); return
        diam_mm = inch_to_mm(diam_in)
        pitch_mm = tpi_to_mm_pitch(tpi_val)
        out.extend([
            f"{tr('user_entered')} (in): diam={diam_in:.4f}, TPI={tpi_val:.2f}",
            f"{tr('equivalent')}: diam={diam_mm:.3f} mm, pitch={pitch_mm:.3f} mm",
            f"--- {tr('searching_in')} [Threads-mm] ---"
        ])
        if not threads_mm:
            out.append(tr("section_missing"))
        else:
            res = find_thread_mm(diam_mm, pitch_mm, threads_mm)
            if res[0] == "exact_both":
                out.append(tr("exact_diam_tpi_found"))
                for d, p, s in res[1]:
                    out.append(f"  {s} (≈ {mm_to_inch(d):.4f} in / {mm_pitch_to_tpi(p):.2f} TPI)")
            elif res[0] == "exact_diam_only":
                out.append(tr("exact_diam_found_pitch_not"))
                for d, p, s in res[1]:
                    out.append(f"  {s} (≈ {mm_to_inch(d):.4f} in / {mm_pitch_to_tpi(p):.2f} TPI)")
            else:
                out.append(tr("no_exact_diam"))
                if res[1]:
                    d, p, s = res[1]
                    out.append(f"  {tr('smaller_word')}: {s} (≈ {mm_to_inch(d):.4f} in / {mm_pitch_to_tpi(p):.2f} TPI)")
                if res[2]:
                    d, p, s = res[2]
                    out.append(f"  {tr('larger_word')}: {s} (≈ {mm_to_inch(d):.4f} in / {mm_pitch_to_tpi(p):.2f} TPI)")
    append_output(out)

def calc_temperature():
    user_text = entry_input.get().strip()
    if not user_text:
        msg_error("error_title", "error_no_value_temp"); return
    try:
        temp_val = float(user_text)
    except ValueError:
        msg_error("error_title", "error_invalid_temp"); return
    out = [tr("mode_temperature_info")]
    if sub_mode_var.get() == 'celsius':
        converted = temp_val * 9/5 + 32
        out.extend([f"{tr('user_entered')}: {temp_val:.2f} °C", f"{tr('equivalent')}: {converted:.2f} °F"])
    else:
        converted = (temp_val - 32) * 5/9
        out.extend([f"{tr('user_entered')}: {temp_val:.2f} °F", f"{tr('equivalent')}: {converted:.2f} °C"])
    append_output(out)

def calc_pressure():
    user_text = entry_input.get().strip()
    if not user_text:
        msg_error("error_title", "error_no_value_pressure"); return
    try:
        pressure_val = float(user_text)
    except ValueError:
        msg_error("error_title", "error_invalid_pressure"); return
    out = [tr("mode_pressure_info")]
    if sub_mode_var.get() == 'psi':
        converted = pressure_val * 0.0689476
        out.extend([f"{tr('user_entered')}: {pressure_val:.2f} PSI", f"{tr('equivalent')}: {converted:.4f} Bar"])
    else:
        converted = pressure_val * 14.5038
        out.extend([f"{tr('user_entered')}: {pressure_val:.4f} Bar", f"{tr('equivalent')}: {converted:.2f} PSI"])
    append_output(out)

def on_calculate():
    mode = main_mode_var.get()
    if mode == 'drill': calc_drill()
    elif mode == 'calc': calc_calc()
    elif mode == 'pipe': calc_pipe()
    elif mode == 'temperature': calc_temperature()
    elif mode == 'pressure': calc_pressure()
    else: calc_thread()

##############################################################################
# SETTINGS WINDOW
##############################################################################
settings_win = None

def on_settings_close():
    global settings_win
    if settings_win:
        settings_win.destroy()
        settings_win = None

def apply_mode():
    global main_mode_var
    selected_mode = mode_var.get()
    main_mode_var.set(selected_mode)
    update_fields()
    on_settings_close()

def open_settings_window():
    global settings_win, mode_var
    if settings_win and settings_win.winfo_exists():
        settings_win.lift()
        return
    settings_win = tk.Toplevel(root)
    settings_win.title(tr("settings"))
    settings_win.geometry("300x260")
    settings_win.resizable(False, False)
    settings_win.protocol("WM_DELETE_WINDOW", on_settings_close)

    current_page = tk.IntVar(value=0)
    frame_sizes = tk.Frame(settings_win)
    frame_temperature = tk.Frame(settings_win)
    frame_pressure = tk.Frame(settings_win)
    frames = [frame_sizes, frame_temperature, frame_pressure]

    lbl_category = tk.Label(settings_win, text=tr("sizes"), font=("Arial", 12, "bold"))
    lbl_category.pack(pady=8)

    def update_category_label(*args):
        page_titles = [tr("sizes"), tr("temperature"), tr("presure")]
        lbl_category.config(text=page_titles[current_page.get()])
    current_page.trace_add("write", update_category_label)

    mode_var = tk.StringVar(value=main_mode_var.get())

    modes_sizes = [
        (tr("mode_drill"), "drill"),
        (tr("mode_thread"), "thread"),
        (tr("mode_calc"), "calc"),
        (tr("mode_pipe"), "pipe")
    ]
    for text, val in modes_sizes:
        tk.Radiobutton(frame_sizes, text=text, variable=mode_var, value=val).pack(anchor="w", padx=20, pady=2)

    tk.Radiobutton(frame_temperature, text=tr("temperature"), variable=mode_var, value='temperature').pack(anchor="w", padx=20, pady=2)
    tk.Radiobutton(frame_pressure, text=tr("presure"), variable=mode_var, value='pressure').pack(anchor="w", padx=20, pady=2)

    def change_page(direction):
        new_page = current_page.get() + direction
        if 0 <= new_page < len(frames):
            current_page.set(new_page)
            for f in frames:
                f.pack_forget()
            frames[new_page].pack(fill="both", expand=True, padx=10, pady=5)

    nav_frame = tk.Frame(settings_win)
    nav_frame.pack(side="bottom", pady=10)
    tk.Button(nav_frame, text="←", width=3, command=lambda: change_page(-1)).pack(side="left", padx=5)
    tk.Button(nav_frame, text=tr("apply"), width=8, command=apply_mode).pack(side="left", padx=10)
    tk.Button(nav_frame, text="→", width=3, command=lambda: change_page(1)).pack(side="left", padx=5)

    frame_sizes.pack(fill="both", expand=True, padx=10, pady=5)

##############################################################################
# MAIN UI SETUP
##############################################################################
root = tk.Tk()
lang_var = tk.StringVar(value='en')
current_lang = 'en'
DB_PATH = os.path.expanduser("~/Desktop/Drillsize.txt")
main_mode_var = tk.StringVar(value='drill')
sub_mode_var = tk.StringVar(value='mm')

root.title(tr("title_main"))
root.geometry("720x600")
root.configure(bg="#1e1e1e")

# Language selector
frame_lang = tk.Frame(root, bg="#1e1e1e")
frame_lang.pack(pady=5, padx=10, anchor='w')
rb_lang_en = tk.Radiobutton(frame_lang, text=tr("lang_en"), variable=lang_var, value='en',
                            command=switch_language, bg="#1e1e1e", fg="white", selectcolor="#333")
rb_lang_ua = tk.Radiobutton(frame_lang, text=tr("lang_ua"), variable=lang_var, value='ua',
                            command=switch_language, bg="#1e1e1e", fg="white", selectcolor="#333")
rb_lang_en.pack(side=tk.LEFT, padx=5)
rb_lang_ua.pack(side=tk.LEFT, padx=5)

# Mode switch button
switch_mode_btn = tk.Button(root, text=tr("switch_to_mini"), command=toggle_mode,
                            bg="#333", fg="black", activebackground="#555", activeforeground="white")
switch_mode_btn.pack(pady=3)

# Mode indicator
selected_mode_label = tk.Label(root, text="Mode: Drill", bg="#2a2a2a", fg="green", font=("Arial", 10, "bold"))
selected_mode_label.pack(pady=(0, 5))

# Unit selector
frame_sub_mode = tk.Frame(root, bg="#1e1e1e")
frame_sub_mode.pack(pady=5, padx=10, anchor='w')
rb_sub_mm = tk.Radiobutton(frame_sub_mode, text=tr("unit_mm"), variable=sub_mode_var, value='mm',
                           bg="#1e1e1e", fg="white", selectcolor="#333")
rb_sub_in = tk.Radiobutton(frame_sub_mode, text=tr("unit_in"), variable=sub_mode_var, value='in',
                           bg="#1e1e1e", fg="white", selectcolor="#333")
rb_sub_celsius = tk.Radiobutton(frame_sub_mode, text="°C", variable=sub_mode_var, value='celsius',
                                bg="#1e1e1e", fg="white", selectcolor="#333")
rb_sub_fahrenheit = tk.Radiobutton(frame_sub_mode, text="°F", variable=sub_mode_var, value='fahrenheit',
                                   bg="#1e1e1e", fg="white", selectcolor="#333")
rb_sub_psi = tk.Radiobutton(frame_sub_mode, text="PSI", variable=sub_mode_var, value='psi',
                            bg="#1e1e1e", fg="white", selectcolor="#333")
rb_sub_bar = tk.Radiobutton(frame_sub_mode, text="Bar", variable=sub_mode_var, value='bar',
                            bg="#1e1e1e", fg="white", selectcolor="#333")
rb_sub_mm.pack(side=tk.LEFT, padx=5)
rb_sub_in.pack(side=tk.LEFT, padx=5)
rb_sub_celsius.pack(side=tk.LEFT, padx=5)
rb_sub_fahrenheit.pack(side=tk.LEFT, padx=5)
rb_sub_psi.pack(side=tk.LEFT, padx=5)
rb_sub_bar.pack(side=tk.LEFT, padx=5)

# Input fields
frame_single_input = tk.Frame(root, bg="#1e1e1e")
frame_single_input.pack(pady=5, padx=10, anchor='w')
lbl_input = tk.Label(frame_single_input, text=tr("label_enter_dimension"), bg="#1e1e1e", fg="white")
lbl_input.pack(side=tk.LEFT, padx=5)
entry_input = tk.Entry(frame_single_input, width=15, bg="#000", fg="white", insertbackground="white")
entry_input.pack(side=tk.LEFT, padx=5)

frame_thread = tk.Frame(root, bg="#1e1e1e")
lbl_thread_diam = tk.Label(frame_thread, text=tr("label_thread_diameter"), bg="#1e1e1e", fg="white")
lbl_thread_diam.grid(row=0, column=0, padx=5, pady=2, sticky='w')
entry_thread_diam = tk.Entry(frame_thread, width=12, bg="#000", fg="white", insertbackground="white")
entry_thread_diam.grid(row=0, column=1, padx=5, pady=2)
lbl_thread_pitch = tk.Label(frame_thread, text=tr("label_thread_pitch"), bg="#1e1e1e", fg="white")
lbl_thread_pitch.grid(row=1, column=0, padx=5, pady=2, sticky='w')
entry_thread_pitch = tk.Entry(frame_thread, width=12, bg="#000", fg="white", insertbackground="white")
entry_thread_pitch.grid(row=1, column=1, padx=5, pady=2)

# Buttons
frame_buttons = tk.Frame(root, bg="#000000")
frame_buttons.pack(pady=10)
btn_clear = tk.Button(frame_buttons, text="🗑 Clear", width=8, command=clear_text,
                      bg="#215", fg="black", activebackground="#999")
btn_clear.pack(side=tk.LEFT, padx=5)
btn_calc = tk.Button(frame_buttons, text=tr("button_calculate"), command=on_calculate,
                     bg="#333", fg="black", activebackground="#555", width=12)
btn_calc.pack(side=tk.LEFT, padx=10)
btn_settings = tk.Button(frame_buttons, text=tr("settings"), command=open_settings_window,
                         bg="#333", fg="black", activebackground="#555", width=12)
btn_settings.pack(side=tk.RIGHT, padx=5)
# Output
text_result = tk.Text(root, width=90, height=20, state='disabled', bg="#000", fg="#00ff88",
                      insertbackground="white", selectbackground="#3498db", selectforeground="white")
text_result.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

# Bindings
lang_var.trace_add('write', switch_language)
main_mode_var.trace_add('write', update_fields)
sub_mode_var.trace_add('write', lambda *a: None)

# Init
switch_language()
update_fields()
update_selected_mode()

root.mainloop()

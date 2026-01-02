import tkinter as tk
from tkinter import ttk
from main import run_gui

def type_text(label, text, delay=15):
    label.config(text="")
    index = 0

    def write():
        nonlocal index
        if index < len(text):
            label.config(text=label.cget("text") + text[index])
            index += 1
            label.after(delay, write)

    write()


app = tk.Tk()
app.title("Weather Voice AI")
app.geometry("460x380")
app.configure(bg="#e9eef3")
app.resizable(False, False)


def on_close():
    try:
        spinner.stop()   # stop loader if running
    except:
        pass
    app.destroy()       # close the GUI completely

# Card container
card = tk.Frame(app, bg="white", bd=0)
card.place(relx=0.5, rely=0.5, anchor="center", width=400, height=320)

# Title
tk.Label(
    card,
    text="🌦 Weather Voice AI",
    font=("Segoe UI", 18, "bold"),
    bg="white"
).pack(pady=10)

tk.Label(
    card,
    text="Enter City Name",
    font=("Segoe UI", 11),
    bg="white"
).pack()

city_entry = tk.Entry(
    card,
    font=("Segoe UI", 12),
    justify="center"
)
city_entry.pack(pady=6)

city_entry.bind("<Return>", lambda event: on_click())


#AUTO - FOCUS ON ENTER CITY BLOCK
app.after(100, city_entry.focus_force)

# Result box
result_label = tk.Label(
    card,
    text="",
    font=("Segoe UI", 10),
    bg="white",
    justify="left",
    wraplength=360
)
result_label.pack(pady=10)

# Loading spinner
spinner = ttk.Progressbar(
    card,
    mode="indeterminate",
    length=200
)

def on_click():
    city = city_entry.get().strip()
    if not city:
        result_label.config(text="⚠ Please enter a city name.", fg="black")
        return

    # UI loading
    result_label.config(text="Fetching weather...", fg="black")
    spinner.pack(pady=5)
    spinner.start(10)
    app.update()

    # Get weather
    report = run_gui(city)


    # Stop spinner
    spinner.stop()
    spinner.pack_forget()

    # -------- Temperature Color Coding --------
    temp = None
    for line in report.splitlines():
        if "Temperature" in line:
            try:
                temp = float(line.split()[1])
            except:
                temp = None
            break

    if temp is not None:
        if temp < 15:
            color = "#1e90ff"   # Cold → Blue
        elif temp < 30:
            color = "#2e8b57"   # Normal → Green
        else:
            color = "#dc143c"   # Hot → Red
    else:
        color = "black"

    # Display result
    result_label.config(text=report, fg=color)

tk.Button(
    card,
    text="Get Weather",
    font=("Segoe UI", 11, "bold"),
    bg="#4a90e2",
    fg="white",
    activebackground="#357abd",
    width=16,
    command=on_click
).pack(pady=10)

app.mainloop()

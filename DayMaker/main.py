import customtkinter as ctk
import sqlite3
from datetime import date
import os


# ---------------- DATABASE ----------------

DB_PATH = os.path.abspath("MyDay.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS daymaker (
    Name TEXT,
    Task TEXT,
    Weight INTEGER,
    Status BOOLEAN,
    Date DATE,
    Msg TEXT
)
""")

conn.commit()


# ---------------- USER ----------------

class user:
    pass


U = user()
U.date = date.today()
U.name = ""


# ---------------- MAIN WINDOW ----------------

DayMaker = ctk.CTk()

DayMaker.title("DayMaker")
DayMaker.geometry("900x700")
DayMaker.resizable(False, False)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ---------------- MAIN FRAME ----------------

main_frame = ctk.CTkFrame(
    DayMaker,
    width=700,
    height=550,
    corner_radius=25
)

main_frame.place(relx=0.5, rely=0.5, anchor="center")


title = ctk.CTkLabel(
    main_frame,
    text="DayMaker",
    font=ctk.CTkFont(size=42, weight="bold")
)

title.place(relx=0.5, y=70, anchor="center")


subtitle = ctk.CTkLabel(
    main_frame,
    text="Make today count.",
    font=ctk.CTkFont(size=18)
)

subtitle.place(relx=0.5, y=125, anchor="center")


# ---------------- CLEAR SCREEN ----------------

def clear_screen():
    for widget in main_frame.winfo_children():
        widget.destroy()


# ---------------- START ----------------

def Start():

    clear_screen()

    title = ctk.CTkLabel(
        main_frame,
        text="Welcome to DayMaker",
        font=ctk.CTkFont(size=32, weight="bold")
    )

    title.place(relx=0.5, y=80, anchor="center")

    subtitle = ctk.CTkLabel(
        main_frame,
        text="What would you like to do?",
        font=ctk.CTkFont(size=17)
    )

    subtitle.place(relx=0.5, y=130, anchor="center")


    create = ctk.CTkButton(
        main_frame,
        text="Create New Account",
        width=240,
        height=55,
        corner_radius=12,
        font=ctk.CTkFont(size=16, weight="bold"),
        command=Create
    )

    create.place(relx=0.32, y=260, anchor="center")


    use = ctk.CTkButton(
        main_frame,
        text="Use Existing Account",
        width=240,
        height=55,
        corner_radius=12,
        font=ctk.CTkFont(size=16, weight="bold"),
        command=Use
    )

    use.place(relx=0.68, y=260, anchor="center")


# ---------------- CREATE ACCOUNT ----------------

def Create():

    clear_screen()

    title = ctk.CTkLabel(
        main_frame,
        text="Create New Account",
        font=ctk.CTkFont(size=30, weight="bold")
    )

    title.place(relx=0.5, y=70, anchor="center")


    name = ctk.CTkEntry(
        main_frame,
        width=350,
        height=50,
        corner_radius=10,
        placeholder_text="Enter your username"
    )

    name.place(relx=0.5, y=180, anchor="center")


    message = ctk.CTkLabel(
        main_frame,
        text="",
        font=ctk.CTkFont(size=15)
    )

    message.place(relx=0.5, y=250, anchor="center")


    def submit():

        username = name.get().strip()

        if username == "":
            message.configure(text="Please enter a username.")
            return


        cursor.execute(
            "SELECT 1 FROM daymaker WHERE Name = ? LIMIT 1",
            (username,)
        )

        result = cursor.fetchone()


        if result:

            message.configure(
                text="Username already exists. Try another one."
            )

        else:

            U.name = username

            message.configure(
                text=f"Account created for {U.name}!"
            )

            DayScreen()


    button = ctk.CTkButton(
        main_frame,
        text="Create Account",
        width=200,
        height=50,
        corner_radius=10,
        command=submit
    )

    button.place(relx=0.5, y=320, anchor="center")


    back = ctk.CTkButton(
        main_frame,
        text="Back",
        width=120,
        height=40,
        corner_radius=10,
        fg_color="transparent",
        border_width=1,
        command=Start
    )

    back.place(relx=0.5, y=390, anchor="center")


# ---------------- EXISTING ACCOUNT ----------------

def Use():

    clear_screen()

    title = ctk.CTkLabel(
        main_frame,
        text="Welcome Back",
        font=ctk.CTkFont(size=30, weight="bold")
    )

    title.place(relx=0.5, y=70, anchor="center")


    name = ctk.CTkEntry(
        main_frame,
        width=350,
        height=50,
        corner_radius=10,
        placeholder_text="Enter your username"
    )

    name.place(relx=0.5, y=180, anchor="center")


    message = ctk.CTkLabel(
        main_frame,
        text="",
        font=ctk.CTkFont(size=15)
    )

    message.place(relx=0.5, y=250, anchor="center")


    def submit():

        username = name.get().strip()

        if username == "":
            message.configure(text="Please enter your username.")
            return


        cursor.execute(
            "SELECT 1 FROM daymaker WHERE Name = ? LIMIT 1",
            (username,)
        )

        result = cursor.fetchone()


        if result:

            U.name = username
            DayScreen()

        else:

            message.configure(
                text="Account not found. Please check your username."
            )


    button = ctk.CTkButton(
        main_frame,
        text="Login",
        width=200,
        height=50,
        corner_radius=10,
        command=submit
    )

    button.place(relx=0.5, y=320, anchor="center")


    back = ctk.CTkButton(
        main_frame,
        text="Back",
        width=120,
        height=40,
        corner_radius=10,
        fg_color="transparent",
        border_width=1,
        command=Start
    )

    back.place(relx=0.5, y=390, anchor="center")


# ---------------- DAY SCREEN ----------------

def DayScreen():

    clear_screen()

    title = ctk.CTkLabel(
        main_frame,
        text=f"Hello, {U.name}! ",
        font=ctk.CTkFont(size=30, weight="bold")
    )

    title.place(relx=0.5, y=50, anchor="center")

    today = ctk.CTkLabel(
        main_frame,
        text=f"Today: {U.date}",
        font=ctk.CTkFont(size=15)
    )

    today.place(relx=0.5, y=90, anchor="center")


    # ---------- ADD TASK ----------

    task = ctk.CTkEntry(
        main_frame,
        width=260,
        height=45,
        placeholder_text="Task name"
    )

    task.place(x=80, y=150)


    weight = ctk.CTkEntry(
        main_frame,
        width=150,
        height=45,
        placeholder_text="Weight"
    )

    weight.place(x=360, y=150)


    status = ctk.CTkLabel(
        main_frame,
        text="",
        font=ctk.CTkFont(size=14)
    )

    status.place(x=530, y=170)


    def Add():

        task_name = task.get().strip()
        weight_value = weight.get().strip()


        if task_name == "" or weight_value == "":
            status.configure(text="Enter task and weight.")
            return


        try:
            weight_value = int(weight_value)

        except ValueError:
            status.configure(text="Weight must be a number.")
            return


        if weight_value <= 0:
            status.configure(text="Weight must be positive.")
            return


        cursor.execute("""
            INSERT INTO daymaker
            (Name, Task, Weight, Status, Date, Msg)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            U.name,
            task_name,
            weight_value,
            False,
            U.date,
            None
        ))

        conn.commit()

        task.delete(0, "end")
        weight.delete(0, "end")

        status.configure(text="Task added successfully!")

        show_tasks()


    add = ctk.CTkButton(
        main_frame,
        text="Add Task",
        width=130,
        height=45,
        command=Add
    )

    add.place(x=80, y=210)


    # ---------- TASK LIST ----------

    task_list = ctk.CTkScrollableFrame(
        main_frame,
        width=600,
        height=230,
        corner_radius=12
    )

    task_list.place(x=50, y=270)


    def show_tasks():

        for widget in task_list.winfo_children():
            widget.destroy()


        cursor.execute("""
            SELECT rowid, Task, Weight, Status
            FROM daymaker
            WHERE Name = ? AND Date = ?
        """, (U.name, U.date))

        rows = cursor.fetchall()


        for row_id, task_name, weight_value, task_status in rows:

            task_frame = ctk.CTkFrame(
                task_list,
                width=570,
                height=55
            )

            task_frame.pack(pady=5, padx=5, fill="x")


            text = f"{task_name}    |    Weight: {weight_value}    |    {'✓ Done' if task_status else '○ Pending'}"

            label = ctk.CTkLabel(
                task_frame,
                text=text,
                font=ctk.CTkFont(size=14)
            )

            label.pack(side="left", padx=15)


            def update_task(row_id=row_id):

                cursor.execute("""
                    UPDATE daymaker
                    SET Status = ?
                    WHERE rowid = ?
                """, (True, row_id))

                conn.commit()

                show_tasks()


            done = ctk.CTkButton(
                task_frame,
                text="Done",
                width=70,
                height=35,
                command=update_task
            )

            done.pack(side="right", padx=10)

    # ---------- Progress report ----------

    progress_label = ctk.CTkLabel(
        main_frame,
        text="Today's Progress: 0%",
        font=ctk.CTkFont(size=20, weight="bold")
    )

    progress_label.place(x=80, y=120)
    


    # ---------- COMMIT DAY ----------

    msg_entry = ctk.CTkEntry(
        main_frame,
        width=400,
        height=45,
        placeholder_text="Message for Golden / Difficult Day (optional)"
    )

    msg_entry.place(x=80, y=520)


    def Commit():

        message = msg_entry.get().strip()

        # cursor.execute("""
        #     SELECT SUM(Weight)
        #     FROM daymaker
        #     WHERE Name = ? AND Date = ? 
        # """, (U.name, U.date))

        # total_weight = cursor.fetchone()[0] or 0

        cursor.execute("""
            SELECT
                COALESCE(SUM(Weight), 0),
                COALESCE(SUM(CASE WHEN Status = 1 THEN Weight ELSE 0 END), 0)
            FROM daymaker
            WHERE Name = ? AND Date = ?
        """, (U.name, U.date))

        total_weight, completed_weight = cursor.fetchone()

        if total_weight > 0:
            percentage = (completed_weight / total_weight) * 100
        else:
         percentage = 0

        print("Total Weight:", total_weight)
        print("Completed Weight:", completed_weight)
        print("Percentage:", percentage)

        progress_label.configure(
            text=f"Today's Progress: {percentage:.0f}%"
        )

        if message != "":
            cursor.execute("""
                UPDATE daymaker
                SET Msg = ?
                WHERE Name = ? AND Date = ?
            """, (message, U.name, U.date))

            conn.commit()

        msg_entry.delete(0, "end")

        # cursor.execute("""
        #     SELECT SUM(Weight)
        #     FROM daymaker
        #     WHERE Name = ? AND Date = ? 
        # """, (U.name, U.date))

        # completed_weight = cursor.fetchone()[0]
        # print(completed_weight) 

        # if total_weight > 0:
        #     percentage = (completed_weight / total_weight) * 100
        # else:
        #     percentage = 0

        # progress_label.configure(
        #     text=f"Today's Progress: {percentage:.0f}%"
        # )

        # if message != "":
        #     cursor.execute("""
        #         UPDATE daymaker
        #         SET Msg = ?
        #         WHERE Name = ? AND Date = ?
        #     """, (message, U.name, U.date))

        #     conn.commit()

        # msg_entry.delete(0, "end")
        
        # completed_tasks = cursor.fetchall()

        # percentage = sum(row[0] for row in completed_tasks)

        # progress_label.configure(
        #     text=f"Today's Progress: {percentage}%"
        # )

        # if message != "":
        #     cursor.execute("""
        #         UPDATE daymaker
        #         SET Msg = ?
        #         WHERE Name = ? AND Date = ?
        #     """, (message, U.name, U.date))

        #     conn.commit()

        # msg_entry.delete(0, "end")



    commit = ctk.CTkButton(
        main_frame,
        text="Commit Day",
        width=150,
        height=45,
        command=Commit
    )

    commit.place(x=500, y=520)


    logout = ctk.CTkButton(
        main_frame,
        text="Logout",
        width=100,
        height=35,
        fg_color="transparent",
        border_width=1,
        command=Start
    )

    logout.place(x=580, y=40)


    show_tasks()


# ---------------- START BUTTON ----------------

start = ctk.CTkButton(
    main_frame,
    text="Let's Start",
    width=250,
    height=60,
    corner_radius=15,
    font=ctk.CTkFont(size=20, weight="bold"),
    command=Start
)

start.place(relx=0.5, y=350, anchor="center")


# ---------------- CLOSE DATABASE ----------------

def close_app():

    conn.close()
    DayMaker.destroy()


DayMaker.protocol("WM_DELETE_WINDOW", close_app)

DayMaker.mainloop()       

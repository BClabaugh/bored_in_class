import tkinter as tk
import math

class EvadingButtonApp:
    def __init__(self, master):
        self.master = master
        master.title("troll")
        master.geometry("1000x600")
        master.resizable(False, False) 
        self.canvas = tk.Canvas(master)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.button = tk.Button(
            self.canvas,
            text="Open",
            command=self.on_button_click,
            fg="Black",
            activeforeground="white",
            bd=5,
            cursor="hand2" 
        )
        self.button_x = 300
        self.button_y = 200
        self.button_width = 120
        self.button_height = 50
        self.button_id = self.canvas.create_window(
            self.button_x, self.button_y,
            window=self.button,
            width=self.button_width,
            height=self.button_height
        )
        self.evasion_radius = 100
        self.canvas.bind("<Motion>", self.on_mouse_move)
        self.button.bind("<Button-1>", self.on_button_click)


    def on_mouse_move(self, event):
        mouse_x, mouse_y = event.x, event.y
        current_button_coords = self.canvas.coords(self.button_id)
        button_center_x, button_center_y = current_button_coords[0], current_button_coords[1]
        distance = math.hypot(mouse_x - button_center_x, mouse_y - button_center_y)
        if distance < self.evasion_radius:
            if distance == 0:
                dx = 1 
                dy = 1 
            else:
                dx = (button_center_x - mouse_x) / distance
                dy = (button_center_y - mouse_y) / distance
            move_amount = self.evasion_radius - distance + 10
            new_x = button_center_x + dx * move_amount
            new_y = button_center_y + dy * move_amount
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()
            half_button_width = self.button_width / 2
            half_button_height = self.button_height / 2
            if new_x - half_button_width < 0:
                new_x = half_button_width
            elif new_x + half_button_width > canvas_width:
                new_x = canvas_width - half_button_width
            if new_y - half_button_height < 0:
                new_y = half_button_height
            elif new_y + half_button_height > canvas_height:
                new_y = canvas_height - half_button_height
            self.canvas.coords(self.button_id, new_x, new_y)

    def on_button_click(self, event=None):
        self.message_label.config(text="ope")

        self.button.config(state=tk.DISABLED)
        self.canvas.unbind("<Motion>") # Stop evasion

if __name__ == "__main__":
    root = tk.Tk()
    app = EvadingButtonApp(root)
    root.mainloop()

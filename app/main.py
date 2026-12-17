import tkinter as tk
from tkinter import ttk

APP_WIDTH = 390
APP_HEIGHT = 844

# Color palette
BG_COLOR = "#FAFAFA"
SURFACE_COLOR = "#FFFFFF"
PRIMARY_COLOR = "#E63946"   # Warm food-app red
TEXT_DARK = "#1D1D1F"
TEXT_MUTED = "#6E6E73"
NAV_BG = "#FFFFFF"


class LastMealsApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Last Meals")
        self.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
        self.resizable(False, False)
        self.configure(bg=BG_COLOR)

        # Header / App Bar
        self.header = tk.Frame(self, bg=SURFACE_COLOR, height=56)
        self.header.pack(fill="x", side="top")
        self.header.pack_propagate(False)

        self.header_label = tk.Label(
            self.header,
            text="Last Meals",
            font=("Helvetica", 16, "bold"),
            fg=PRIMARY_COLOR,
            bg=SURFACE_COLOR,
        )
        self.header_label.pack(side="left", padx=16)

        # Main Screen Container
        self.container = tk.Frame(self, bg=BG_COLOR)
        self.container.pack(fill="both", expand=True)

        # Initialize screens (frames)
        self.screens = {}
        for ScreenClass in (FeedScreen, GroceryListScreen, SubmitRecipeScreen):
            screen_name = ScreenClass.__name__
            frame = ScreenClass(parent=self.container, controller=self)
            self.screens[screen_name] = frame
            frame.place(relwidth=1, relheight=1)

        # Bottom Navigation Bar
        self.nav_bar = tk.Frame(self, bg=NAV_BG, height=64, relief="raised", bd=1)
        self.nav_bar.pack(fill="x", side="bottom")
        self.nav_bar.pack_propagate(False)

        self._add_nav_button("Feed", "FeedScreen")
        self._add_nav_button("Grocery", "GroceryListScreen")
        self._add_nav_button("Post", "SubmitRecipeScreen")

        # Show default screen
        self.show_screen("FeedScreen")

    def _add_nav_button(self, label, target_screen):
        btn = tk.Button(
            self.nav_bar,
            text=label,
            font=("Helvetica", 11, "bold"),
            fg=TEXT_DARK,
            bg=NAV_BG,
            activebackground=BG_COLOR,
            bd=0,
            cursor="hand2",
            command=lambda: self.show_screen(target_screen),
        )
        btn.pack(side="left", expand=True, fill="both")

    def show_screen(self, screen_name):
        frame = self.screens[screen_name]
        frame.tkraise()


class FeedScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller

        tk.Label(
            self,
            text="Trending TikTok Recipes",
            font=("Helvetica", 14, "bold"),
            fg=TEXT_DARK,
            bg=BG_COLOR,
        ).pack(anchor="w", padx=16, pady=(16, 8))

        # Sample Recipe Card
        card = tk.Frame(self, bg=SURFACE_COLOR, bd=1, relief="solid")
        card.pack(fill="x", padx=16, pady=8)

        tk.Label(
            card,
            text="Creamy Garlic Tuscan Chicken",
            font=("Helvetica", 13, "bold"),
            fg=TEXT_DARK,
            bg=SURFACE_COLOR,
        ).pack(anchor="w", padx=12, pady=(12, 2))

        tk.Label(
            card,
            text="Creator: @chef_tiktok ✓  |  ★★★★★ (5-Star Michelin)",
            font=("Helvetica", 10),
            fg=TEXT_MUTED,
            bg=SURFACE_COLOR,
        ).pack(anchor="w", padx=12, pady=(0, 8))

        tk.Button(
            card,
            text="Add Ingredients to Grocery List",
            bg=PRIMARY_COLOR,
            fg="white",
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=lambda: controller.show_screen("GroceryListScreen"),
        ).pack(anchor="w", padx=12, pady=(0, 12))


class GroceryListScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller

        tk.Label(
            self,
            text="My Grocery List",
            font=("Helvetica", 14, "bold"),
            fg=TEXT_DARK,
            bg=BG_COLOR,
        ).pack(anchor="w", padx=16, pady=(16, 8))

        items = ["Chicken breast", "Heavy cream", "Garlic (1 bulb)", "Sun-dried tomatoes", "Spinach"]
        for item in items:
            var = tk.BooleanVar()
            cb = tk.Checkbutton(
                self,
                text=item,
                variable=var,
                font=("Helvetica", 11),
                bg=BG_COLOR,
                fg=TEXT_DARK,
                anchor="w",
            )
            cb.pack(fill="x", padx=16, pady=4)


class SubmitRecipeScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller

        tk.Label(
            self,
            text="Post a Recipe",
            font=("Helvetica", 14, "bold"),
            fg=TEXT_DARK,
            bg=BG_COLOR,
        ).pack(anchor="w", padx=16, pady=(16, 8))

        tk.Label(self, text="Recipe Title:", bg=BG_COLOR, fg=TEXT_DARK).pack(anchor="w", padx=16)
        ttk.Entry(self).pack(fill="x", padx=16, pady=(2, 10))

        tk.Label(self, text="Original Creator Credit (@handle):", bg=BG_COLOR, fg=TEXT_DARK).pack(anchor="w", padx=16)
        ttk.Entry(self).pack(fill="x", padx=16, pady=(2, 10))

        tk.Label(self, text="TikTok Video URL:", bg=BG_COLOR, fg=TEXT_DARK).pack(anchor="w", padx=16)
        ttk.Entry(self).pack(fill="x", padx=16, pady=(2, 16))

        tk.Button(
            self,
            text="Submit Recipe",
            bg=PRIMARY_COLOR,
            fg="white",
            bd=0,
            padx=12,
            pady=8,
            cursor="hand2",
            command=lambda: controller.show_screen("FeedScreen"),
        ).pack(anchor="w", padx=16)


if __name__ == "__main__":
    app = LastMealsApp()
    app.mainloop()
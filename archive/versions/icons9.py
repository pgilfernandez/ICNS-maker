import customtkinter as ctk
from tkinter import filedialog, messagebox, Menu
from PIL import Image, ImageTk
import os
import subprocess
from tkinterdnd2 import TkinterDnD, DND_FILES
import sys

__author__ = "Pablo Gil Fernández"
__version__ = "0.9"
__license__ = "GPL 3.0"

class IconConverterApp(TkinterDnD.Tk):  # Cambiar la clase base a TkinterDnD.Tk
    def __init__(self):
        super().__init__()

        self.title("ICNS maker v" + __version__)
        self.geometry('360x560')
        self.resizable(True, False)

        # Crear el menú de la aplicación
        self.create_menu()

        # Initialize the attribute to store the selected file path
        self.selected_file_path = ""  # This will store the file path
        
        # Load background image:
        if getattr(sys, 'frozen', False):
            script_dir = sys._MEIPASS
        else:
            script_dir = os.path.dirname(os.path.abspath(__file__))

        image_path = os.path.join(script_dir, "assets/img/empty_icon.png")
        self.image = Image.open(image_path)
        self.image = self.image.resize((256 , 256), Image.LANCZOS)  # Redimensionar si es necesario
        self.photo = ImageTk.PhotoImage(self.image)
        
        # Image preview
        my_font = ctk.CTkFont(size=24, weight="bold")
        self.preview_label = ctk.CTkLabel(self, text='Drag a .PNG file', font=my_font, width=256, height=256, image=self.photo, text_color="#5a5a5a", fg_color="transparent")
        self.preview_label.pack(padx=(20, 20), pady=(20, 0))

        # Label for displaying the selected file path
        self.selected_file_label = ctk.CTkLabel(self, text="", text_color="grey")
        # self.selected_file_label.pack(pady=(0, 0))

        # Button for selecting PNG file
        self.select_file_button = ctk.CTkButton(self, text="or load a .PNG one...", text_color="#292929", fg_color="#ababab", hover_color="#929292", command=self.select_input_file)
        self.select_file_button.pack(expand=True, fill='x', padx=50 , pady=(20, 60))

        # Bind drop event to preview_label
        self.drop_target_register(DND_FILES)
        self.dnd_bind('<<Drop>>', self.drop)  # Asocia el evento de drop

        # Checkbox for deleting iconset folder
        self.delete_iconset_var = ctk.IntVar(value=1)  # Default is checked
        self.delete_iconset_checkbox = ctk.CTkCheckBox(self, text="Delete iconset folder after conversion", variable=self.delete_iconset_var, onvalue=1, offvalue=0)
        self.delete_iconset_checkbox.pack(pady=(0, 20))

        # Convert button
        self.convert_button = ctk.CTkButton(self, text="Convert to ICNS", height=60, command=self.convert_to_icns)
        self.convert_button.pack(expand=True, fill='x', padx=(10, 10), pady=(0, 0))

        # Label for displaying app messages
        self.messages_label = ctk.CTkLabel(
            self,
            text="",  # Empty by default
            text_color="grey",
            corner_radius=6,
            )
        self.messages_label.pack(expand=True, fill='x', padx=(10, 10))

    def create_menu(self):
        if sys.platform == "darwin":  # Solo aplicable en macOS
            # Sobrescribe el menú predeterminado "About"
            menu_bar = Menu(self)

            app_menu = Menu(menu_bar, tearoff=0)
            app_menu.add_command(label="About ICNS Maker", command=self.show_about)
            app_menu.add_separator()
            app_menu.add_command(label="Quit", command=self.quit)

            menu_bar.add_cascade(label="ICNS Maker", menu=app_menu)
            self.config(menu=menu_bar)

            # Desactivar el menú "About" predeterminado
            self.createcommand('tk::mac::ShowPreferences', self.show_about)

    def show_about(self):
        messagebox.showinfo("About ICNS Maker", f"ICNS Maker v{__version__}\n\nCreated by {__author__}\nLicense: {__license__}")

    def drop(self, event):
        try:
            file_path = event.data.strip()  # Obtener la ruta del archivo arrastrado
            file_path = file_path.replace('{', '').replace('}', '')  # Limpiar la ruta del archivo
            if os.path.isfile(file_path) and file_path.lower().endswith('.png'):
                self.selected_file_path = file_path  # Store the selected file path
                self.selected_file_label.configure(text=file_path)  # Update label text to show file path
                self.update_image_preview(file_path)
                self.preview_label.configure(text='')  # Clear any existing text
                self.messages_label.configure(
                    text_color="#233205",
                    fg_color="#b7c0a5",
                    text="Image loaded, ready to proceed"
                )
            else:
                self.messages_label.configure(
                    text_color="#320505",
                    fg_color="#dfc5c5",
                    text="Invalid file: Please drop a valid PNG file."
                )
        except Exception as e:
            self.messages_label.configure(
                text_color="#320505",
                fg_color="#dfc5c5",
                text=f"Error processing the dropped file: {e}"
            )

    def select_input_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("PNG files", "*.png")])
        if file_path:
            self.selected_file_path = file_path  # Store the selected file path
            self.selected_file_label.configure(text=file_path)  # Update label text to show file path
            self.update_image_preview(file_path)
        self.preview_label.configure(text='')

    def update_image_preview(self, image_path):
        img = Image.open(image_path)
        img.thumbnail((256, 256), Image.Resampling.LANCZOS)
        self.photo = ImageTk.PhotoImage(img)
        self.preview_label.configure(image=self.photo)
        self.preview_label.image = self.photo  # Keep a reference

    def convert_to_icns(self):
        full_path = self.selected_file_path  # Use the stored file path
        if not os.path.isfile(full_path):
            # ctk.CTkMessageBox.show_error("Error", "File not found: Please select a valid PNG file.")
            self.messages_label.configure(
                text_color="#320505",
                fg_color="#dfc5c5",
                text="File not found: Please select a valid PNG file.")
            return

        if not self.check_iconutil_available():
            # ctk.CTkMessageBox.show_error("Error", "`iconutil` command not available. This script requires macOS.")
            self.messages_label.configure(
                text_color="#320505",
                fg_color="#dfc5c5",
                text="`iconutil` command not available. This script requires macOS.")
            return

        path, filename = os.path.split(full_path)
        filename_without_extension, _ = os.path.splitext(filename)
        iconset_folder = os.path.join(path, f"{filename_without_extension}.iconset")

        if os.path.isdir(iconset_folder):
            subprocess.run(["rm", "-rf", iconset_folder])

        os.mkdir(iconset_folder)

        try:
            sizes = [16, 32, 64, 128, 256, 512, 1024]
            for size in sizes:
                output_filename = f"icon_{size}x{size}.png"
                img = Image.open(full_path)
                img_resized = img.resize((size, size), Image.Resampling.LANCZOS)
                img_resized.save(os.path.join(iconset_folder, output_filename))
                if size > 16:
                    img_resized.save(os.path.join(iconset_folder, f"icon_{size//2}x{size//2}@2x.png"))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to resize and save images: {e}")
            subprocess.run(["rm", "-rf", iconset_folder])
            self.messages_label.configure(
                text_color="#320505",
                fg_color="#dfc5c5",
                text="Failed to resize and save images",
                )
            return

        try:
            subprocess.run(["iconutil", "-c", "icns", iconset_folder], check=True)
        except subprocess.CalledProcessError as e:
            messagebox.showerror("Error", f"Failed to create ICNS file: {e}")
            subprocess.run(["rm", "-rf", iconset_folder])
            self.messages_label.configure(
                text_color="#320505",
                fg_color="#dfc5c5",
                text="Failed to create ICNS file",
                )
            return

        if self.delete_iconset_var.get() == 1:
            subprocess.run(["rm", "-rf", iconset_folder])
            # ctk.CTkMessageBox.show_info("Success", "Conversion to ICNS complete and iconset folder deleted.")
            self.messages_label.configure(
                text_color="#233205",
                fg_color="#b7c0a5",
                text="Conversion complete and iconset folder deleted.",
                )
        else:
            # ctk.CTkMessageBox.show_info("Success", f"Conversion to ICNS complete. The iconset folder is located at: {iconset_folder}")
            self.messages_label.configure(
                text_color="#233205",
                fg_color="#b7c0a5",
                text="Conversion complete and iconset not deleted.",
                )

    def check_iconutil_available(self):
        result = subprocess.run(["which", "iconutil"], capture_output=True, text=True)
        return result.returncode == 0

if __name__ == "__main__":
    app = IconConverterApp()
    app.mainloop()

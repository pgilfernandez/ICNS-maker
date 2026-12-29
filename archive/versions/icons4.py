import customtkinter as ctk
from tkinter import filedialog, messagebox, PhotoImage
from PIL import Image, ImageTk
import os
import subprocess

class IconConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title('Icon Converter')
        self.geometry('600x400')

        # Input file path entry
        self.input_path_label = ctk.CTkLabel(self, text="Input PNG File:")
        self.input_path_label.pack(pady=(20, 5))
        self.input_path_entry = ctk.CTkEntry(self, placeholder_text="Click to select PNG file", width=400)
        self.input_path_entry.pack(pady=(0, 10))
        self.input_path_entry.bind("<Button-1>", self.select_input_file)

        # Checkbox for deleting iconset folder
        self.delete_iconset_var = ctk.IntVar(value=1)  # Default is checked
        self.delete_iconset_checkbox = ctk.CTkCheckBox(self, text="Delete iconset folder after conversion", variable=self.delete_iconset_var, onvalue=1, offvalue=0)
        self.delete_iconset_checkbox.pack(pady=(0, 20))

        # Convert button
        self.convert_button = ctk.CTkButton(self, text="Convert to ICNS", command=self.convert_to_icns)
        self.convert_button.pack(pady=(0, 20))

        # Frame for image preview
        self.preview_frame = ctk.CTkFrame(self, width=200, height=200)
        self.preview_frame.pack(pady=(10, 0))
        self.preview_label = ctk.CTkLabel(self.preview_frame)
        self.preview_label.pack(expand=True, fill='both')

    def select_input_file(self, event):
        file_path = filedialog.askopenfilename(filetypes=[("PNG files", "*.png")])
        if file_path:
            self.input_path_entry.delete(0, "end")
            self.input_path_entry.insert(0, file_path)
            self.update_image_preview(file_path)

    def update_image_preview(self, image_path):
        img = Image.open(image_path)
        img.thumbnail((200, 200), Image.Resampling.LANCZOS)
        self.photo = ImageTk.PhotoImage(img)
        self.preview_label.configure(image=self.photo)
        self.preview_label.image = self.photo  # Keep a reference


    def convert_to_icns(self):
        full_path = self.input_path_entry.get()
        if not os.path.isfile(full_path):
            ctk.CTkMessageBox.show_error("Error", "File not found: Please select a valid PNG file.")
            return

        if not self.check_iconutil_available():
            ctk.CTkMessageBox.show_error("Error", "`iconutil` command not available. This script requires macOS.")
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
            return

        try:
            subprocess.run(["iconutil", "-c", "icns", iconset_folder], check=True)
        except subprocess.CalledProcessError as e:
            messagebox.showerror("Error", f"Failed to create ICNS file: {e}")
            subprocess.run(["rm", "-rf", iconset_folder])
            return

        if self.delete_iconset_var.get() == 1:
            subprocess.run(["rm", "-rf", iconset_folder])
            ctk.CTkMessageBox.show_info("Success", "Conversion to ICNS complete and iconset folder deleted.")
        else:
            ctk.CTkMessageBox.show_info("Success", f"Conversion to ICNS complete. The iconset folder is located at: {iconset_folder}")

    def check_iconutil_available(self):
        result = subprocess.run(["which", "iconutil"], capture_output=True, text=True)
        return result.returncode == 0

if __name__ == "__main__":
    app = IconConverterApp()
    app.mainloop()

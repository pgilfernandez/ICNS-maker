import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os
import subprocess

class IconConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title('Icon Converter')
        self.geometry('360x520')

        # Initialize the attribute to store the selected file path
        self.selected_file_path = ""  # This will store the file path

        # Button for selecting PNG file
        self.select_file_button = ctk.CTkButton(self, text="Select a Picture...", command=self.select_input_file)
        self.select_file_button.pack(pady=(20, 10))

        # Image preview
        self.preview_label = ctk.CTkLabel(self, text='Preview', width=200, height=200, text_color="grey", fg_color="#cfcfcf")
        self.preview_label.pack(padx=(20, 20),pady=(20, 20))

        # Label for displaying the selected file path
        self.selected_file_label = ctk.CTkLabel(self, text="",text_color="grey")
        self.selected_file_label.pack(pady=(0, 20))

        # Checkbox for deleting iconset folder
        self.delete_iconset_var = ctk.IntVar(value=1)  # Default is checked
        self.delete_iconset_checkbox = ctk.CTkCheckBox(self, text="Delete iconset folder after conversion", variable=self.delete_iconset_var, onvalue=1, offvalue=0)
        self.delete_iconset_checkbox.pack(pady=(0, 20))

        # Convert button
        self.convert_button = ctk.CTkButton(self, text="Convert to ICNS", height=60, command=self.convert_to_icns)
        self.convert_button.pack(expand=True, fill='x', padx=(10, 10), pady=(0, 10))

        # Label for displaying app messages
        self.messages_label = ctk.CTkLabel(
            self,
            text="", # Empty by default
            text_color="grey",
            corner_radius=6,
            )
        self.messages_label.pack(expand=True, fill='x',padx=(10, 10))

    def select_input_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("PNG files", "*.png")])
        if file_path:
            self.selected_file_path = file_path  # Store the selected file path
            self.selected_file_label.configure(text=file_path)  # Update label text to show file path
            self.update_image_preview(file_path)
        self.preview_label.configure(text='')

    def update_image_preview(self, image_path):
        img = Image.open(image_path)
        img.thumbnail((200, 200), Image.Resampling.LANCZOS)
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

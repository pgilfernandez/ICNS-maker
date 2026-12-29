import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
import os
import subprocess

class IconConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title('Icon Converter')
        self.geometry('500x200')  # Adjusted window size to accommodate the new checkbox

        # Input file path entry
        self.input_path_label = ctk.CTkLabel(self, text="Input PNG File:")
        self.input_path_label.pack(pady=(20, 5))
        self.input_path_entry = ctk.CTkEntry(self, placeholder_text="Click to select PNG file")
        self.input_path_entry.pack(pady=(0, 10))
        self.input_path_entry.bind("<Button-1>", self.select_input_file)

        # Checkbox for deleting iconset folder
        self.delete_iconset_var = ctk.IntVar(value=1)  # Default is checked
        self.delete_iconset_checkbox = ctk.CTkCheckBox(self, text="Delete iconset folder after conversion", variable=self.delete_iconset_var, onvalue=1, offvalue=0)
        self.delete_iconset_checkbox.pack(pady=(0, 20))

        # Convert button
        self.convert_button = ctk.CTkButton(self, text="Convert to ICNS", command=self.convert_to_icns)
        self.convert_button.pack(pady=(0, 20))

    def select_input_file(self, event):
        file_path = filedialog.askopenfilename(filetypes=[("PNG files", "*.png")])
        if file_path:
            self.input_path_entry.delete(0, "end")
            self.input_path_entry.insert(0, file_path)

    def convert_to_icns(self):
        # (Conversion logic remains the same until the subprocess call to remove the iconset folder)

        # After conversion, check the checkbox value to decide on deleting the iconset folder
        if self.delete_iconset_var.get() == 1:
            subprocess.run(["rm", "-rf", iconset_folder])
            ctk.CTkMessageBox.show_info("Success", "Conversion to ICNS complete and iconset folder deleted.")
        else:
            ctk.CTkMessageBox.show_info("Success", f"Conversion to ICNS complete. The iconset folder is located at: {iconset_folder}")

    def check_iconutil_available(self):
        """Check if iconutil command is available."""
        result = subprocess.run(["which", "iconutil"], capture_output=True, text=True)
        return result.returncode == 0

if __name__ == "__main__":
    app = IconConverterApp()
    app.mainloop()

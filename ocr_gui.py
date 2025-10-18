"""
Simple GUI for Tesseract OCR
Works with images and PDF files
"""
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
from tkinter import ttk
import threading
from PIL import Image, ImageTk
import pytesseract

# Uncomment and modify if tesseract is not in PATH
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


class OCRApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tesseract OCR Tool")
        self.root.geometry("1000x700")
        
        self.current_file = None
        self.current_image = None
        
        self.setup_ui()
        self.check_tesseract()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Top frame for controls
        control_frame = ttk.Frame(self.root, padding="10")
        control_frame.pack(fill=tk.X)
        
        # Buttons
        ttk.Button(control_frame, text="📁 Open Image", 
                   command=self.open_image).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="📄 Open PDF", 
                   command=self.open_pdf).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="🔍 Run OCR", 
                   command=self.run_ocr).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="💾 Save Text", 
                   command=self.save_text).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="🗑️ Clear", 
                   command=self.clear_all).pack(side=tk.LEFT, padx=5)
        
        # Language selection
        ttk.Label(control_frame, text="Language:").pack(side=tk.LEFT, padx=5)
        self.lang_var = tk.StringVar(value="eng")
        lang_combo = ttk.Combobox(control_frame, textvariable=self.lang_var, 
                                   width=10, state="readonly")
        lang_combo['values'] = self.get_available_languages()
        lang_combo.pack(side=tk.LEFT, padx=5)
        
        # Status label
        self.status_var = tk.StringVar(value="Ready")
        status_label = ttk.Label(control_frame, textvariable=self.status_var, 
                                 foreground="blue")
        status_label.pack(side=tk.RIGHT, padx=5)
        
        # Main content area with paned window
        paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Image preview
        left_frame = ttk.LabelFrame(paned, text="Image Preview", padding="10")
        paned.add(left_frame, weight=1)
        
        self.image_label = ttk.Label(left_frame, text="No image loaded", 
                                      anchor=tk.CENTER)
        self.image_label.pack(fill=tk.BOTH, expand=True)
        
        # Right panel - Extracted text
        right_frame = ttk.LabelFrame(paned, text="Extracted Text", padding="10")
        paned.add(right_frame, weight=1)
        
        self.text_area = scrolledtext.ScrolledText(right_frame, wrap=tk.WORD, 
                                                    font=("Consolas", 10))
        self.text_area.pack(fill=tk.BOTH, expand=True)
        
        # Bottom frame for info
        info_frame = ttk.Frame(self.root)
        info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.info_var = tk.StringVar(value="")
        ttk.Label(info_frame, textvariable=self.info_var, 
                  foreground="gray").pack(side=tk.LEFT)
    
    def check_tesseract(self):
        """Check if Tesseract is installed"""
        try:
            version = pytesseract.get_tesseract_version()
            self.status_var.set(f"Tesseract v{version} ready")
        except Exception as e:
            messagebox.showerror("Error", 
                "Tesseract not found!\n\n"
                "Please install Tesseract OCR and add it to PATH.\n"
                "See TESSERACT_SETUP.md for instructions.")
            self.status_var.set("Tesseract not found")
    
    def get_available_languages(self):
        """Get list of available languages"""
        try:
            langs = pytesseract.get_languages()
            return langs
        except:
            return ['eng']
    
    def open_image(self):
        """Open an image file"""
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.tiff *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            self.load_image(file_path)
    
    def open_pdf(self):
        """Open a PDF file"""
        file_path = filedialog.askopenfilename(
            title="Select PDF",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if file_path:
            self.load_pdf(file_path)
    
    def load_image(self, file_path):
        """Load and display an image"""
        try:
            self.current_file = file_path
            self.current_image = Image.open(file_path)
            
            # Display image
            self.display_image(self.current_image)
            
            # Update info
            self.info_var.set(
                f"File: {file_path} | "
                f"Size: {self.current_image.size} | "
                f"Mode: {self.current_image.mode}"
            )
            self.status_var.set("Image loaded")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\n{e}")
    
    def load_pdf(self, file_path):
        """Load first page of PDF as image"""
        try:
            from pdf2image import convert_from_path
            import os
            
            self.status_var.set("Converting PDF...")
            self.root.update()
            
            # Try to find Poppler path
            poppler_path = None
            possible_paths = [
                r"C:\Users\lishh\poppler\Library\bin",
                r"C:\Program Files\poppler\Library\bin",
                os.path.expanduser(r"~\poppler\Library\bin")
            ]
            
            for path in possible_paths:
                if os.path.exists(path):
                    poppler_path = path
                    break
            
            # Convert first page with HIGH DPI for better OCR quality
            if poppler_path:
                images = convert_from_path(file_path, first_page=1, last_page=1, 
                                         dpi=300,  # High DPI for better quality
                                         poppler_path=poppler_path)
            else:
                # Try without specifying path (if in PATH)
                images = convert_from_path(file_path, first_page=1, last_page=1, dpi=300)
            
            if images:
                self.current_file = file_path
                self.current_image = images[0]
                
                # Display image
                self.display_image(self.current_image)
                
                self.info_var.set(f"File: {file_path} | PDF (first page)")
                self.status_var.set("PDF loaded")
            
        except ImportError:
            messagebox.showerror("Error", 
                "pdf2image not installed!\n\n"
                "Install with: pip install pdf2image\n"
                "Also requires Poppler (run install_poppler_local.ps1)")
        except Exception as e:
            error_msg = f"Failed to load PDF:\n{e}"
            if "poppler" in str(e).lower():
                error_msg += "\n\nPoppler not found!\nPlease run: install_poppler_local.ps1"
            messagebox.showerror("Error", error_msg)
            self.status_var.set("Error loading PDF")
    
    def display_image(self, image):
        """Display image in preview panel"""
        # Resize to fit
        display_size = (400, 500)
        image.thumbnail(display_size, Image.Resampling.LANCZOS)
        
        # Convert to PhotoImage
        photo = ImageTk.PhotoImage(image)
        
        self.image_label.configure(image=photo, text="")
        self.image_label.image = photo  # Keep reference
    
    def run_ocr(self):
        """Run OCR on current image"""
        if not self.current_image:
            messagebox.showwarning("Warning", "Please load an image first")
            return
        
        # Run OCR in separate thread to avoid freezing GUI
        thread = threading.Thread(target=self.perform_ocr)
        thread.daemon = True
        thread.start()
    
    def preprocess_image(self, image):
        """Preprocess image for better OCR results"""
        from PIL import ImageEnhance, ImageFilter
        
        # Convert to grayscale for better OCR
        if image.mode != 'L':
            image = image.convert('L')
        
        # Increase contrast
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2.0)
        
        # Increase sharpness
        enhancer = ImageEnhance.Sharpness(image)
        image = enhancer.enhance(2.0)
        
        # Denoise
        image = image.filter(ImageFilter.MedianFilter(size=3))
        
        return image
    
    def perform_ocr(self):
        """Perform OCR (called in separate thread)"""
        try:
            self.status_var.set("Preprocessing image...")
            self.root.update()
            
            # Preprocess image for better OCR
            processed_image = self.preprocess_image(self.current_image.copy())
            
            self.status_var.set("Running OCR...")
            self.root.update()
            
            lang = self.lang_var.get()
            
            # Perform OCR with advanced settings
            # PSM 3 = Fully automatic page segmentation (default)
            # PSM 6 = Assume a single uniform block of text
            # OEM 3 = Default, based on what is available (LSTM + Legacy)
            custom_config = r'--oem 3 --psm 3'
            
            text = pytesseract.image_to_string(processed_image, lang=lang, config=custom_config)
            
            # Get confidence
            data = pytesseract.image_to_data(processed_image, lang=lang,
                                             output_type=pytesseract.Output.DICT,
                                             config=custom_config)
            confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
            avg_conf = sum(confidences) / len(confidences) if confidences else 0
            
            # Update text area
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(1.0, text)
            
            self.status_var.set(f"OCR complete (confidence: {avg_conf:.1f}%)")
            
        except Exception as e:
            messagebox.showerror("Error", f"OCR failed:\n{e}")
            self.status_var.set("OCR failed")
    
    def save_text(self):
        """Save extracted text to file"""
        text = self.text_area.get(1.0, tk.END).strip()
        
        if not text:
            messagebox.showwarning("Warning", "No text to save")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(text)
                self.status_var.set(f"Saved to {file_path}")
                messagebox.showinfo("Success", "Text saved successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save:\n{e}")
    
    def clear_all(self):
        """Clear all data"""
        self.current_file = None
        self.current_image = None
        self.image_label.configure(image="", text="No image loaded")
        self.text_area.delete(1.0, tk.END)
        self.info_var.set("")
        self.status_var.set("Ready")


def main():
    root = tk.Tk()
    app = OCRApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()


"""
Advanced OCR GUI - Version 2
With multiple strategies, better preprocessing, and user options
"""
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
from tkinter import ttk
import threading
from PIL import Image, ImageTk
import pytesseract
from ocr_advanced import ocr_image_advanced, AdvancedOCR

class OCRAppAdvanced:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced OCR Tool - Version 2")
        self.root.geometry("1200x800")
        
        self.current_file = None
        self.current_image = None
        self.current_pdf_images = []  # All pages from PDF
        self.ocr_engine = AdvancedOCR()
        
        # Settings
        self.use_advanced = tk.BooleanVar(value=True)
        self.show_all_results = tk.BooleanVar(value=False)
        self.all_pages = tk.BooleanVar(value=True)  # Process all pages by default
        
        self.setup_ui()
        self.check_tesseract()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Top frame for controls
        control_frame = ttk.Frame(self.root, padding="10")
        control_frame.pack(fill=tk.X)
        
        # Row 1: File operations
        ttk.Button(control_frame, text="📁 Open Image", 
                   command=self.open_image).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(control_frame, text="📄 Open PDF", 
                   command=self.open_pdf).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(control_frame, text="🔍 Run OCR", 
                   command=self.run_ocr).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(control_frame, text="💾 Save Text", 
                   command=self.save_text).grid(row=0, column=3, padx=5, pady=5)
        ttk.Button(control_frame, text="🗑️ Clear", 
                   command=self.clear_all).grid(row=0, column=4, padx=5, pady=5)
        
        # Row 2: Language and settings
        ttk.Label(control_frame, text="Language:").grid(row=1, column=0, sticky=tk.W, padx=5)
        self.lang_var = tk.StringVar(value="ron")
        lang_combo = ttk.Combobox(control_frame, textvariable=self.lang_var, 
                                   width=10, state="readonly")
        lang_combo['values'] = self.get_available_languages()
        lang_combo.grid(row=1, column=1, sticky=tk.W, padx=5)
        
        # Advanced mode checkbox
        ttk.Checkbutton(control_frame, text="Advanced Mode (8 Strategies)",
                       variable=self.use_advanced).grid(row=1, column=2, sticky=tk.W, padx=5)
        
        # All pages checkbox
        ttk.Checkbutton(control_frame, text="All Pages",
                       variable=self.all_pages).grid(row=1, column=3, sticky=tk.W, padx=5)
        
        # Show all results checkbox
        ttk.Checkbutton(control_frame, text="Show All Results",
                       variable=self.show_all_results).grid(row=1, column=4, sticky=tk.W, padx=5)
        
        # Status label
        self.status_var = tk.StringVar(value="Ready")
        status_label = ttk.Label(control_frame, textvariable=self.status_var, 
                                 foreground="blue")
        status_label.grid(row=2, column=0, columnspan=5, sticky=tk.W, padx=5, pady=5)
        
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
            self.status_var.set(f"Tesseract v{version} ready - Advanced Mode enabled")
        except Exception as e:
            messagebox.showerror("Error", 
                "Tesseract not found!\n\n"
                "Please install Tesseract OCR and add it to PATH.")
            self.status_var.set("Tesseract not found")
    
    def get_available_languages(self):
        """Get list of available languages"""
        try:
            langs = pytesseract.get_languages()
            # Prioritize ron and eng
            priority = ['ron', 'eng']
            other_langs = [l for l in langs if l not in priority and l != 'osd']
            return priority + other_langs
        except:
            return ['ron', 'eng']
    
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
            self.current_pdf_images = []  # Clear PDF pages
            
            # Display image
            self.display_image(self.current_image)
            
            # Update info
            self.info_var.set(
                f"File: {file_path} | "
                f"Size: {self.current_image.size} | "
                f"Mode: {self.current_image.mode}"
            )
            self.status_var.set("Image loaded - Ready for OCR")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\n{e}")
    
    def load_pdf(self, file_path):
        """Load PDF pages as images with HIGH DPI"""
        try:
            from pdf2image import convert_from_path
            import os
            
            self.status_var.set("Converting PDF pages (DPI 400)...")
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
            
            # Convert ALL pages with VERY HIGH DPI for best quality
            self.status_var.set("Converting all PDF pages (this may take a moment)...")
            self.root.update()
            
            if poppler_path:
                images = convert_from_path(file_path, dpi=400, poppler_path=poppler_path)
            else:
                images = convert_from_path(file_path, dpi=400)
            
            if images:
                self.current_file = file_path
                self.current_pdf_images = images  # Store all pages
                self.current_image = images[0]  # Display first page
                
                # Display first page
                self.display_image(self.current_image)
                
                num_pages = len(images)
                self.info_var.set(f"File: {file_path} | PDF ({num_pages} pages, DPI: 400) | Size: {self.current_image.size}")
                
                if num_pages > 1:
                    self.status_var.set(f"PDF loaded - {num_pages} pages ready for OCR")
                else:
                    self.status_var.set("PDF loaded - Ready for OCR")
            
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
        display_size = (500, 600)
        img_copy = image.copy()
        img_copy.thumbnail(display_size, Image.Resampling.LANCZOS)
        
        # Convert to PhotoImage
        photo = ImageTk.PhotoImage(img_copy)
        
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
    
    def perform_ocr(self):
        """Perform OCR (called in separate thread)"""
        try:
            lang = self.lang_var.get()
            
            # Check if we need to process multiple pages
            if self.current_pdf_images and len(self.current_pdf_images) > 1 and self.all_pages.get():
                # MULTI-PAGE MODE
                self.perform_multi_page_ocr(lang)
            else:
                # SINGLE PAGE MODE
                self.perform_single_page_ocr(lang)
            
        except Exception as e:
            messagebox.showerror("Error", f"OCR failed:\n{e}")
            self.status_var.set("OCR failed")
    
    def perform_single_page_ocr(self, lang):
        """Perform OCR on single image/page"""
        if self.use_advanced.get():
            # ADVANCED MODE: Try multiple strategies
            def progress_callback(msg):
                self.status_var.set(msg)
                self.root.update()
            
            self.status_var.set("Starting Advanced OCR...")
            self.root.update()
            
            result = ocr_image_advanced(self.current_image, lang, progress_callback)
            
            # Update text area with best result
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(1.0, result['text'])
            
            # Show strategy info
            status_msg = (f"OCR complete! Best: {result['strategy']} "
                        f"(confidence: {result['confidence']:.1f}%)")
            self.status_var.set(status_msg)
            
            # If show all results is enabled
            if self.show_all_results.get() and 'all_results' in result:
                self.show_all_strategies(result['all_results'])
            
        else:
            # BASIC MODE: Simple OCR
            self.status_var.set("Running basic OCR...")
            self.root.update()
            
            text = pytesseract.image_to_string(self.current_image, lang=lang, 
                                              config=r'--oem 3 --psm 3')
            
            # Get confidence
            data = pytesseract.image_to_data(self.current_image, lang=lang,
                                            output_type=pytesseract.Output.DICT,
                                            config=r'--oem 3 --psm 3')
            confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
            avg_conf = sum(confidences) / len(confidences) if confidences else 0
            
            # Update text area
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(1.0, text)
            
            self.status_var.set(f"OCR complete (confidence: {avg_conf:.1f}%)")
    
    def perform_multi_page_ocr(self, lang):
        """Perform OCR on all pages of PDF"""
        num_pages = len(self.current_pdf_images)
        all_text = []
        
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(1.0, f"Processing {num_pages} pages...\n\n")
        
        for page_num, image in enumerate(self.current_pdf_images, 1):
            self.status_var.set(f"Processing page {page_num}/{num_pages}...")
            self.root.update()
            
            if self.use_advanced.get():
                # Advanced mode
                def progress_callback(msg):
                    self.status_var.set(f"Page {page_num}/{num_pages}: {msg}")
                    self.root.update()
                
                result = ocr_image_advanced(image, lang, progress_callback)
                text = result['text']
                confidence = result['confidence']
                strategy = result['strategy']
                
                # Add page separator
                page_header = f"{'='*60}\nPage {page_num}/{num_pages} - {strategy} ({confidence:.1f}%)\n{'='*60}\n"
                all_text.append(page_header + text)
                
            else:
                # Basic mode
                text = pytesseract.image_to_string(image, lang=lang, config=r'--oem 3 --psm 3')
                page_header = f"{'='*60}\nPage {page_num}/{num_pages}\n{'='*60}\n"
                all_text.append(page_header + text)
            
            # Update text area progressively
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(1.0, "\n\n".join(all_text))
            self.root.update()
        
        self.status_var.set(f"OCR complete! Processed {num_pages} pages")
        messagebox.showinfo("Complete", f"Successfully processed all {num_pages} pages!")
    
    def show_all_strategies(self, results):
        """Show comparison of all strategies in a new window"""
        window = tk.Toplevel(self.root)
        window.title("All OCR Strategies - Comparison")
        window.geometry("1000x700")
        
        # Create notebook for tabs
        notebook = ttk.Notebook(window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for result in results:
            frame = ttk.Frame(notebook)
            notebook.add(frame, text=f"{result['strategy']} ({result.get('confidence', 0):.1f}%)")
            
            text_widget = scrolledtext.ScrolledText(frame, wrap=tk.WORD, font=("Consolas", 10))
            text_widget.pack(fill=tk.BOTH, expand=True)
            text_widget.insert(1.0, result.get('text', ''))
    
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
    app = OCRAppAdvanced(root)
    root.mainloop()


if __name__ == "__main__":
    main()


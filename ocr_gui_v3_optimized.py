"""
Advanced OCR GUI - Version 3 OPTIMIZED
With: Lazy Loading, Adaptive DPI, and Streaming Processing
"""
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
from tkinter import ttk
import threading
from PIL import Image, ImageTk
import pytesseract
from ocr_advanced import ocr_image_advanced, AdvancedOCR
from queue import Queue
import os

class OCRAppOptimized:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced OCR Tool - Version 3 OPTIMIZED")
        self.root.geometry("1200x800")
        
        self.current_file = None
        self.current_image = None
        self.pdf_info = None  # Store PDF info, not images!
        self.ocr_engine = AdvancedOCR()
        
        # Settings
        self.use_advanced = tk.BooleanVar(value=True)
        self.show_all_results = tk.BooleanVar(value=False)
        self.all_pages = tk.BooleanVar(value=True)
        self.adaptive_dpi = tk.BooleanVar(value=True)  # NEW: Adaptive DPI
        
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
        ttk.Checkbutton(control_frame, text="Advanced (8 Strategies)",
                       variable=self.use_advanced).grid(row=1, column=2, sticky=tk.W, padx=5)
        
        # All pages checkbox
        ttk.Checkbutton(control_frame, text="All Pages",
                       variable=self.all_pages).grid(row=1, column=3, sticky=tk.W, padx=5)
        
        # Adaptive DPI checkbox
        ttk.Checkbutton(control_frame, text="Smart DPI 🧠",
                       variable=self.adaptive_dpi).grid(row=1, column=4, sticky=tk.W, padx=5)
        
        # Status label
        self.status_var = tk.StringVar(value="Ready - OPTIMIZED MODE 🚀")
        status_label = ttk.Label(control_frame, textvariable=self.status_var, 
                                 foreground="blue", font=("Arial", 9, "bold"))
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
            self.status_var.set(f"Ready - Tesseract v{version} - OPTIMIZED MODE 🚀")
        except Exception as e:
            messagebox.showerror("Error", 
                "Tesseract not found!\n\n"
                "Please install Tesseract OCR and add it to PATH.")
            self.status_var.set("Tesseract not found")
    
    def get_available_languages(self):
        """Get list of available languages"""
        try:
            langs = pytesseract.get_languages()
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
            self.pdf_info = None
            
            self.display_image(self.current_image)
            
            self.info_var.set(
                f"File: {file_path} | Size: {self.current_image.size} | Mode: {self.current_image.mode}"
            )
            self.status_var.set("Image loaded - Ready for OCR")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\n{e}")
    
    def load_pdf(self, file_path):
        """Load PDF metadata (LAZY - don't load images yet!)"""
        try:
            from pdf2image import pdfinfo_from_path
            
            self.status_var.set("Analyzing PDF structure...")
            self.root.update()
            
            # Find Poppler path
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
            
            # Get PDF info WITHOUT loading images (LAZY!)
            try:
                pdf_info = pdfinfo_from_path(file_path, poppler_path=poppler_path)
                num_pages = pdf_info.get('Pages', 1)
            except:
                # Fallback: assume we can check
                num_pages = 1
            
            # Store PDF info for lazy loading later
            self.pdf_info = {
                'path': file_path,
                'pages': num_pages,
                'poppler_path': poppler_path
            }
            
            # Load ONLY first page for preview
            from pdf2image import convert_from_path
            
            self.status_var.set("Loading first page preview...")
            self.root.update()
            
            # LAZY: Only first page, low DPI for preview
            if poppler_path:
                images = convert_from_path(file_path, first_page=1, last_page=1, 
                                         dpi=200, poppler_path=poppler_path)
            else:
                images = convert_from_path(file_path, first_page=1, last_page=1, dpi=200)
            
            if images:
                self.current_file = file_path
                self.current_image = images[0]
                self.display_image(self.current_image)
                
                size_mb = os.path.getsize(file_path) / (1024 * 1024)
                self.info_var.set(f"PDF: {num_pages} pages | {size_mb:.1f} MB | LAZY MODE 🧠")
                
                if num_pages > 1:
                    self.status_var.set(f"PDF ready - {num_pages} pages (Lazy loaded - Low RAM!) 🚀")
                else:
                    self.status_var.set("PDF ready")
            
        except ImportError:
            messagebox.showerror("Error", 
                "pdf2image not installed!\n\nInstall: pip install pdf2image")
        except Exception as e:
            error_msg = f"Failed to load PDF:\n{e}"
            if "poppler" in str(e).lower():
                error_msg += "\n\nPoppler not found! Run: install_poppler_local.ps1"
            messagebox.showerror("Error", error_msg)
            self.status_var.set("Error loading PDF")
    
    def display_image(self, image):
        """Display image in preview panel"""
        display_size = (500, 600)
        img_copy = image.copy()
        img_copy.thumbnail(display_size, Image.Resampling.LANCZOS)
        
        photo = ImageTk.PhotoImage(img_copy)
        self.image_label.configure(image=photo, text="")
        self.image_label.image = photo
    
    def run_ocr(self):
        """Run OCR on current image"""
        if not self.current_image and not self.pdf_info:
            messagebox.showwarning("Warning", "Please load an image or PDF first")
            return
        
        # Run OCR in separate thread
        thread = threading.Thread(target=self.perform_ocr)
        thread.daemon = True
        thread.start()
    
    def perform_ocr(self):
        """Perform OCR with STREAMING and LAZY loading"""
        try:
            lang = self.lang_var.get()
            
            # Check if multi-page PDF
            if self.pdf_info and self.pdf_info['pages'] > 1 and self.all_pages.get():
                # STREAMING MULTI-PAGE
                self.perform_streaming_multipage_ocr(lang)
            else:
                # Single page
                self.perform_single_page_ocr(lang)
            
        except Exception as e:
            messagebox.showerror("Error", f"OCR failed:\n{e}")
            self.status_var.set("OCR failed")
    
    def perform_single_page_ocr(self, lang):
        """Single page OCR"""
        if self.use_advanced.get():
            def progress_callback(msg):
                self.status_var.set(msg)
                self.root.update()
            
            result = ocr_image_advanced(self.current_image, lang, progress_callback)
            
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(1.0, result['text'])
            
            status_msg = (f"OCR complete! Best: {result['strategy']} "
                        f"(confidence: {result['confidence']:.1f}%)")
            self.status_var.set(status_msg)
            
        else:
            self.status_var.set("Running basic OCR...")
            self.root.update()
            
            text = pytesseract.image_to_string(self.current_image, lang=lang, 
                                              config=r'--oem 3 --psm 3')
            
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(1.0, text)
            self.status_var.set("OCR complete")
    
    def perform_streaming_multipage_ocr(self, lang):
        """STREAMING multi-page OCR with LAZY loading and ADAPTIVE DPI"""
        from pdf2image import convert_from_path
        
        pdf_path = self.pdf_info['path']
        total_pages = self.pdf_info['pages']
        poppler_path = self.pdf_info['poppler_path']
        
        all_text = []
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(1.0, f"Processing {total_pages} pages (STREAMING MODE 🚀)...\n\n")
        
        # ADAPTIVE DPI: Test first page
        optimal_dpi = 400  # Default
        first_page_confidence = 0
        
        for page_num in range(1, total_pages + 1):
            # LAZY LOADING: Load ONE page at a time
            self.status_var.set(f"📄 Loading page {page_num}/{total_pages} (Lazy)...")
            self.root.update()
            
            # Determine DPI for this page
            if page_num == 1:
                current_dpi = 400  # First page always high quality
            elif self.adaptive_dpi.get() and first_page_confidence > 90:
                current_dpi = 300  # Good quality detected, reduce DPI
                self.status_var.set(f"📄 Page {page_num}/{total_pages} - Smart DPI: 300 (Fast mode!) 🧠")
            else:
                current_dpi = optimal_dpi  # Keep high quality
            
            # LAZY: Convert ONLY this page
            try:
                if poppler_path:
                    images = convert_from_path(
                        pdf_path,
                        first_page=page_num,
                        last_page=page_num,
                        dpi=current_dpi,
                        poppler_path=poppler_path
                    )
                else:
                    images = convert_from_path(
                        pdf_path,
                        first_page=page_num,
                        last_page=page_num,
                        dpi=current_dpi
                    )
                
                if not images:
                    continue
                
                image = images[0]  # Only one image
                
                # Process this page
                self.status_var.set(f"🔍 Processing page {page_num}/{total_pages} (DPI: {current_dpi})...")
                self.root.update()
                
                if self.use_advanced.get():
                    def progress_callback(msg):
                        self.status_var.set(f"Page {page_num}/{total_pages}: {msg}")
                        self.root.update()
                    
                    result = ocr_image_advanced(image, lang, progress_callback)
                    text = result['text']
                    confidence = result['confidence']
                    strategy = result['strategy']
                    
                    # Save first page confidence for adaptive DPI
                    if page_num == 1:
                        first_page_confidence = confidence
                        if confidence > 90 and self.adaptive_dpi.get():
                            self.status_var.set(f"🧠 Smart DPI: High quality detected! Switching to DPI 300 for speed")
                            self.root.update()
                    
                    page_header = (f"{'='*60}\n"
                                 f"Page {page_num}/{total_pages} - {strategy} "
                                 f"({confidence:.1f}%) | DPI: {current_dpi}\n"
                                 f"{'='*60}\n")
                    all_text.append(page_header + text)
                    
                else:
                    text = pytesseract.image_to_string(image, lang=lang, config=r'--oem 3 --psm 3')
                    page_header = f"{'='*60}\nPage {page_num}/{total_pages} | DPI: {current_dpi}\n{'='*60}\n"
                    all_text.append(page_header + text)
                
                # Update text area PROGRESSIVELY (STREAMING!)
                self.text_area.delete(1.0, tk.END)
                combined = "\n\n".join(all_text)
                self.text_area.insert(1.0, combined)
                self.text_area.see(tk.END)  # Auto-scroll
                self.root.update()
                
                # IMPORTANT: Delete image to free RAM immediately!
                del image
                del images
                
                self.status_var.set(f"✓ Page {page_num}/{total_pages} complete | RAM freed 🚀")
                self.root.update()
                
            except Exception as e:
                error_msg = f"\n\n[ERROR on page {page_num}: {e}]\n\n"
                all_text.append(error_msg)
                self.text_area.insert(tk.END, error_msg)
        
        # Final status
        avg_dpi = (400 + (total_pages - 1) * (300 if first_page_confidence > 90 and self.adaptive_dpi.get() else 400)) / total_pages
        self.status_var.set(
            f"✅ Complete! {total_pages} pages | Avg DPI: {avg_dpi:.0f} | "
            f"RAM optimized: Lazy + Streaming 🚀"
        )
        messagebox.showinfo("Complete", 
            f"Successfully processed {total_pages} pages!\n\n"
            f"Optimizations used:\n"
            f"✓ Lazy Loading (Low RAM)\n"
            f"✓ Streaming Processing\n"
            f"✓ Adaptive DPI: {'Enabled' if self.adaptive_dpi.get() else 'Disabled'}")
    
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
        self.pdf_info = None
        self.image_label.configure(image="", text="No image loaded")
        self.text_area.delete(1.0, tk.END)
        self.info_var.set("")
        self.status_var.set("Ready - OPTIMIZED MODE 🚀")


def main():
    root = tk.Tk()
    app = OCRAppOptimized(root)
    root.mainloop()


if __name__ == "__main__":
    main()



"""
Advanced OCR Engine - Multiple strategies for best results
Uses adaptive preprocessing and multiple OCR attempts
"""
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
import pytesseract
import numpy as np
from typing import Tuple, List, Dict

class AdvancedOCR:
    """Advanced OCR with multiple strategies and adaptive preprocessing"""
    
    def __init__(self):
        self.strategies = [
            # Strategy 1: Basic with high contrast
            {
                'name': 'High Contrast',
                'preprocess': self.preprocess_high_contrast,
                'config': r'--oem 3 --psm 3'
            },
            # Strategy 2: Binarization (black & white)
            {
                'name': 'Binary',
                'preprocess': self.preprocess_binary,
                'config': r'--oem 3 --psm 3'
            },
            # Strategy 3: Adaptive threshold
            {
                'name': 'Adaptive',
                'preprocess': self.preprocess_adaptive,
                'config': r'--oem 3 --psm 6'
            },
            # Strategy 4: Upscaled
            {
                'name': 'Upscaled',
                'preprocess': self.preprocess_upscale,
                'config': r'--oem 3 --psm 3'
            },
            # Strategy 5: Morphological operations
            {
                'name': 'Morphological',
                'preprocess': self.preprocess_morphological,
                'config': r'--oem 3 --psm 3'
            },
            # Strategy 6: Edge enhancement
            {
                'name': 'Edge Enhanced',
                'preprocess': self.preprocess_edge_enhance,
                'config': r'--oem 3 --psm 3'
            },
            # Strategy 7: Bilateral filter (preserve edges)
            {
                'name': 'Bilateral',
                'preprocess': self.preprocess_bilateral,
                'config': r'--oem 3 --psm 3'
            },
            # Strategy 8: CLAHE (Contrast Limited Adaptive Histogram Equalization)
            {
                'name': 'CLAHE',
                'preprocess': self.preprocess_clahe,
                'config': r'--oem 3 --psm 3'
            },
        ]
    
    def preprocess_high_contrast(self, image):
        """High contrast preprocessing"""
        # Convert to grayscale
        if image.mode != 'L':
            image = image.convert('L')
        
        # Strong contrast
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(3.0)
        
        # Strong sharpness
        enhancer = ImageEnhance.Sharpness(image)
        image = enhancer.enhance(3.0)
        
        # Denoise
        image = image.filter(ImageFilter.MedianFilter(size=3))
        
        return image
    
    def preprocess_binary(self, image):
        """Binary (black & white) preprocessing"""
        # Convert to grayscale
        if image.mode != 'L':
            image = image.convert('L')
        
        # Apply threshold (Otsu's method)
        threshold = 128
        image = image.point(lambda p: 255 if p > threshold else 0, mode='1')
        image = image.convert('L')
        
        # Denoise
        image = image.filter(ImageFilter.MedianFilter(size=3))
        
        return image
    
    def preprocess_adaptive(self, image):
        """Adaptive thresholding"""
        try:
            import cv2
            # Convert PIL to numpy
            img_array = np.array(image)
            
            # Convert to grayscale if needed
            if len(img_array.shape) == 3:
                img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            
            # Adaptive threshold
            img_array = cv2.adaptiveThreshold(
                img_array, 255, 
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY, 11, 2
            )
            
            # Denoise
            img_array = cv2.fastNlMeansDenoising(img_array, None, 10, 7, 21)
            
            # Convert back to PIL
            return Image.fromarray(img_array)
        except ImportError:
            # Fallback if cv2 not available
            return self.preprocess_binary(image)
    
    def preprocess_upscale(self, image):
        """Upscale image for better OCR on small text"""
        # Upscale 2x
        width, height = image.size
        image = image.resize((width * 2, height * 2), Image.Resampling.LANCZOS)
        
        # Then apply high contrast
        return self.preprocess_high_contrast(image)
    
    def preprocess_morphological(self, image):
        """Morphological operations to enhance text"""
        try:
            import cv2
            # Convert to numpy
            img_array = np.array(image)
            
            # Convert to grayscale
            if len(img_array.shape) == 3:
                img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            
            # Apply binary threshold
            _, img_array = cv2.threshold(img_array, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            
            # Morphological opening (remove noise)
            kernel = np.ones((2, 2), np.uint8)
            img_array = cv2.morphologyEx(img_array, cv2.MORPH_OPEN, kernel, iterations=1)
            
            # Morphological closing (fill gaps)
            kernel = np.ones((3, 3), np.uint8)
            img_array = cv2.morphologyEx(img_array, cv2.MORPH_CLOSE, kernel, iterations=1)
            
            return Image.fromarray(img_array)
        except ImportError:
            return self.preprocess_binary(image)
    
    def preprocess_edge_enhance(self, image):
        """Edge enhancement for clearer text boundaries"""
        # Convert to grayscale
        if image.mode != 'L':
            image = image.convert('L')
        
        # Strong edge enhancement
        image = image.filter(ImageFilter.EDGE_ENHANCE_MORE)
        
        # Then sharpen
        image = image.filter(ImageFilter.SHARPEN)
        
        # Increase contrast
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2.5)
        
        return image
    
    def preprocess_bilateral(self, image):
        """Bilateral filter - denoise while preserving edges"""
        try:
            import cv2
            # Convert to numpy
            img_array = np.array(image)
            
            # Convert to grayscale
            if len(img_array.shape) == 3:
                img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            
            # Apply bilateral filter (smooths while keeping edges sharp)
            img_array = cv2.bilateralFilter(img_array, 9, 75, 75)
            
            # Adaptive threshold
            img_array = cv2.adaptiveThreshold(
                img_array, 255,
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY, 11, 2
            )
            
            return Image.fromarray(img_array)
        except ImportError:
            return self.preprocess_high_contrast(image)
    
    def preprocess_clahe(self, image):
        """CLAHE - Contrast Limited Adaptive Histogram Equalization"""
        try:
            import cv2
            # Convert to numpy
            img_array = np.array(image)
            
            # Convert to grayscale
            if len(img_array.shape) == 3:
                img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            
            # Apply CLAHE
            clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
            img_array = clahe.apply(img_array)
            
            # Denoise
            img_array = cv2.fastNlMeansDenoising(img_array, None, 10, 7, 21)
            
            # Sharpen
            kernel = np.array([[-1,-1,-1],
                              [-1, 9,-1],
                              [-1,-1,-1]])
            img_array = cv2.filter2D(img_array, -1, kernel)
            
            return Image.fromarray(img_array)
        except ImportError:
            return self.preprocess_high_contrast(image)
    
    def perform_ocr_with_strategy(self, image, strategy, lang='ron'):
        """Perform OCR with a specific strategy"""
        try:
            # Preprocess
            processed = strategy['preprocess'](image.copy())
            
            # OCR
            text = pytesseract.image_to_string(
                processed, 
                lang=lang, 
                config=strategy['config']
            )
            
            # Get confidence
            data = pytesseract.image_to_data(
                processed,
                lang=lang,
                config=strategy['config'],
                output_type=pytesseract.Output.DICT
            )
            
            confidences = [int(c) for c in data['conf'] if int(c) > 0]
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            
            return {
                'text': text,
                'confidence': avg_confidence,
                'strategy': strategy['name'],
                'processed_image': processed
            }
        except Exception as e:
            return {
                'text': '',
                'confidence': 0,
                'strategy': strategy['name'],
                'error': str(e)
            }
    
    def ocr_best_result(self, image, lang='ron', progress_callback=None):
        """
        Try multiple strategies and return the best result
        """
        results = []
        
        for i, strategy in enumerate(self.strategies):
            if progress_callback:
                progress_callback(f"Trying strategy {i+1}/{len(self.strategies)}: {strategy['name']}...")
            
            result = self.perform_ocr_with_strategy(image, strategy, lang)
            results.append(result)
        
        # Sort by confidence
        results.sort(key=lambda x: x['confidence'], reverse=True)
        
        # Return best result
        best = results[0]
        best['all_results'] = results
        
        return best
    
    def post_process_text(self, text):
        """Clean up OCR text"""
        # Remove excessive whitespace
        import re
        text = re.sub(r'\n\s*\n', '\n\n', text)  # Max 2 newlines
        text = re.sub(r' +', ' ', text)  # Single spaces
        text = text.strip()
        
        return text


def ocr_image_advanced(image, lang='ron', progress_callback=None):
    """
    Main function: Advanced OCR with multiple strategies
    Returns best result automatically
    """
    engine = AdvancedOCR()
    result = engine.ocr_best_result(image, lang, progress_callback)
    result['text'] = engine.post_process_text(result['text'])
    return result


# Test function
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python ocr_advanced.py <image_path> [lang]")
        sys.exit(1)
    
    image_path = sys.argv[1]
    lang = sys.argv[2] if len(sys.argv) > 2 else 'ron'
    
    print(f"Processing: {image_path}")
    print(f"Language: {lang}")
    print("=" * 70)
    
    img = Image.open(image_path)
    
    def progress(msg):
        print(f"[PROGRESS] {msg}")
    
    result = ocr_image_advanced(img, lang, progress)
    
    print("\n" + "=" * 70)
    print(f"BEST RESULT: {result['strategy']}")
    print(f"Confidence: {result['confidence']:.1f}%")
    print("=" * 70)
    print(result['text'])
    print("=" * 70)
    
    # Show all strategies
    print("\nAll strategies tried:")
    for r in result['all_results']:
        conf = r.get('confidence', 0)
        print(f"  {r['strategy']:15} - Confidence: {conf:.1f}%")


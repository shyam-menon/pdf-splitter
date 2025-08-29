import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import PyPDF2
import os
from pathlib import Path


class PDFSplitterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Splitter")
        self.root.geometry("600x400")
        self.selected_file = None
        
        # Create main frame
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # File selection section
        ttk.Label(main_frame, text="Select PDF File:", font=("Arial", 12, "bold")).grid(row=0, column=0, columnspan=3, sticky=tk.W, pady=(0, 10))
        
        self.file_label = ttk.Label(main_frame, text="No file selected", foreground="gray")
        self.file_label.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=(0, 10))
        
        ttk.Button(main_frame, text="Browse", command=self.select_file).grid(row=1, column=2, sticky=tk.E)
        
        # Splitting options section
        ttk.Label(main_frame, text="Splitting Options:", font=("Arial", 12, "bold")).grid(row=2, column=0, columnspan=3, sticky=tk.W, pady=(20, 10))
        
        # Radio buttons for splitting methods
        self.split_method = tk.StringVar(value="pages")
        
        ttk.Radiobutton(main_frame, text="Split by page ranges", variable=self.split_method, value="pages", command=self.update_ui).grid(row=3, column=0, columnspan=3, sticky=tk.W)
        ttk.Radiobutton(main_frame, text="Split into individual pages", variable=self.split_method, value="individual", command=self.update_ui).grid(row=4, column=0, columnspan=3, sticky=tk.W)
        ttk.Radiobutton(main_frame, text="Split into chunks of N pages", variable=self.split_method, value="chunks", command=self.update_ui).grid(row=5, column=0, columnspan=3, sticky=tk.W)
        
        # Page ranges input (for page ranges method)
        self.ranges_frame = ttk.Frame(main_frame)
        self.ranges_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        self.ranges_frame.columnconfigure(1, weight=1)
        
        ttk.Label(self.ranges_frame, text="Page ranges (e.g., 1-5, 7-10, 15):").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.ranges_entry = ttk.Entry(self.ranges_frame, width=40)
        self.ranges_entry.grid(row=0, column=1, sticky=(tk.W, tk.E))
        
        # Chunk size input (for chunks method)
        self.chunk_frame = ttk.Frame(main_frame)
        self.chunk_frame.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Label(self.chunk_frame, text="Pages per chunk:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.chunk_size = tk.StringVar(value="5")
        chunk_spinbox = ttk.Spinbox(self.chunk_frame, from_=1, to=100, textvariable=self.chunk_size, width=10)
        chunk_spinbox.grid(row=0, column=1, sticky=tk.W)
        
        # Output directory selection
        ttk.Label(main_frame, text="Output Directory:", font=("Arial", 12, "bold")).grid(row=8, column=0, columnspan=3, sticky=tk.W, pady=(20, 10))
        
        self.output_label = ttk.Label(main_frame, text="Same as input file", foreground="gray")
        self.output_label.grid(row=9, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=(0, 10))
        
        ttk.Button(main_frame, text="Choose Directory", command=self.select_output_dir).grid(row=9, column=2, sticky=tk.E)
        
        # Split button
        self.split_button = ttk.Button(main_frame, text="Split PDF", command=self.split_pdf, state="disabled")
        self.split_button.grid(row=10, column=0, columnspan=3, pady=(30, 10))
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=11, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="Ready to split PDF files", foreground="green")
        self.status_label.grid(row=12, column=0, columnspan=3, sticky=tk.W)
        
        self.output_dir = None
        self.update_ui()
    
    def update_ui(self):
        """Update UI based on selected splitting method"""
        method = self.split_method.get()
        
        if method == "pages":
            self.ranges_frame.grid()
            self.chunk_frame.grid_remove()
        elif method == "chunks":
            self.ranges_frame.grid_remove()
            self.chunk_frame.grid()
        else:  # individual
            self.ranges_frame.grid_remove()
            self.chunk_frame.grid_remove()
    
    def select_file(self):
        """Select PDF file to split"""
        file_path = filedialog.askopenfilename(
            title="Select PDF file",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if file_path:
            self.selected_file = file_path
            filename = os.path.basename(file_path)
            self.file_label.config(text=filename, foreground="black")
            self.split_button.config(state="normal")
            
            # Set default output directory to same as input file
            if not self.output_dir:
                self.output_dir = os.path.dirname(file_path)
                self.output_label.config(text=self.output_dir)
    
    def select_output_dir(self):
        """Select output directory"""
        directory = filedialog.askdirectory(title="Select output directory")
        if directory:
            self.output_dir = directory
            self.output_label.config(text=directory, foreground="black")
    
    def parse_page_ranges(self, ranges_str):
        """Parse page ranges string into list of (start, end) tuples"""
        ranges = []
        try:
            parts = ranges_str.split(',')
            for part in parts:
                part = part.strip()
                if '-' in part:
                    start, end = map(int, part.split('-'))
                    ranges.append((start, end))
                else:
                    page = int(part)
                    ranges.append((page, page))
            return ranges
        except ValueError:
            raise ValueError("Invalid page range format. Use format like: 1-5, 7-10, 15")
    
    def split_pdf(self):
        """Split the PDF file based on selected method"""
        if not self.selected_file:
            messagebox.showerror("Error", "Please select a PDF file first")
            return
        
        try:
            self.progress.start()
            self.status_label.config(text="Splitting PDF...", foreground="blue")
            self.root.update()
            
            with open(self.selected_file, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                total_pages = len(pdf_reader.pages)
                
                method = self.split_method.get()
                base_name = Path(self.selected_file).stem
                
                if method == "individual":
                    self.split_individual_pages(pdf_reader, base_name, total_pages)
                elif method == "chunks":
                    chunk_size = int(self.chunk_size.get())
                    self.split_into_chunks(pdf_reader, base_name, total_pages, chunk_size)
                elif method == "pages":
                    ranges_str = self.ranges_entry.get().strip()
                    if not ranges_str:
                        raise ValueError("Please enter page ranges")
                    ranges = self.parse_page_ranges(ranges_str)
                    self.split_by_ranges(pdf_reader, base_name, ranges, total_pages)
            
            self.progress.stop()
            self.status_label.config(text="PDF split successfully!", foreground="green")
            messagebox.showinfo("Success", f"PDF has been split successfully!\nOutput files saved to: {self.output_dir}")
            
        except Exception as e:
            self.progress.stop()
            self.status_label.config(text="Error occurred during splitting", foreground="red")
            messagebox.showerror("Error", f"Failed to split PDF: {str(e)}")
    
    def split_individual_pages(self, pdf_reader, base_name, total_pages):
        """Split PDF into individual pages"""
        for i in range(total_pages):
            pdf_writer = PyPDF2.PdfWriter()
            pdf_writer.add_page(pdf_reader.pages[i])
            
            output_filename = f"{base_name}_page_{i+1}.pdf"
            output_path = os.path.join(self.output_dir, output_filename)
            
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)
    
    def split_into_chunks(self, pdf_reader, base_name, total_pages, chunk_size):
        """Split PDF into chunks of specified size"""
        chunk_num = 1
        for i in range(0, total_pages, chunk_size):
            pdf_writer = PyPDF2.PdfWriter()
            
            end_page = min(i + chunk_size, total_pages)
            for page_num in range(i, end_page):
                pdf_writer.add_page(pdf_reader.pages[page_num])
            
            output_filename = f"{base_name}_chunk_{chunk_num}_pages_{i+1}-{end_page}.pdf"
            output_path = os.path.join(self.output_dir, output_filename)
            
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)
            
            chunk_num += 1
    
    def split_by_ranges(self, pdf_reader, base_name, ranges, total_pages):
        """Split PDF by specified page ranges"""
        for i, (start, end) in enumerate(ranges):
            if start < 1 or end > total_pages or start > end:
                raise ValueError(f"Invalid page range: {start}-{end}. PDF has {total_pages} pages.")
            
            pdf_writer = PyPDF2.PdfWriter()
            
            for page_num in range(start - 1, end):  # Convert to 0-based indexing
                pdf_writer.add_page(pdf_reader.pages[page_num])
            
            if start == end:
                output_filename = f"{base_name}_page_{start}.pdf"
            else:
                output_filename = f"{base_name}_pages_{start}-{end}.pdf"
            
            output_path = os.path.join(self.output_dir, output_filename)
            
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)


def main():
    root = tk.Tk()
    app = PDFSplitterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

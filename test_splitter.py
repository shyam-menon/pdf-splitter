#!/usr/bin/env python3
"""
Test script for PDF Splitter - Creates a sample PDF and demonstrates splitting functionality
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
import subprocess
import sys


def create_sample_pdf(filename="sample_document.pdf", num_pages=10):
    """Create a sample PDF with multiple pages for testing"""
    try:
        # Create a simple PDF with multiple pages
        c = canvas.Canvas(filename, pagesize=letter)
        width, height = letter
        
        for page_num in range(1, num_pages + 1):
            # Add title
            c.setFont("Helvetica-Bold", 24)
            c.drawString(50, height - 100, f"Page {page_num}")
            
            # Add some content
            c.setFont("Helvetica", 12)
            c.drawString(50, height - 150, f"This is the content of page {page_num}.")
            c.drawString(50, height - 170, f"Lorem ipsum dolor sit amet, consectetur adipiscing elit.")
            c.drawString(50, height - 190, f"Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")
            
            # Add page number at bottom
            c.setFont("Helvetica", 10)
            c.drawString(width - 100, 30, f"Page {page_num} of {num_pages}")
            
            c.showPage()
        
        c.save()
        print(f"Created sample PDF: {filename} with {num_pages} pages")
        return True
        
    except ImportError:
        print("Warning: reportlab not installed. Creating a minimal PDF with PyPDF2...")
        return create_minimal_pdf(filename, num_pages)
    except Exception as e:
        print(f"Error creating PDF: {e}")
        return False


def create_minimal_pdf(filename="sample_document.pdf", num_pages=3):
    """Create a minimal PDF without reportlab dependency"""
    # This is a very basic PDF creation - just for testing
    # In a real scenario, you'd want to use a proper PDF library
    pdf_content = """%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj
2 0 obj
<< /Type /Pages /Kids [3 0 R] /Count 1 >>
endobj
3 0 obj
<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] >>
endobj
xref
0 4
0000000000 65535 f 
0000000009 00000 n 
0000000058 00000 n 
0000000115 00000 n 
trailer
<< /Size 4 /Root 1 0 R >>
startxref
178
%%EOF"""
    
    try:
        with open(filename, 'w') as f:
            f.write(pdf_content)
        print(f"Created minimal test PDF: {filename}")
        return True
    except Exception as e:
        print(f"Error creating minimal PDF: {e}")
        return False


def test_cli_functionality():
    """Test the CLI functionality with the sample PDF"""
    sample_file = "sample_document.pdf"
    
    if not os.path.exists(sample_file):
        print("Creating sample PDF for testing...")
        if not create_sample_pdf(sample_file, 10):
            print("Failed to create sample PDF. Skipping tests.")
            return
    
    python_exe = "C:/Code/Personal/PDF split/.venv/Scripts/python.exe"
    cli_script = "pdf_splitter_cli.py"
    
    print("\n" + "="*50)
    print("Testing PDF Splitter CLI Functionality")
    print("="*50)
    
    # Test 1: Get PDF info
    print("\n1. Testing PDF info command:")
    try:
        result = subprocess.run([python_exe, cli_script, sample_file, "--info"], 
                              capture_output=True, text=True)
        print(result.stdout)
    except Exception as e:
        print(f"Error running info command: {e}")
    
    # Test 2: Split into individual pages (first 3 pages only for demo)
    print("\n2. Testing individual page splitting:")
    try:
        # Create a smaller test file for individual page demo
        create_sample_pdf("small_sample.pdf", 3)
        result = subprocess.run([python_exe, cli_script, "small_sample.pdf", "--individual"], 
                              capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
    except Exception as e:
        print(f"Error running individual split: {e}")
    
    # Test 3: Split into chunks
    print("\n3. Testing chunk splitting (3 pages per chunk):")
    try:
        result = subprocess.run([python_exe, cli_script, sample_file, "--chunks", "3"], 
                              capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
    except Exception as e:
        print(f"Error running chunk split: {e}")
    
    # Test 4: Split by ranges
    print("\n4. Testing range splitting (pages 1-3, 5-7):")
    try:
        result = subprocess.run([python_exe, cli_script, sample_file, "--ranges", "1-3,5-7"], 
                              capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
    except Exception as e:
        print(f"Error running range split: {e}")
    
    print("\n" + "="*50)
    print("Testing completed!")
    print("Check the current directory for the generated split PDF files.")
    print("="*50)


def main():
    """Main function to run tests"""
    print("PDF Splitter Test Script")
    print("This script will create a sample PDF and test the splitting functionality.")
    
    response = input("\nDo you want to run the tests? (y/n): ").lower()
    if response in ['y', 'yes']:
        test_cli_functionality()
    else:
        print("Tests cancelled.")
    
    print("\nTo manually test the GUI application, run:")
    print("python pdf_splitter.py")
    print("\nOr use the batch file:")
    print("run_gui.bat")


if __name__ == "__main__":
    main()

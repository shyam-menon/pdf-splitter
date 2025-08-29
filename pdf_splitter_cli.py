#!/usr/bin/env python3
"""
PDF Splitter CLI - Command Line Interface for splitting PDF files
"""

import argparse
import PyPDF2
import os
import sys
from pathlib import Path


def parse_page_ranges(ranges_str):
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
        raise ValueError("Invalid page range format. Use format like: 1-5,7-10,15")


def split_individual_pages(pdf_path, output_dir):
    """Split PDF into individual pages"""
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        total_pages = len(pdf_reader.pages)
        base_name = Path(pdf_path).stem
        
        print(f"Splitting {total_pages} pages into individual files...")
        
        for i in range(total_pages):
            pdf_writer = PyPDF2.PdfWriter()
            pdf_writer.add_page(pdf_reader.pages[i])
            
            output_filename = f"{base_name}_page_{i+1}.pdf"
            output_path = os.path.join(output_dir, output_filename)
            
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)
            
            print(f"Created: {output_filename}")


def split_into_chunks(pdf_path, output_dir, chunk_size):
    """Split PDF into chunks of specified size"""
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        total_pages = len(pdf_reader.pages)
        base_name = Path(pdf_path).stem
        
        print(f"Splitting {total_pages} pages into chunks of {chunk_size} pages...")
        
        chunk_num = 1
        for i in range(0, total_pages, chunk_size):
            pdf_writer = PyPDF2.PdfWriter()
            
            end_page = min(i + chunk_size, total_pages)
            for page_num in range(i, end_page):
                pdf_writer.add_page(pdf_reader.pages[page_num])
            
            output_filename = f"{base_name}_chunk_{chunk_num}_pages_{i+1}-{end_page}.pdf"
            output_path = os.path.join(output_dir, output_filename)
            
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)
            
            print(f"Created: {output_filename}")
            chunk_num += 1


def split_by_ranges(pdf_path, output_dir, ranges_str):
    """Split PDF by specified page ranges"""
    ranges = parse_page_ranges(ranges_str)
    
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        total_pages = len(pdf_reader.pages)
        base_name = Path(pdf_path).stem
        
        print(f"Splitting PDF by ranges: {ranges_str}")
        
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
            
            output_path = os.path.join(output_dir, output_filename)
            
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)
            
            print(f"Created: {output_filename}")


def get_pdf_info(pdf_path):
    """Get basic information about the PDF"""
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            total_pages = len(pdf_reader.pages)
            
            print(f"PDF Information:")
            print(f"  File: {os.path.basename(pdf_path)}")
            print(f"  Total pages: {total_pages}")
            
            # Try to get metadata
            if pdf_reader.metadata:
                print(f"  Title: {pdf_reader.metadata.get('/Title', 'N/A')}")
                print(f"  Author: {pdf_reader.metadata.get('/Author', 'N/A')}")
            
            return total_pages
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(
        description="Split PDF files into multiple files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Split into individual pages
  python pdf_splitter_cli.py input.pdf --individual
  
  # Split into chunks of 5 pages each
  python pdf_splitter_cli.py input.pdf --chunks 5
  
  # Split by specific page ranges
  python pdf_splitter_cli.py input.pdf --ranges "1-5,10-15,20"
  
  # Get PDF information
  python pdf_splitter_cli.py input.pdf --info
  
  # Specify output directory
  python pdf_splitter_cli.py input.pdf --individual --output ./split_files/
        """
    )
    
    parser.add_argument('pdf_file', help='Path to the PDF file to split')
    parser.add_argument('--output', '-o', help='Output directory (default: same as input file)')
    parser.add_argument('--individual', action='store_true', help='Split into individual pages')
    parser.add_argument('--chunks', type=int, metavar='N', help='Split into chunks of N pages')
    parser.add_argument('--ranges', help='Split by page ranges (e.g., "1-5,7-10,15")')
    parser.add_argument('--info', action='store_true', help='Show PDF information only')
    
    args = parser.parse_args()
    
    # Check if PDF file exists
    if not os.path.exists(args.pdf_file):
        print(f"Error: PDF file '{args.pdf_file}' not found.")
        sys.exit(1)
    
    # Show PDF info if requested
    if args.info:
        get_pdf_info(args.pdf_file)
        return
    
    # Check if at least one splitting method is specified
    if not any([args.individual, args.chunks, args.ranges]):
        print("Error: Please specify a splitting method (--individual, --chunks, or --ranges)")
        print("Use --help for more information.")
        sys.exit(1)
    
    # Check if multiple methods are specified
    methods_count = sum([bool(args.individual), bool(args.chunks), bool(args.ranges)])
    if methods_count > 1:
        print("Error: Please specify only one splitting method at a time.")
        sys.exit(1)
    
    # Set output directory
    if args.output:
        output_dir = args.output
        os.makedirs(output_dir, exist_ok=True)
    else:
        output_dir = os.path.dirname(os.path.abspath(args.pdf_file))
    
    print(f"Input file: {args.pdf_file}")
    print(f"Output directory: {output_dir}")
    print()
    
    try:
        if args.individual:
            split_individual_pages(args.pdf_file, output_dir)
        elif args.chunks:
            split_into_chunks(args.pdf_file, output_dir, args.chunks)
        elif args.ranges:
            split_by_ranges(args.pdf_file, output_dir, args.ranges)
        
        print(f"\nSplitting completed successfully!")
        print(f"Output files saved to: {output_dir}")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

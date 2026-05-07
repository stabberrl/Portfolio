#!/usr/bin/env python3
"""
File Organizer Script
Organizes files in a folder by moving them into subfolders categorized by file extension.
"""

import os
import sys
import shutil
import argparse


def get_category(extension):
    """
    Determine the category folder based on file extension.
    
    Args:
        extension: File extension (without the dot, lowercase)
        
    Returns:
        Category folder name for the file extension
    """
    # Define extension categories
    image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'}
    document_extensions = {'.pdf', '.docx', '.doc', '.txt', '.md', '.xlsx', '.pptx', '.csv'}
    video_extensions = {'.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv'}
    
    # Check which category the extension belongs to
    if extension in image_extensions:
        return 'images'
    elif extension in document_extensions:
        return 'documents'
    elif extension in video_extensions:
        return 'videos'
    else:
        return 'other'


def organize_files(folder_path):
    """
    Organize files in the given folder by moving them into category subfolders.
    
    Args:
        folder_path: Path to the folder containing files to organize
        
    Returns:
        Dictionary with counts of files moved to each category
    """
    # Initialize counters for each category
    counts = {
        'images': 0,
        'documents': 0,
        'videos': 0,
        'other': 0
    }
    
    # Create category subfolders if they don't exist
    for category in counts.keys():
        category_path = os.path.join(folder_path, category)
        if not os.path.exists(category_path):
            try:
                os.makedirs(category_path)
            except PermissionError:
                print(f"Error: Permission denied creating folder '{category}' in {folder_path}")
                raise
            except Exception as e:
                print(f"Error creating folder '{category}': {e}")
                raise
    
    # Process each file in the folder
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        
        # Skip directories (only process files)
        if os.path.isdir(file_path):
            continue
        
        # Get file extension (lowercase for case-insensitive matching)
        _, extension = os.path.splitext(filename)
        extension = extension.lower()
        
        # Determine the category for this file
        category = get_category(extension)
        
        # Build source and destination paths
        source_path = file_path
        dest_folder = os.path.join(folder_path, category)
        dest_path = os.path.join(dest_folder, filename)
        
        # Handle filename conflicts by adding a number suffix
        if os.path.exists(dest_path):
            base_name, ext = os.path.splitext(filename)
            counter = 1
            while os.path.exists(os.path.join(dest_folder, f"{base_name}_{counter}{ext}")):
                counter += 1
            filename = f"{base_name}_{counter}{ext}"
            dest_path = os.path.join(dest_folder, filename)
        
        # Move the file to the appropriate category folder
        try:
            shutil.move(source_path, dest_path)
            counts[category] += 1
            print(f"Moved: {filename} -> {category}/")
        except PermissionError:
            print(f"Error: Permission denied moving '{filename}'")
        except FileNotFoundError:
            print(f"Error: File not found '{filename}'")
        except Exception as e:
            print(f"Error moving '{filename}': {e}")
    
    return counts


def main():
    """
    Main function to parse arguments and execute the file organization.
    """
    # Set up command-line argument parser
    parser = argparse.ArgumentParser(
        description='Organize files in a folder by file extension categories.'
    )
    parser.add_argument(
        'folder_path',
        type=str,
        help='Path to the folder containing files to organize'
    )
    
    # Parse command-line arguments
    args = parser.parse_args()
    folder_path = args.folder_path
    
    # Validate that the folder path exists and is a directory
    if not os.path.exists(folder_path):
        print(f"Error: Folder path does not exist: {folder_path}")
        sys.exit(1)
    
    if not os.path.isdir(folder_path):
        print(f"Error: Path is not a directory: {folder_path}")
        sys.exit(1)
    
    # Check if we have read/write permissions for the folder
    if not os.access(folder_path, os.R_OK | os.W_OK):
        print(f"Error: Insufficient permissions for folder: {folder_path}")
        sys.exit(1)
    
    print(f"Organizing files in: {folder_path}")
    print("-" * 50)
    
    # Organize the files and get counts
    try:
        counts = organize_files(folder_path)
    except Exception as e:
        print(f"Error during file organization: {e}")
        sys.exit(1)
    
    # Print summary of files moved
    print("-" * 50)
    print("Summary:")
    total = 0
    for category, count in counts.items():
        print(f"  {category.capitalize()}: {count} file(s)")
        total += count
    
    print(f"  Total: {total} file(s) moved")
    print("-" * 50)
    
    if total == 0:
        print("No files were moved. Folder may already be organized or empty.")
    else:
        print("File organization complete!")


if __name__ == '__main__':
    main()

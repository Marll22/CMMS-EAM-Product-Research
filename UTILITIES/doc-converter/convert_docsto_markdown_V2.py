#!/usr/bin/env python3
"""
Convert all MS Office files (DOCX, XLSX, PPTX) in the Amtrak RFP folder to LLM-ready markdown.

This script processes all Office documents and converts them to markdown format
for easy consumption by LLMs when answering RFP questions.

REQUIREMENTS:
- Python 3.9 or higher
- docling package installed (pip install docling)

If you get a Python version error, please install Python 3.9+ or use the docling CLI directly.
"""

import logging
import sys
from pathlib import Path
from typing import List

# Add docling to path if running from local repo
script_dir = Path(__file__).parent.resolve()
docling_dir = script_dir / "docling"
if docling_dir.exists():
    sys.path.insert(0, str(docling_dir))

try:
    from docling.document_converter import DocumentConverter
    from docling.datamodel.base_models import ConversionStatus
except ImportError as e:
    print(f"ERROR: Could not import docling. {e}")
    print("\nPlease install docling:")
    print("  pip install docling")
    print("\nOr if using Python < 3.9, please upgrade to Python 3.9+")
    print("Docling requires Python 3.9 or higher.")
    sys.exit(1)

# Check Python version
if sys.version_info < (3, 9):
    print(f"ERROR: Python 3.9+ required, but you have Python {sys.version_info.major}.{sys.version_info.minor}")
    print("\nPlease upgrade Python or use the docling CLI:")
    print("  docling <input_file> -o <output_file>.md")
    sys.exit(1)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
_log = logging.getLogger(__name__)


def find_office_files(root_dir: Path, exclude_dirs: List[str] = None) -> List[Path]:
    """
    Find all DOCX, XLSX, and PPTX files in the directory tree.
    
    Args:
        root_dir (Path): Root directory to search.
        exclude_dirs (List[str]): List of directory names to exclude.
        
    Returns:
        List[Path]: List of found Office file paths.
    """
    if exclude_dirs is None:
        exclude_dirs = ['docling', '__pycache__', '.git', 'rfp_documents_markdown']
    
    office_files = []
    office_extensions = {'.docx', '.xlsx', '.pptx'}
    
    for file_path in root_dir.rglob('*'):
        # Skip excluded directories
        if any(excluded in file_path.parts for excluded in exclude_dirs):
            continue
        
        if file_path.suffix.lower() in office_extensions:
            office_files.append(file_path)
    
    return sorted(office_files)


def convert_files_to_markdown(
    input_files: List[Path],
    output_dir: Path,
    converter: DocumentConverter,
    root_dir: Path
) -> dict:
    """
    Convert all input files to markdown format.
    
    Args:
        input_files (List[Path]): List of input file paths.
        output_dir (Path): Output directory for converted files.
        converter (DocumentConverter): Docling document converter instance.
        root_dir (Path): Root directory for calculating relative paths.
        
    Returns:
        dict: Statistics about the conversion process.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    
    stats = {
        'total': len(input_files),
        'success': 0,
        'partial': 0,
        'failed': 0,
        'failed_files': []
    }
    
    _log.info(f"Starting conversion of {stats['total']} files...")
    
    # Convert all files
    conv_results = converter.convert_all(
        input_files,
        raises_on_error=False  # Continue processing even if some fail
    )
    
    # Process results
    for conv_res in conv_results:
        input_file = conv_res.input.file
        file_stem = input_file.stem
        
        # Create output path preserving directory structure
        # Get relative path from root_dir to maintain subdirectory structure
        try:
            rel_path = input_file.relative_to(root_dir)
            output_path = output_dir / rel_path.with_suffix('.md')
            output_path.parent.mkdir(parents=True, exist_ok=True)
        except ValueError:
            # If file is not under root_dir, just use filename
            output_path = output_dir / f"{file_stem}.md"
            output_dir.mkdir(parents=True, exist_ok=True)
        
        if conv_res.status == ConversionStatus.SUCCESS:
            try:
                # Export to markdown
                markdown_content = conv_res.document.export_to_markdown()
                
                # Write to file
                with output_path.open('w', encoding='utf-8') as f:
                    f.write(f"# {file_stem}\n\n")
                    f.write(f"**Source File:** `{input_file.name}`\n\n")
                    f.write("---\n\n")
                    f.write(markdown_content)
                
                stats['success'] += 1
                _log.info(f"✓ Converted: {input_file.name} -> {output_path}")
                
            except Exception as e:
                _log.error(f"✗ Error exporting {input_file.name}: {e}")
                stats['failed'] += 1
                stats['failed_files'].append(str(input_file))
                
        elif conv_res.status == ConversionStatus.PARTIAL_SUCCESS:
            try:
                # Still export what we can
                markdown_content = conv_res.document.export_to_markdown()
                
                with output_path.open('w', encoding='utf-8') as f:
                    f.write(f"# {file_stem}\n\n")
                    f.write(f"**Source File:** `{input_file.name}`\n\n")
                    f.write("**Note:** This conversion had partial success. Some content may be missing.\n\n")
                    f.write("**Errors encountered:**\n")
                    for error in conv_res.errors:
                        f.write(f"- {error.error_message}\n")
                    f.write("\n---\n\n")
                    f.write(markdown_content)
                
                stats['partial'] += 1
                _log.warning(f"⚠ Partially converted: {input_file.name} -> {output_path}")
                
            except Exception as e:
                _log.error(f"✗ Error exporting partially converted {input_file.name}: {e}")
                stats['failed'] += 1
                stats['failed_files'].append(str(input_file))
                
        else:
            stats['failed'] += 1
            stats['failed_files'].append(str(input_file))
            error_msgs = [err.error_message for err in conv_res.errors] if conv_res.errors else ["Unknown error"]
            _log.error(f"✗ Failed to convert: {input_file.name}")
            for err_msg in error_msgs:
                _log.error(f"  Error: {err_msg}")
    
    return stats


def main():
    """Main conversion function."""
    # Set up paths
    script_dir = Path(__file__).parent.resolve()
    root_dir = script_dir
    output_dir = script_dir / "rfp_documents_markdown"
    
    _log.info(f"Root directory: {root_dir}")
    _log.info(f"Output directory: {output_dir}")
    
    # Find all Office files
    office_files = find_office_files(root_dir)
    
    if not office_files:
        _log.warning("No Office files found to convert!")
        return
    
    _log.info(f"Found {len(office_files)} Office files to convert:")
    for f in office_files:
        _log.info(f"  - {f}")
    
    # Initialize converter
    _log.info("Initializing DocumentConverter...")
    converter = DocumentConverter()
    
    # Convert files
    stats = convert_files_to_markdown(office_files, output_dir, converter, root_dir)
    
    # Print summary
    _log.info("\n" + "="*60)
    _log.info("CONVERSION SUMMARY")
    _log.info("="*60)
    _log.info(f"Total files: {stats['total']}")
    _log.info(f"Successfully converted: {stats['success']}")
    _log.info(f"Partially converted: {stats['partial']}")
    _log.info(f"Failed: {stats['failed']}")
    _log.info(f"Output directory: {output_dir}")
    
    if stats['failed_files']:
        _log.warning("\nFailed files:")
        for failed_file in stats['failed_files']:
            _log.warning(f"  - {failed_file}")
    
    if stats['failed'] > 0:
        _log.warning(f"\n⚠ {stats['failed']} file(s) failed to convert. Check logs above for details.")
        sys.exit(1)
    else:
        _log.info("\n✓ All files converted successfully!")


if __name__ == "__main__":
    main()


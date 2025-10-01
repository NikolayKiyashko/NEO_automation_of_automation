"""
NEO Parser - Document Parser Module
"""

import os
from typing import Dict, Any, List, Optional
from pathlib import Path
import PyPDF2
import pdfplumber
from docx import Document
import openpyxl
import json


class DocumentParser:
    """Parser for various document formats"""

    def __init__(self):
        """Initialize document parser"""
        self.supported_formats = {
            ".pdf": self._parse_pdf,
            ".docx": self._parse_docx,
            ".doc": self._parse_docx,  # Will try to parse as docx
            ".xlsx": self._parse_excel,
            ".xls": self._parse_excel,
            ".csv": self._parse_csv,
            ".txt": self._parse_text,
            ".md": self._parse_markdown,
        }

    def parse_document(self, file_path: str) -> Dict[str, Any]:
        """
        Parse document based on file extension
        """
        try:
            file_path = Path(file_path)

            if not file_path.exists():
                return {
                    "status": "error",
                    "error": f"File not found: {file_path}",
                    "file_path": str(file_path),
                }

            file_extension = file_path.suffix.lower()

            if file_extension not in self.supported_formats:
                return {
                    "status": "error",
                    "error": f"Unsupported file format: {file_extension}",
                    "supported_formats": list(self.supported_formats.keys()),
                }

            # Parse document
            parser_func = self.supported_formats[file_extension]
            result = parser_func(file_path)

            # Add metadata
            result["metadata"] = {
                "file_path": str(file_path),
                "file_name": file_path.name,
                "file_size": file_path.stat().st_size,
                "file_extension": file_extension,
                "status": "success",
            }

            return result

        except Exception as e:
            return {"status": "error", "error": str(e), "file_path": str(file_path)}

    def _parse_pdf(self, file_path: Path) -> Dict[str, Any]:
        """Parse PDF document"""
        try:
            # Try with pdfplumber first (better for complex PDFs)
            with pdfplumber.open(file_path) as pdf:
                text_content = []
                tables = []

                for page_num, page in enumerate(pdf.pages):
                    # Extract text
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append({"page": page_num + 1, "text": page_text})

                    # Extract tables
                    page_tables = page.extract_tables()
                    for table_num, table in enumerate(page_tables):
                        if table:
                            tables.append(
                                {
                                    "page": page_num + 1,
                                    "table": table_num + 1,
                                    "data": table,
                                }
                            )

                return {
                    "status": "success",
                    "type": "pdf",
                    "text_content": text_content,
                    "tables": tables,
                    "total_pages": len(pdf.pages),
                }

        except Exception as e:
            # Fallback to PyPDF2
            try:
                with open(file_path, "rb") as file:
                    pdf_reader = PyPDF2.PdfReader(file)
                    text_content = []

                    for page_num, page in enumerate(pdf_reader.pages):
                        page_text = page.extract_text()
                        if page_text:
                            text_content.append(
                                {"page": page_num + 1, "text": page_text}
                            )

                    return {
                        "status": "success",
                        "type": "pdf",
                        "text_content": text_content,
                        "tables": [],
                        "total_pages": len(pdf_reader.pages),
                        "parser": "PyPDF2",
                    }
            except Exception as e2:
                return {
                    "status": "error",
                    "error": f"Failed to parse PDF: {str(e2)}",
                    "type": "pdf",
                }

    def _parse_docx(self, file_path: Path) -> Dict[str, Any]:
        """Parse Word document"""
        try:
            doc = Document(file_path)

            # Extract text content
            paragraphs = []
            for para in doc.paragraphs:
                if para.text.strip():
                    paragraphs.append(
                        {
                            "text": para.text,
                            "style": para.style.name if para.style else "Normal",
                        }
                    )

            # Extract tables
            tables = []
            for table_num, table in enumerate(doc.tables):
                table_data = []
                for row in table.rows:
                    row_data = []
                    for cell in row.cells:
                        row_data.append(cell.text.strip())
                    table_data.append(row_data)

                if table_data:
                    tables.append({"table": table_num + 1, "data": table_data})

            # Extract headers
            headers = []
            for para in doc.paragraphs:
                if para.style.name.startswith("Heading"):
                    headers.append(
                        {
                            "level": (
                                int(para.style.name.split()[-1])
                                if para.style.name.split()[-1].isdigit()
                                else 1
                            ),
                            "text": para.text.strip(),
                        }
                    )

            return {
                "status": "success",
                "type": "docx",
                "paragraphs": paragraphs,
                "tables": tables,
                "headers": headers,
                "total_paragraphs": len(paragraphs),
            }

        except Exception as e:
            return {
                "status": "error",
                "error": f"Failed to parse DOCX: {str(e)}",
                "type": "docx",
            }

    def _parse_excel(self, file_path: Path) -> Dict[str, Any]:
        """Parse Excel document"""
        try:
            workbook = openpyxl.load_workbook(file_path)

            sheets = []
            for sheet_name in workbook.sheetnames:
                sheet = workbook[sheet_name]

                # Extract data
                sheet_data = []
                for row in sheet.iter_rows(values_only=True):
                    if any(cell is not None for cell in row):
                        sheet_data.append(list(row))

                # Extract headers (first row)
                headers = sheet_data[0] if sheet_data else []

                # Extract data rows
                data_rows = sheet_data[1:] if len(sheet_data) > 1 else []

                sheets.append(
                    {
                        "name": sheet_name,
                        "headers": headers,
                        "data": data_rows,
                        "total_rows": len(data_rows),
                        "total_columns": len(headers) if headers else 0,
                    }
                )

            return {
                "status": "success",
                "type": "excel",
                "sheets": sheets,
                "total_sheets": len(sheets),
            }

        except Exception as e:
            return {
                "status": "error",
                "error": f"Failed to parse Excel: {str(e)}",
                "type": "excel",
            }

    def _parse_csv(self, file_path: Path) -> Dict[str, Any]:
        """Parse CSV document"""
        try:
            import csv

            with open(file_path, "r", encoding="utf-8") as file:
                csv_reader = csv.reader(file)
                rows = list(csv_reader)

            if not rows:
                return {
                    "status": "success",
                    "type": "csv",
                    "headers": [],
                    "data": [],
                    "total_rows": 0,
                }

            headers = rows[0] if rows else []
            data = rows[1:] if len(rows) > 1 else []

            return {
                "status": "success",
                "type": "csv",
                "headers": headers,
                "data": data,
                "total_rows": len(data),
            }

        except Exception as e:
            return {
                "status": "error",
                "error": f"Failed to parse CSV: {str(e)}",
                "type": "csv",
            }

    def _parse_text(self, file_path: Path) -> Dict[str, Any]:
        """Parse text document"""
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            # Split into lines
            lines = content.split("\n")

            # Extract potential headers (lines that look like headers)
            headers = []
            for i, line in enumerate(lines):
                line = line.strip()
                if line and (
                    line.isupper() or line.startswith("#") or line.endswith(":")
                ):
                    headers.append({"line": i + 1, "text": line})

            return {
                "status": "success",
                "type": "text",
                "content": content,
                "lines": lines,
                "headers": headers,
                "total_lines": len(lines),
            }

        except Exception as e:
            return {
                "status": "error",
                "error": f"Failed to parse text file: {str(e)}",
                "type": "text",
            }

    def _parse_markdown(self, file_path: Path) -> Dict[str, Any]:
        """Parse Markdown document"""
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            lines = content.split("\n")

            # Extract headers
            headers = []
            for i, line in enumerate(lines):
                line = line.strip()
                if line.startswith("#"):
                    level = len(line) - len(line.lstrip("#"))
                    text = line.lstrip("# ").strip()
                    headers.append({"level": level, "text": text, "line": i + 1})

            # Extract links
            import re

            link_pattern = r"\[([^\]]+)\]\(([^)]+)\)"
            links = re.findall(link_pattern, content)

            # Extract code blocks
            code_blocks = []
            in_code_block = False
            current_block = []

            for i, line in enumerate(lines):
                if line.strip().startswith("```"):
                    if in_code_block:
                        code_blocks.append(
                            {
                                "start_line": i - len(current_block),
                                "end_line": i,
                                "content": "\n".join(current_block),
                            }
                        )
                        current_block = []
                    in_code_block = not in_code_block
                elif in_code_block:
                    current_block.append(line)

            return {
                "status": "success",
                "type": "markdown",
                "content": content,
                "headers": headers,
                "links": [{"text": text, "url": url} for text, url in links],
                "code_blocks": code_blocks,
                "total_lines": len(lines),
            }

        except Exception as e:
            return {
                "status": "error",
                "error": f"Failed to parse Markdown: {str(e)}",
                "type": "markdown",
            }

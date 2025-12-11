"""Small Excel utilities package.

Public API:
- read_excel(path, sheet_name=None)
- write_excel(df, path, engine='openpyxl')
- preview_excel(path, nrows=5, sheet_name=None)
- normalize_sheet_name(name)

This package prefers pandas for reading/writing Excel files but degrades
gracefully with informative errors when pandas or engines are missing.
"""

from .io import read_excel, write_excel, preview_excel, import_file
from .filters import apply_filters
from .convert import select_and_rename, export_to_excel
from .pipeline import list_columns, process_file, process_files
from .io import read_excel_efficient, stream_preview
from .utils import normalize_sheet_name

__all__ = [
    "read_excel",
    "write_excel",
    "preview_excel",
    "import_file",
    "apply_filters",
    "select_and_rename",
    "export_to_excel",
    "list_columns",
    "process_file",
    "process_files",
    "read_excel_efficient",
    "stream_preview",
    "normalize_sheet_name",
]

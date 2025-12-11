"""Small pure-Python utilities used by the package."""

import re


def normalize_sheet_name(name: str) -> str:
    """Return a safe Excel sheet name.

    Rules applied:
    - Trim whitespace
    - Replace spaces with underscores
    - Remove characters that Excel does not allow: : \\/?*[]
    - Truncate to 31 characters (Excel sheet name limit)
    """
    if name is None:
        return "Sheet1"
    s = str(name).strip()
    s = s.replace(" ", "_")
    s = re.sub(r"[:\\\\/?\*\[\]]+", "", s)
    if not s:
        return "Sheet1"
    # Excel sheet names max length is 31
    return s[:31]

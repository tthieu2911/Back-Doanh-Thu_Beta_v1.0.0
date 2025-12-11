"""Simple multi-tab GUI (PySimpleGUI) for the Back-Doanh-Thu workflow.

Tabs: Import | Filter | Convert | Export

This is intentionally small and focused on wiring the existing library code
(`excel_utils.import_file`, `excel_utils.read_excel`, `excel_utils.apply_filters`,
`excel_utils.select_and_rename`, `excel_utils.export_to_excel`) so the UI stays
thin and the business logic remains testable.

Run with:
    python -m gui.app

Install GUI deps first (recommended):
    pip install -r gui/requirements-gui.txt
"""
import traceback
from typing import List, Any, Tuple

try:
    import PySimpleGUI as sg
except Exception:  # pragma: no cover - GUI environment
    sg = None

from excel_utils import (
    import_file,
    read_excel,
    apply_filters,
    select_and_rename,
    export_to_excel,
)


def df_to_table_data(df) -> Tuple[List[str], List[List[Any]]]:
    """Return (headings, values) suitable for sg.Table from a pandas DataFrame."""
    if df is None:
        return [], []
    try:
        cols = list(df.columns)
        vals = df.head(20).astype(str).values.tolist()
        return cols, vals
    except Exception:
        return [], []


def _parse_in_list(s: str):
    # split comma-separated values and coerce types
    parts = [p.strip() for p in s.split(",") if p.strip() != ""]
    out: List[Any] = []
    for p in parts:
        # try int
        try:
            out.append(int(p))
            continue
        except Exception:
            pass
        try:
            out.append(float(p))
            continue
        except Exception:
            pass
        # boolean
        low = p.lower()
        if low in ("true", "false"):
            out.append(low == "true")
            continue
        out.append(p)
    return out


def _coerce_value_for_series(val: str, op: str, series):
    """Coerce a string value from the UI to an appropriate Python value for a series."""
    if op == "in":
        return _parse_in_list(val)
    # for isnull/notnull, value ignored
    if op in ("isnull", "notnull"):
        return None

    # Try to coerce to numeric if series is numeric
    try:
        import pandas as _pd

        if _pd.api.types.is_numeric_dtype(series.dtype):
            # try int then float
            try:
                return int(val)
            except Exception:
                try:
                    return float(val)
                except Exception:
                    return val
    except Exception:
        pass

    # fallback: return string
    return val


def build_window():
    sg.theme("SystemDefault")

    # Import tab layout
    import_layout = [
        [sg.Text("Select Excel file:")],
        [sg.Input(key="-FILE-", expand_x=True), sg.FileBrowse(file_types=(("Excel Files", "*.xlsx;*.xls"),))],
        [sg.Button("Load File", key="-LOAD-")],
        [sg.Text("Columns:")],
        [sg.Listbox(values=[], size=(40, 6), key="-COLUMNS-")],
        [sg.Text("Preview (first 20 rows):")],
        [
            sg.Table(
                values=[],
                headings=[],
                key="-PREVIEW-",
                auto_size_columns=True,
                display_row_numbers=False,
                num_rows=10,
            )
        ],
    ]

    # Filter tab layout
    filter_ops = [
        "==",
        "!=",
        ">",
        ">=",
        "<",
        "<=",
        "contains",
        "startswith",
        "endswith",
        "in",
        "isnull",
        "notnull",
    ]
    filter_layout = [
        [sg.Text("Column:")],
        [
            sg.Combo(values=[], key="-F_COL-", size=(30, 1)),
            sg.Text("Op:"),
            sg.Combo(values=filter_ops, key="-F_OP-", size=(12, 1)),
            sg.Text("Value:"),
            sg.Input(key="-F_VAL-"),
            sg.Button("Add Filter", key="-ADD-FILTER-"),
        ],
        [sg.Listbox(values=[], size=(80, 6), key="-FILTERS-")],
        [
            sg.Button("Apply Filters", key="-APPLY-FILTERS-"),
            sg.Button("Remove Selected Filter", key="-REMOVE-FILTER-"),
            sg.Button("Clear Filters", key="-CLEAR-FILTERS-"),
        ],
        [sg.Text("Filtered preview:")],
        [
            sg.Table(
                values=[],
                headings=[],
                key="-PREVIEW-FILTERED-",
                auto_size_columns=True,
                num_rows=10,
            )
        ],
    ]

    # Convert tab layout
    convert_layout = [
        [sg.Text("Source column:")],
        [
            sg.Combo(values=[], key="-S_COL-", size=(30, 1)),
            sg.Text("Destination name:"),
            sg.Input(key="-D_COL-"),
            sg.Button("Add Mapping", key="-ADD-MAPPING-"),
        ],
        [sg.Listbox(values=[], size=(80, 6), key="-MAPPINGS-")],
        [
            sg.Button("Apply Mapping", key="-APPLY-MAPPING-"),
            sg.Button("Remove Selected Mapping", key="-REMOVE-MAPPING-"),
            sg.Button("Clear Mappings", key="-CLEAR-MAPPINGS-"),
        ],
        [sg.Text("Converted preview:")],
        [
            sg.Table(
                values=[],
                headings=[],
                key="-PREVIEW-CONVERTED-",
                auto_size_columns=True,
                num_rows=10,
            )
        ],
    ]

    # Export tab layout
    export_layout = [
        [sg.Text("Output file:")],
        [sg.Input(key="-OUTFILE-", expand_x=True), sg.FileSaveAs(file_types=(("Excel Files", "*.xlsx"),))],
        [sg.Button("Export", key="-EXPORT-")],
        [sg.Text("Export summary:")],
        [sg.Multiline("", size=(80, 6), key="-EXPORT-SUM-", disabled=True)],
    ]

    layout = [
        [
            sg.TabGroup(
                [
                    [
                        sg.Tab("Import", import_layout),
                        sg.Tab("Filter", filter_layout),
                        sg.Tab("Convert", convert_layout),
                        sg.Tab("Export", export_layout),
                    ]
                ],
                key="-TABS-",
                expand_x=True,
                expand_y=True,
            )
        ]
    ]

    return sg.Window("Back Doanh Thu - Excel Utility", layout, resizable=True, finalize=True)


def run_app():
    if sg is None:
        print("PySimpleGUI is not installed. Install gui requirements: pip install -r gui/requirements-gui.txt")
        return

    window = build_window()

    state = {"df": None, "df_filtered": None, "df_converted": None, "columns": [], "filters": [], "mappings": []}

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Exit"):
            break

        try:
            if event == "-LOAD-":
                path = values.get("-FILE-")
                if not path:
                    sg.popup("Please choose a file")
                    continue
                # load full df for processing and also get preview/cols
                state["df"] = read_excel(path)
                cols, preview = import_file(path)
                state["columns"] = cols
                # Update UI lists and preview
                window["-COLUMNS-"].update(cols)
                h, v = df_to_table_data(preview)
                window["-PREVIEW-"].update(values=v, headings=h)
                # populate filter/convert column combos
                window["-F_COL-"].update(values=cols)
                window["-S_COL-"].update(values=cols)

            elif event == "-ADD-FILTER-":
                col = values.get("-F_COL-")
                op = values.get("-F_OP-")
                val = values.get("-F_VAL-")
                if not col or not op:
                    sg.popup("Choose column and operator")
                    continue
                # coerce value based on column dtype if possible
                series = None
                if state.get("df") is not None and col in state["df"].columns:
                    series = state["df"][col]
                if series is not None:
                    coerced = _coerce_value_for_series(val, op, series)
                else:
                    coerced = None if op in ("isnull", "notnull") else val
                spec = {"col": col, "op": op}
                if op not in ("isnull", "notnull"):
                    spec["value"] = coerced
                state["filters"].append(spec)
                window["-FILTERS-"].update([str(f) for f in state["filters"]])

            elif event == "-APPLY-FILTERS-":
                if state.get("df") is None:
                    sg.popup("No data loaded. Import a file first.")
                    continue
                state["df_filtered"] = apply_filters(state["df"], state["filters"])
                h, v = df_to_table_data(state["df_filtered"])
                window["-PREVIEW-FILTERED-"].update(values=v, headings=h)

            elif event == "-REMOVE-FILTER-":
                sel = values.get("-FILTERS-") or []
                if not sel:
                    sg.popup("Select a filter to remove")
                    continue
                # remove first selected
                idx = state["filters"].index(eval(sel[0]))
                state["filters"].pop(idx)
                window["-FILTERS-"].update([str(f) for f in state["filters"]])

            elif event == "-CLEAR-FILTERS-":
                state["filters"] = []
                state["df_filtered"] = None
                window["-FILTERS-"].update([])
                window["-PREVIEW-FILTERED-"].update(values=[], headings=[])

            elif event == "-ADD-MAPPING-":
                src = values.get("-S_COL-")
                dst = values.get("-D_COL-")
                if not src or not dst:
                    sg.popup("Select source column and destination name")
                    continue
                state["mappings"].append((src, dst))
                mapping_lines = [f"{s} -> {d}" for s, d in state["mappings"]]
                window["-MAPPINGS-"].update(mapping_lines)

            elif event == "-REMOVE-MAPPING-":
                sel = values.get("-MAPPINGS-") or []
                if not sel:
                    sg.popup("Select a mapping to remove")
                    continue
                idx = state["mappings"].index(tuple(sel[0].split(" -> ")))
                state["mappings"].pop(idx)
                window["-MAPPINGS-"].update([f"{s} -> {d}" for s, d in state["mappings"]])

            elif event == "-CLEAR-MAPPINGS-":
                state["mappings"] = []
                state["df_converted"] = None
                window["-MAPPINGS-"].update([])
                window["-PREVIEW-CONVERTED-"].update(values=[], headings=[])

            elif event == "-APPLY-MAPPING-":
                if state.get("df_filtered") is not None:
                    src_df = state["df_filtered"]
                else:
                    src_df = state.get("df")
                if src_df is None:
                    sg.popup("No data to convert. Import (and optionally filter) first.")
                    continue
                state["df_converted"] = select_and_rename(src_df, state["mappings"]) if state["mappings"] else src_df
                h, v = df_to_table_data(state["df_converted"])
                window["-PREVIEW-CONVERTED-"].update(values=v, headings=h)

            elif event == "-EXPORT-":
                out = values.get("-OUTFILE-")
                if not out:
                    sg.popup("Choose output file")
                    continue
                df_to_save = state.get("df_converted") or state.get("df_filtered") or state.get("df")
                if df_to_save is None:
                    sg.popup("No data to export")
                    continue
                export_to_excel(df_to_save, out)
                summary = (
                    f"Exported {out}\n"
                    f"Rows: {df_to_save.shape[0]}\n"
                    f"Cols: {len(df_to_save.columns)}"
                )
                window["-EXPORT-SUM-"].update(summary)

        except Exception as e:
            sg.popup_error("Error", e, traceback.format_exc())

    window.close()


if __name__ == "__main__":
    run_app()

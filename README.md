# 🌐 JSON and Excel Translation Automation

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square) ![pandas](https://img.shields.io/badge/pandas-Excel-150458?style=flat-square)

Translates a web app's text from **English to Malay** without anyone copying strings by hand. Nested JSON becomes one Excel sheet that translators can review, then turns back into JSON with the same structure.

## How it works

```mermaid
flowchart LR
    A[English JSON files] -->|json_to_excel.py| B[Excel sheet]
    B -->|auto_translate.py| C[Known phrases filled in]
    C -->|a person reviews| D[Final sheet]
    D -->|excel_to_json.py| E[Malay JSON files]
```

- **Keeps the structure:** `form.label.email` is flattened for Excel and rebuilt afterwards
- **Reuses translations:** common phrases come from a built-in English to Malay dictionary
- **Protects variables:** dictionary phrases keep placeholders such as `{{label}}`
- **Never leaves gaps:** missing translations fall back to English

## Example

| Key | English | Malay |
|:--|:--|:--|
| `button.save` | Save | Simpan |
| `form.label.password` | Password | Kata Laluan |

## Run it

```bash
pip install -r requirements.txt
cp examples/form.json .

python json_to_excel.py     # creates Translation_Master_Sheet.xlsx
python auto_translate.py    # creates Translation_Master_Filled.xlsx
python excel_to_json.py     # creates output_json_malay/
```

To run the test, use `pip install pytest` and then `pytest`.

`process_json.ps1` is an optional PowerShell helper that formats JSON files in bulk. It needs `jq.exe` in the same folder.

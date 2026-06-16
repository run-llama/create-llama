---
"@create-llama/llama-index-server": patch
---

fix: only strip the trailing extension when building the local LlamaCloud file name

`get_local_file_name` used `str.replace(file_ext, "")`, which removes every
occurrence of the extension string. For files whose stem also ends with the
extension (e.g. `report.pdf.pdf`) this corrupted the stem (`report` instead of
`report.pdf`). It now uses the root returned by `os.path.splitext`.

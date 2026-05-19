# Shabait Scrapper

A modern, npm-style PDF downloader for Shabait (Haddas Eritra) newspaper archives with beautiful terminal UI and continuous spinner animation.

## Features

- **NPM-style interface** - Beautiful terminal UI that mimics npm package installer
- **Continuous spinner animation** - Smooth rotating spinner during downloads  
- **Full color support** - Green progress bars, colored status messages
- **Real-time progress tracking** - Live download counter and file names
- **Robust error handling** - Timeout protection and detailed error reporting
- **Graceful fallbacks** - Works with or without color support
- **Download statistics** - Success/failure counts, total size, timing

## Preview

```
shabait-scrapper@1.0.0 downloading
├─ latest_downloaded_pdfs/
└─ 335 files

⠸ Downloading Files... (45/335) - haddas_eritra_15042025.pdf

[██████████████████████████░░░░░░░░░░░░░░░] 67% | 224/335 | completed

file WARN 3 PDFs had issues:
file WARN haddas_eritra_01012025.pdf: HTTP 404
file WARN haddas_eritra_02012025.pdf: ETIMEOUT

added 332 PDFs, failed 3 (45.2MB) in 167.3s

└─ D:\AI\research\shabait-scrapper\latest_downloaded_pdfs\
```

## Installation

1. **Clone or download** this folder
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage
```bash
python shabait-scrapper.py
```

### Configuration
Edit the script to customize:

```python
# Date range (edit lines 119-120)
start_date = datetime(2024, 9, 1)    # Start date
end_date = datetime(2024, 9, 2)      # End date

# Download folder (edit line 114)
download_folder = 'latest_downloaded_pdfs'

# Base URL (edit line 113)
base_url = 'http://50.7.16.234/hadas-eritrea'
```

## What it does

1. **Generates PDF URLs** for each date in the specified range
2. **Downloads PDFs** with format: `haddas_eritra_DDMMYYYY.pdf`
3. **Shows progress** with npm-style interface and spinning animation
4. **Handles errors** gracefully (timeouts, connection issues, 404s)
5. **Provides summary** with download statistics

## Technical Details

### Dependencies
- **requests** - HTTP requests for downloading PDFs
- **colorama** - Cross-platform terminal colors (optional)
- **threading** - Background spinner animation
- **datetime** - Date range generation

### Features
- **30-second timeout** per request
- **Continuous spinner** rotates every 100ms
- **Auto-creates** download directories
- **Color fallback** works without colorama
- **Progress tracking** with percentage and file counts

### Error Handling
- `ETIMEOUT` - Request timeout (30s)
- `ECONNREFUSED` - Connection refused
- `HTTP 404` - File not found
- `ERR: ...` - Other request/system errors

## Output Structure

```
shabait-scrapper/
├── shabait-scrapper.py          # Main script
├── requirements.txt             # Dependencies
├── README.md                   # This file
└── latest_downloaded_pdfs/     # Downloaded PDFs (auto-created)
    ├── haddas_eritra_01092024.pdf
    ├── haddas_eritra_02092024.pdf
    └── ...
```

## Customization

### Change Colors
```python
# Edit line 43 for spinner color
sys.stdout.write(f'\r{Fore.GREEN}{spinner}{Style.RESET_ALL} {message}')
                       ^^^^ Change to YELLOW, CYAN, etc.
```

### Adjust Speed
```python
# Edit line 48 for spinner rotation speed
time.sleep(0.1)  # Lower = faster, higher = slower
```

### Modify Messages
```python
# Edit lines 157, 193, etc. for custom messages
spinner_message = f"Downloading Files... ({i+1}/{len(pdf_urls)}) - {filename}"
```

## Troubleshooting

### No Colors Showing
- Install colorama: `pip install colorama`
- Script works without colors as fallback

### Downloads Failing
- Check internet connection
- Verify the base URL is accessible
- Some dates may not have PDFs available (404 errors are normal)

### Slow Downloads
- Adjust date range for fewer files
- Check network connection speed

## License

Free to use and modify for personal and educational purposes.

---

**Enjoy your npm-style PDF downloading experience!** 
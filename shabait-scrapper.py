import os
import requests
from datetime import datetime, timedelta
import time
import sys
import threading

# Try to import colorama, fallback if not available
try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
    HAS_COLOR = True
except ImportError:
    # Fallback class for when colorama is not available
    class MockColor:
        def __getattr__(self, name):
            return ""
    
    Fore = MockColor()
    Back = MockColor()
    Style = MockColor()
    HAS_COLOR = False

class NPMStyleProgress:
    def __init__(self, total, width=50):
        self.total = total
        self.current = 0
        self.width = width
        self.start_time = time.time()
        # NPM-style spinner characters
        self.spinner_chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        self.spinner_index = 0
        self.spinning = False
        self.spinner_thread = None
        
    def get_spinner(self):
        char = self.spinner_chars[self.spinner_index]
        self.spinner_index = (self.spinner_index + 1) % len(self.spinner_chars)
        return char
    
    def _spinner_worker(self, message):
        """Background thread to continuously rotate the spinner"""
        while self.spinning:
            spinner = self.get_spinner()
            if HAS_COLOR:
                sys.stdout.write(f'\r{Fore.GREEN}{spinner}{Style.RESET_ALL} {message}')
            else:
                sys.stdout.write(f'\r{spinner} {message}')
            sys.stdout.flush()
            time.sleep(0.1)  # Rotate every 100ms
    
    def start_spinner(self, message):
        """Start the continuous spinner animation"""
        self.spinning = True
        self.spinner_thread = threading.Thread(target=self._spinner_worker, args=(message,))
        self.spinner_thread.daemon = True
        self.spinner_thread.start()
    
    def stop_spinner(self):
        """Stop the spinner animation"""
        self.spinning = False
        if self.spinner_thread:
            self.spinner_thread.join(timeout=0.2)
        # Clear the line
        sys.stdout.write('\r' + ' ' * 60 + '\r')
        sys.stdout.flush()
        
    def update(self, description=""):
        # Calculate progress
        progress = self.current / self.total if self.total > 0 else 0
        filled_width = int(self.width * progress)
        
        # Create the green blocks (█ for filled, ░ for empty)
        if HAS_COLOR:
            bar = Fore.GREEN + '█' * filled_width + Style.RESET_ALL
            bar += Fore.BLACK + '░' * (self.width - filled_width) + Style.RESET_ALL
        else:
            bar = '█' * filled_width + '░' * (self.width - filled_width)
        
        # Format percentage
        percentage = int(progress * 100)
        
        # Clear line and print progress
        sys.stdout.write('\r')
        sys.stdout.write(f"[{bar}] {percentage}% | {self.current}/{self.total} | {description}")
        sys.stdout.flush()
        
    def increment(self, description=""):
        self.current += 1
        self.update(description)
        
    def finish(self):
        sys.stdout.write('\n')
        sys.stdout.flush()

def download_pdf(url, folder):
    try:
        filename = url.split('/')[-1]
        
        # Add timeout to prevent hanging
        response = requests.get(url, timeout=30)
        
        # Check if the response is valid (status code 200)
        if response.status_code == 200:
            pdf_name = os.path.join(folder, filename)
            
            # Save the PDF file
            with open(pdf_name, 'wb') as pdf_file:
                pdf_file.write(response.content)
                return True, filename, len(response.content)
        else:
            return False, filename, f"HTTP {response.status_code}"
    
    except requests.exceptions.Timeout:
        return False, filename, "ETIMEOUT"
    except requests.exceptions.ConnectionError:
        return False, filename, "ECONNREFUSED"
    except requests.exceptions.RequestException as e:
        return False, filename, f"ERR: {str(e)[:20]}"
    except Exception as e:
        return False, filename, f"ERR: {str(e)[:20]}"

def generate_pdf_urls(start_date, end_date, base_url):
    current_date = start_date
    pdf_urls = []

    while current_date <= end_date:
        date_str = current_date.strftime('%d%m%Y')
        pdf_url = f"{base_url}/haddas_eritra_{date_str}.pdf"
        pdf_urls.append(pdf_url)
        current_date += timedelta(days=1)
    
    return pdf_urls

if __name__ == '__main__':
    base_url = 'http://50.7.16.234/hadas-eritrea'  # Base URL
    download_folder = 'latest_downloaded_pdfs'  # Folder to save downloaded PDFs

    # Define the date range
    start_date = datetime(2024, 9, 1)
    end_date = datetime(2024, 9, 2)

    # Generate PDF URLs
    pdf_urls = generate_pdf_urls(start_date, end_date, base_url)

    # Create the download folder if it doesn't exist
    os.makedirs(download_folder, exist_ok=True)

    # NPM-style header
    print()
    if HAS_COLOR:
        print(f"{Fore.WHITE}{Style.BRIGHT}shabait-scrapper{Style.RESET_ALL}@1.0.0 downloading")
        print(f"{Fore.CYAN}├─ {download_folder}/{Style.RESET_ALL}")
        print(f"{Fore.CYAN}└─ {len(pdf_urls)} packages{Style.RESET_ALL}")
    else:
        print(f"shabait-scrapper@1.0.0 downloading")
        print(f"├─ {download_folder}/")
        print(f"└─ {len(pdf_urls)} files")
    print()

    # Statistics tracking
    successful_downloads = 0
    failed_downloads = 0
    total_size = 0
    warnings = []
    
    # Create NPM-style progress bar
    progress = NPMStyleProgress(len(pdf_urls))
    
    # Download each PDF with continuously spinning spinner
    for i, pdf_url in enumerate(pdf_urls):
        filename = pdf_url.split('/')[-1]
        
        # Start continuous spinner
        spinner_message = f"Downloading Files... ({i+1}/{len(pdf_urls)}) - {filename}"
        progress.start_spinner(spinner_message)
        
        success, result_filename, result = download_pdf(pdf_url, download_folder)
        
        # Stop spinner
        progress.stop_spinner()
        
        if success:
            successful_downloads += 1
            total_size += result
        else:
            failed_downloads += 1
            warnings.append(f"{result_filename}: {result}")
    
    # Show final progress bar
    progress.current = len(pdf_urls)
    progress.update("completed")
    progress.finish()
    
    # NPM-style completion messages
    print()
    if warnings:
        warning_color = Fore.YELLOW if HAS_COLOR else ""
        reset = Style.RESET_ALL if HAS_COLOR else ""
        print(f"{warning_color}file WARN{reset} {len(warnings)} PDFs had issues:")
        for warning in warnings[:5]:  # Show first 5 warnings
            print(f"{warning_color}file WARN{reset} {warning}")
        if len(warnings) > 5:
            print(f"{warning_color}file WARN{reset} ... and {len(warnings) - 5} more")
        print()
    
    # Calculate timing and size
    elapsed = time.time() - progress.start_time
    size_mb = total_size / (1024 * 1024) if total_size > 0 else 0
    
    # Final summary
    green = Fore.GREEN + Style.BRIGHT if HAS_COLOR else ""
    red = Fore.RED if HAS_COLOR else ""
    cyan = Fore.CYAN if HAS_COLOR else ""
    reset = Style.RESET_ALL if HAS_COLOR else ""
    
    print(f"{green}added {successful_downloads} PDFs{reset}", end="")
    if failed_downloads > 0:
        print(f", {red}failed {failed_downloads}{reset}", end="")
    if size_mb > 0:
        print(f" ({size_mb:.1f}MB)", end="")
    print(f" in {elapsed:.1f}s")
    
    print()
    print(f"{cyan}└─ {os.path.abspath(download_folder)}{reset}")
    print()

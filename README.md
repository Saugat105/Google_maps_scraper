# Google Maps Scraper 🗺️

A Python-based scraper that extracts business information from Google Maps. This project collects **business Name, Address, Phone, Website, and Email** from Google Maps results and saves the data to a **CSV file**.

It works in **headless mode** (no browser UI) using Selenium for faster and efficient scraping.

---

## Features 🚀

* Scrapes Google Maps for any **business type** in a specific **location**
* Extracts the following details:

  * Name (in English)
  * Address
  * Phone number
  * Website URL
  * Email (from business website)
* Headless scraping (no browser window)
* Shows **live progress** during scraping
* Saves results automatically to **CSV**
* Handles dynamic content and scrolling
* Removes duplicates automatically

---

## Requirements 🛠️

* Python 3.10+
* pip

Python packages (install via `requirements.txt`):

```
selenium
webdriver-manager
pandas
unidecode
requests
```

---

## Installation 💻

1. Clone this repository:

```bash
git clone https://github.com/Saugat105/google-maps-scraper.git
cd google-maps-scraper
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

* Windows:

```bash
venv\Scripts\activate
```

* Mac/Linux:

```bash
source venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage ▶️

Run the scraper:

```bash
python main.py
```

Enter the required details:

```
Enter business type (e.g. hotel): hotel
Enter location (e.g. Pokhara): pokhara
How many results? 10
```

Live progress will be shown:

```
Scraped 1/10: 
Scraped 2/10: 
...
```

After scraping, results are automatically saved as a CSV file in the `output/` folder:

```
output/hotel_pokhara.csv
```

### Columns:

```
Name, Address, Phone, Website, Email
```

---

## Project Structure 📁

```
google_maps_scraper/
├── main.py               # Main script to run
├── maps_scraper.py       # Google Maps scraping logic
├── utils.py              # Helper functions (CSV, English conversion, email extraction)
├── requirements.txt      # Python dependencies
└── output/               # Folder where CSV results are saved
```

---

## Notes ⚠️

* Emails are fetched from business websites. Not all businesses provide emails.
* Google Maps may occasionally block requests if too many are made in a short time.
* Headless mode improves speed but may trigger occasional Google verification.
* For large scraping tasks, consider adding delays or using proxies.

---

## Future Improvements 🔮

* Add progress bar instead of line-by-line printing
* Add CLI arguments for automation
* Add JSON export option
* Integrate AI-based deduplication and data cleaning
* Add proxy support to prevent temporary blocking

---

## License 📄

This project is licensed under the MIT License. Feel free to use, modify, and distribute it.

---

## Author ✨

**Saugat Paudel**
GitHub: [https://github.com/Saugat105]

---


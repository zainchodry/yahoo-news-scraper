# 📰 Yahoo News Scraper

This project is a **Yahoo News Web Scraper** built with **Python, Selenium, BeautifulSoup, and Pandas**.  
It automatically extracts the latest news articles from [Yahoo.com](https://www.yahoo.com/) and saves them into **CSV** and **Excel** files.

---

## ✨ Features
- 🚀 Scrapes Yahoo homepage news dynamically using Selenium.
- 📌 Extracts:
  - News **Title**
  - **URL** link
  - **Header** (small subtitle/section name if available)
  - **Description**
  - **Comment info**
  - **Time info**
- 💾 Saves results into:
  - `yahoo_news.csv`
  - `yahoo_news.xlsx`
- 🕵️ Headless browsing support for automation.
- ✅ Handles missing data gracefully (replaces with `N/A`).

---

## 🛠️ Requirements

Make sure you have the following installed:

- **Python 3.8+**
- **Google Chrome** (tested on Chrome 139+)
- **ChromeDriver** (matching your Chrome version)

Python dependencies:
```bash
pip install selenium pandas openpyxl
```

---

## ⚙️ Setup Instructions

1. **Clone this project (or download the script)**
   ```bash
   git clone https://github.com/yourusername/yahoo-news-scraper.git
   cd yahoo-news-scraper
   ```

2. **Set up a virtual environment (optional but recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Linux / Mac
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Check your Chrome + Chromedriver versions**
   ```bash
   google-chrome --version
   chromedriver --version
   ```

   They **must match** (e.g., both `139.0.7258.x`).

5. **Run the scraper**
   ```bash
   python3 yahoo.py
   ```

---

## 📊 Output

After running, two files will be created:

- `yahoo_news.csv`
- `yahoo_news.xlsx`

### Example CSV Output:
| title                            | url                                      | header   | description | comment | time |
|----------------------------------|------------------------------------------|----------|-------------|---------|------|
| US Stocks Close Higher           | https://www.yahoo.com/...                | Finance  | Markets rally after news... | 123 Comments | 5 min read |
| NASA’s New Moon Mission          | https://www.yahoo.com/...                | Science  | NASA prepares for launch... | N/A | 10 min read |

---

## ⚡ Troubleshooting

- **Error: Timeout receiving message from renderer**
  - Ensure you are using `--headless=new` instead of `--headless`.
- **WebDriver Error (unexpected exit)**
  - Ensure your `chromedriver` path is correct (`which chromedriver`).
- **Version mismatch**
  - Download the exact same ChromeDriver version as your Chrome.

---

## 📌 Project Structure
```
Yahoo-Scrapping/
│── yahoo.py          # Main scraper script
│── README.md         # Project documentation
│── yahoo_news.csv    # Scraped output (CSV)
│── yahoo_news.xlsx   # Scraped output (Excel)
│── venv/             # Optional Python virtual environment
```

---

## 👨‍💻 Author
- **Name:** Zain (aka enigmatix)  
- **Project:** Yahoo News Scraper using Selenium  

---

## 📜 License
This project is for **educational purposes only**. Please respect [Yahoo’s Terms of Service](https://www.verizonmedia.com/policies/us/en/verizonmedia/terms/otos/index.html).
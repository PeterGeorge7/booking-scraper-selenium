# 🏨 Booking.com Selenium Scraper

An automated web scraping tool built with Python and Selenium to extract hotel data (names, prices, ratings, and locations) from Booking.com. This project is designed for educational purposes to demonstrate advanced browser automation, handling infinite scrolls, and dynamic content loading.

## ✨ Features
* **Automated Search:** Searches for destinations, dates, and guest counts.
* **Dynamic Loading:** Handles both "lazy-loading" (scroll-to-load) and "Load More" buttons.
* **Advanced Filtering:** Automatically applies star ratings and price sorting.
* **Data Export:** Cleans and saves results directly into a `booking_report.csv` file.
* **Anti-Bot Ready:** Structured for easy integration with `undetected-chromedriver` and `stealth`.

## 🛠️ Installation

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/your-username/booking-scraper.git](https://github.com/your-username/booking-scraper.git)
    cd booking-scraper
    ```

2.  **Set Up a Virtual Environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install selenium undetected-chromedriver selenium-stealth
    ```

## 🚀 Usage

1.  Open `booking/constants.py` and ensure the `BASE_URL` is correct.
2.  Run the main script:
    ```bash
    python run.py
    ```

## 📁 Project Structure
* `run.py`: The entry point of the application.
* `booking/`:
    * `booking.py`: Main logic for browser interaction.
    * `booking_filteration.py`: Logic for applying website filters.
    * `booking_report.py`: Logic for parsing data and CSV export.
    * `constants.py`: Project configuration and URLs.

---

## ⚖️ Disclaimer & Legal Warning

**IMPORTANT: READ BEFORE USING.**

This project is provided for **educational and research purposes only**. By downloading and using this software, you agree to the following:

1.  **Terms of Service:** You acknowledge that using automated systems to scrape Booking.com may violate their [Terms of Service](https://www.booking.com/content/terms.html).
2.  **Ethical Scraping:** Do not use this tool to overwhelm servers. Always implement "human-like" delays (`time.sleep`) between requests.
3.  **Personal Responsibility:** The author of this code is not responsible for any misuse, IP bans, or legal actions taken by third parties against the user of this script.
4.  **No Data Storage:** This repository does not contain any scraped data. It only contains the source code required to perform the automation.

**Use this tool responsibly and at your own risk.**

---

import time
from selenium import webdriver
import booking.constants as const
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from booking.booking_filteration import BookingFilteration
from booking.booking_report import BookingReport


class Booking(webdriver.Chrome):
    def __init__(self):
        super(Booking, self).__init__()
        self.implicitly_wait(15)
        self.maximize_window()

    def close_popups(self):
        try:
            #  explicit wait
            webdriver_wait = WebDriverWait(self, 10)
            webdriver_wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, '//button[@aria-label="Dismiss sign-in info."]')
                )
            )
            self.find_element(
                By.XPATH, '//button[@aria-label="Dismiss sign-in info."]'
            ).click()
        except:
            pass

    def land_first_page(self):
        self.get(const.BASE_URL)
        return self

    def change_currency(self, currency: str = "USD") -> None:
        self.find_element(
            By.XPATH, '//button[@data-testid="header-currency-picker-trigger"]'
        ).click()
        self.find_element(
            By.XPATH,
            f'//span[@class="Picker_selection-text"]/div[text()="{currency}"]',
        ).click()
        time.sleep(2)

    def select_place_to_go(self, place_to_go: str) -> None:
        search_field = self.find_element(By.CSS_SELECTOR, "input[name='ss']")
        search_field.clear()
        search_field.send_keys(place_to_go)
        time.sleep(1)
        self.find_element(
            By.CSS_SELECTOR,
            "div[data-testid='autocomplete-results-options'] ul li:first-child",
        ).click()
        time.sleep(1)

    def select_dates(self, check_in_date: str, check_out_date: str) -> None:
        # date before : "11-3-2026"
        check_in_day, check_in_month, check_in_year = check_in_date.split("-")
        check_out_day, check_out_month, check_out_year = check_out_date.split("-")

        check_in_element = self.find_element(
            By.XPATH,
            f"//td/span[@data-date='{check_in_year}-{check_in_month.zfill(2)}-{check_in_day.zfill(2)}']",
        )
        check_in_element.click()
        time.sleep(1)
        check_out_element = self.find_element(
            By.XPATH,
            f"//td/span[@data-date='{check_out_year}-{check_out_month.zfill(2)}-{check_out_day.zfill(2)}']",
        )
        check_out_element.click()

    def adults_kids_rooms(self, number_of_adults: int):
        self.find_element(By.XPATH, "//button[@data-testid='occupancy-config']").click()
        self.adults_number(number_of_adults)

    def adults_number(self, number_of_adults: int):
        adults_pan = self.find_element(By.XPATH, "(//div[@class='e301a14002'])[1]")
        adults_number = adults_pan.find_element(By.XPATH, "./span").text

        while int(adults_number) != number_of_adults:
            if int(adults_number) < number_of_adults:
                adults_pan.find_element(By.XPATH, "./button[2]").click()
            else:
                adults_pan.find_element(By.XPATH, "./button[1]").click()

            adults_number = adults_pan.find_element(By.XPATH, "./span").text
        time.sleep(2)

    def search(self):
        self.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    def get_title(self):
        return self.title

    def apply_filters(self):
        filteration = BookingFilteration(self)
        filteration.apply_star_rating_filter(4)
        filteration.sort_price(0)

    def load_all_properties(self, max_scrolls: int = 50) -> None:
        scroll_count = 0
        last_property_count = 0

        while scroll_count < max_scrolls:
            properties = self.find_elements(
                By.XPATH, "//div[@data-testid='property-card']"
            )
            current_count = len(properties)

            # Try to click "Load more results" button if it exists
            try:
                load_more_button = WebDriverWait(self, 3).until(
                    EC.element_to_be_clickable(
                        (By.XPATH, "//button[contains(., 'Load more results')]")
                    )
                )
                self.execute_script(
                    "arguments[0].scrollIntoView(true);", load_more_button
                )
                time.sleep(0.5)
                load_more_button.click()
                time.sleep(2)  # Wait for new properties to load
                scroll_count += 1
                continue
            except:
                pass  # No button found try scrolling instead

            self.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)

            properties = self.find_elements(
                By.XPATH, "//div[@data-testid='property-card']"
            )
            new_count = len(properties)

            if new_count == last_property_count:
                print(f"Loaded all {new_count} properties")
                break

            last_property_count = new_count
            scroll_count += 1
            print(f"Loaded {new_count} properties so far...")

        self.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)

    def get_properties(self):
        # explicit wait for the properties to load
        webdriver_wait = WebDriverWait(self, 10)
        webdriver_wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='list']"))
        )
        properties_roll = self.find_element(By.XPATH, "//div[@role='list']")
        return properties_roll

    def report_results(self, load_all: bool = True):
        if load_all:
            self.load_all_properties()

        booking_report = BookingReport(self.get_properties())
        booking_report.save_to_csv()

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.quit()
        print("Browser closed")

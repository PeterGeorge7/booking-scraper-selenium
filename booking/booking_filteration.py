# this file is for filtering the search results of the booking website

import time
from selenium import webdriver
from selenium.webdriver.common.by import By


class BookingFilteration:
    def __init__(self, driver: webdriver.Chrome):
        self.driver = driver

    def apply_star_rating_filter(self, *star_ratings: int) -> None:
        property_ratings = self.driver.find_element(
            By.XPATH, "//div[@data-filters-group='class']"
        )

        # this rating may not be available in the search results, so we need to check if it is available before applying the filter
        for star_rating in star_ratings:
            try:
                property_ratings.find_element(
                    By.XPATH, f".//input[@value='class={star_rating}']"
                ).click()
                time.sleep(2)
            except Exception as e:
                print(
                    f"Star rating {star_rating} is not available in the search results."
                )

    def sort_price(self, type: int = 0):  # 0 for low-to-high, 1 for high-to-low
        self.driver.find_element(
            By.XPATH, "//button[@data-testid='sorters-dropdown-trigger']"
        ).click()
        time.sleep(1)

        # low-to-high : "aria-label="Price (lowest first)"' , high-to-low : "aria-label="Price (highest first)"'
        if type == 0:
            self.driver.find_element(
                By.XPATH, "//button[@aria-label='Price (lowest first)']"
            ).click()
        else:
            self.driver.find_element(
                By.XPATH, "//button[@aria-label='Price (highest first)']"
            ).click()

        time.sleep(5)

# this file to make the class of the booking report which will be used to generate the report of the booking website
# i need to get the data from the card of the property and save it into a good format as json or csv file to be able to use it later in the data analysis

import csv
import re
from selenium.webdriver.remote.webelement import WebElement as webElement
from selenium.webdriver.common.by import By


class BookingReport:
    def __init__(self, properties_roll: webElement):
        self.properties_roll = properties_roll
        self.properties = self.get_properties()

    def get_properties(self):
        properties = self.properties_roll.find_elements(
            By.XPATH, ".//div[@data-testid='property-card']"
        )
        return properties

    def get_property_name(self, property: webElement) -> str:
        property_name = property.find_element(
            By.XPATH, ".//div[@data-testid='title']"
        ).text
        return property_name

    def get_property_price(self, property: webElement) -> str:
        try:
            raw_price = property.find_element(
                By.XPATH, ".//span[@data-testid='price-and-discounted-price']"
            ).text
            price_match = re.search(r"[0-9,]+", raw_price)

            if price_match:
                clean_price = price_match.group(0).replace(",", "")
                return int(clean_price)
            return 0
        except Exception as e:
            return 0

    def get_property_rating(self, property: webElement) -> list:
        # Use find_elements (plural) so it returns an empty list if not found
        score_elements = property.find_elements(
            By.XPATH, ".//div[@data-testid='review-score']"
        )

        if not score_elements:
            # Return default values immediately if the element is missing
            return [-1, -1]

        try:
            full_text = score_elements[0].text

            # Extract decimal rating (e.g., 8.5)
            rating_match = re.search(r"(\d+\.\d+|\d+)", full_text)
            rating = float(rating_match.group(1)) if rating_match else -1.0

            # Extract number of reviews
            reviews_match = re.search(r"([\d,]+)\s+review", full_text)
            number_of_reviews = (
                int(reviews_match.group(1).replace(",", "")) if reviews_match else 0
            )

            return [rating, number_of_reviews]
        except Exception:
            # Generic fallback if regex fails unexpectedly
            return [-1, -1]

    def get_property_location(self, property: webElement) -> str:
        property_location = property.find_element(
            By.XPATH, ".//span[@data-testid='address-link']"
        ).text
        return property_location

    def get_duration(self, property: webElement) -> list:
        try:
            duration = property.find_element(
                By.XPATH, "//button[@data-testid='searchbox-dates-container']"
            )
            before, after = duration.text.split("—")
            return [before.strip(), after.strip()]
        except Exception as e:
            return ["N/A", "N/A"]

    # write into csv file for testing now
    def save_to_csv(self):
        headers = [
            "name",
            "price",
            "rating",
            "number_of_reviews",
            "location",
            "duration",
        ]
        file_name = "booking_report.csv"
        # append to csv file and if the file not exist create it and write the header
        with open(file_name, "a", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file)

            if file.tell() == 0:
                writer.writerow(headers)

            for property in self.properties:
                try:
                    name = self.get_property_name(property)
                    price = self.get_property_price(property)
                    rating = self.get_property_rating(property)
                    location = self.get_property_location(property)
                    duration = self.get_duration(property)
                    writer.writerow(
                        [
                            name,
                            price,
                            rating[0],
                            rating[1],
                            location,
                            duration[0] + " - " + duration[1],
                        ]
                    )
                except Exception as e:
                    print(f"Error processing property: {e}")
            file.close()

        print("Report saved to booking_report.csv")

from booking.constants import *
from booking.booking import Booking
import time


try:
    with Booking() as bot:
        bot.land_first_page()
        time.sleep(1)
        bot.close_popups()
        time.sleep(1)
        bot.change_currency("EGP")
        bot.select_place_to_go("alexandria")
        bot.select_dates("20-2-2026", "27-2-2026")
        bot.adults_kids_rooms(number_of_adults=2)
        bot.search()
        time.sleep(1)
        print(bot.get_title())
        bot.apply_filters()
        time.sleep(1)
        bot.report_results()
except Exception as e:
    print("this is a problem", e)

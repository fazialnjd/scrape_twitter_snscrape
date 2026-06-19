from src.twitter_scraper import TwitterScraper
from datetime import datetime, timedelta
import os
from utility import Utility
import json


def run_twitter_scrape():
    any_words = ['nasa']

    while True:
        try:
            finish_date = '2021-08-02'
            present_day = '2021-08-03'
            scraper = TwitterScraper(max_results=10, until=finish_date, any_words=any_words, since=present_day)
            # result = scraper.basic_mode()
            result = scraper.user_mode(any_words)
            if finish_date > present_day:
                break

        except Exception as RunError:
            print(f'\nretry crawler...\nproblem: \t {str(RunError)}')


if __name__ == "__main__":
    Utilityobj = Utility()
    print('start crawling twitter !')
    run_twitter_scrape()

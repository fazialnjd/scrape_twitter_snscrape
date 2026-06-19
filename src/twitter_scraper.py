from multiprocessing.dummy import Pool
import time
import os
from utility import Utility

class TwitterScraper(Utility):

  def __init__(self,
               max_results: int,
               all_words=[],     # Example: ['cats', 'dogs'] · contains both “cats” and “dogs”
               exact_pharase=[], # Example: ['happy hour'] · contains the exact phrase “happy hour”
               any_words=[],     # Example: ['cats', 'dogs'] · contains either “cats” or “dogs” (or both)
               none_words=[],    # Example: ['cats', 'dogs'] · does not contain “cats” and does not contain “dogs”
               hashtags=[],      # Example: ['#Thursday'] or ['Thursday'] · contains the hashtag #Thursday
               from_users=[],
               to_users=[],
               with_links=True,
               with_replies=True,
               **kwargs):
    self.word = any_words[0]
    self.number_of_user = 0
    self.max_results = max_results
    self.all_words = TwitterScraper.all_of_these_words(all_words)
    self.exact_pharase = f'\"{exact_pharase}\"' if exact_pharase else ''
    self.any_words = TwitterScraper.any_of_these_words(any_words)
    self.none_words = TwitterScraper.none_of_these_words(none_words)
    self.these_hashtags = TwitterScraper.any_of_these_hashtags(hashtags)
    self.with_links = f'-filter:links' if not with_links else ''
    self.with_replies = f'-filter:replies' if not with_replies else ''

    self.query_dict = {'all_words': self.all_words,
                       'exact_pharase': self.exact_pharase,
                       'any_words': self.any_words,
                       'none_words': self.none_words,
                       'these_hashtags': self.these_hashtags,
                       'with_links': self.with_links,
                       'with_replies': self.with_replies}

    self.query_dict['from'] = TwitterScraper.f_or_t_users(from_users, 'from')
    self.query_dict['to'] = TwitterScraper.f_or_t_users(to_users, 'to')

    for key, value in kwargs.items():
      self.query_dict[key] = (f'({key}:{value})')
      if key == 'until':
          self.date = value

  @staticmethod
  def f_or_t_users(users, key):
    if not users:
      return ''
    tmp_list = [f'{key}:{user}' for user in users]
    return('(' + ' OR '.join(tmp_list) + ')')

  @staticmethod
  def all_of_these_words(all_words):
    if not all_words:
      return ''
    return ' '.join(all_words)

  @staticmethod
  def any_of_these_words(any_words):
    if not any_words:
      return ''
    return ('(' + ' OR '.join(any_words) + ')')

  @staticmethod
  def none_of_these_words(none_words):
    if not none_words:
      return ''
    return ('-' + ' -'.join(none_words))

  @staticmethod
  def any_of_these_hashtags(hashtags):
    if not hashtags:
      return ''
    tmp_list = ['#' + h.replace('#', '') for h in hashtags]
    return ('(' + ' OR '.join(tmp_list) + ')')

  def create_query(self, query_dict):
    res = dict([(key, val) for key, val in
                query_dict.items() if val])
    del query_dict
    query = ' '.join(res.values())
    del res
    return query

  def crawler(self, query, error_counter=0):
    number_of_tweet = 0
    index_tweet = 0
    tweets_list = []

    try:
      tweets = self.get_tweets(query=query)

      for index, tweet in enumerate(tweets):

        tweets_list.append(self.generate_tweet_fields(tweets=tweet, all_words=self.word)[0])
        number_of_tweet += 1

        print(f'\n{number_of_tweet} tweet crawled!!!!')
        index_tweet += 1

      tweets_df = self.get_tweet_fields_to_df(tweets_list)
      tweets_df.to_json(f'tweet_{self.word}{index_tweet}.json', orient='records', indent=4)

    except Exception as err:
      print(err)

  def basic_mode(self):
    query = self.create_query(self.query_dict)
    return self.crawler(query)

  def user_crawler(self, user):

    tmp_dict = self.query_dict.copy()
    query = self.create_query(tmp_dict)
    del tmp_dict
    return self.crawler(query)

  def user_mode(self, user_list):

    user_crawler = self.user_crawler
    pool = Pool(50)
    pool.map(user_crawler, user_list)
    pool.close()
    pool.join()

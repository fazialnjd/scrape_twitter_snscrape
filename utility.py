import pandas as pd
import os
from datetime import timedelta
import snscrape.modules.twitter as sntwitter
PATH_OF_TWEET_OUT = f'.{os.path.join(os.sep)}output{os.path.join(os.sep)}tweets{os.path.join(os.sep)}'
PATH_OF_REPLIES_OUT = f'.{os.path.join(os.sep)}output{os.path.join(os.sep)}replies{os.path.join(os.sep)}'
## اگر خود توییت جزو ریپلای ها بوده توییت اصلی بالا دستی ک این ریپلای زده رو برمیگردونه
# اگه توییت ریپلایی نداشته باشه خود توییت رو برمیگردونه
# اسکرول میکنه پاینن اونایی رو برمیداره که @mension  به توییت اصلی زدن
class Utility():

    def __init__(self):
        self.index_tweet = 0
        self.index_reply = 0
    @staticmethod
    def load_directory(directory):
        try:
            if os.path.isdir(directory):
                return directory
            if not os.path.isdir(directory):
                os.mkdir(directory)
        except:
            print("name is not appropriate!")
        return directory

    @staticmethod
    def get_mension(tweet):
        if tweet.mentionedUsers:
            mentions = [User.username for User in tweet.mentionedUsers if User]
        else:
            mentions = None
        return mentions

    @staticmethod
    def get_replies(tweet):
        mode = sntwitter.TwitterTweetScraperMode
        # sncraper_scroll_reply = sntwitter.TwitterTweetScraper(tweetId=tweet.id, mode=mode.SCROLL)
        sncraper_recurse_reply = sntwitter.TwitterTweetScraper(tweetId=tweet.id, mode=mode.RECURSE)

        # replies_scroll = list(sncraper_scroll_reply.get_items())
        replies_recurse = list(sncraper_recurse_reply.get_items())

        # if replies_scroll > replies_recurse:
        #     replies = replies_scroll
        # else:
        #     replies = replies_recurse

        # return replies
        return replies_recurse

    @staticmethod
    def get_tweets(query):
        scraper = sntwitter.TwitterSearchScraper(query)
        scraper_tweets = list(scraper.get_items())
        return scraper_tweets

    def generate_tweet_fields(self, tweets, all_words):
        tweets_list = []
        try:
            if isinstance(tweets, list):
                for tweet in tweets:
                    mentions = self.get_mension(tweet=tweet)

                    tweets_list.append(
                        [str(tweet.user.id), str(tweet.date.date()), str(tweet.date.time()), str(tweet.user.location),
                         tweet.user.followersCount, tweet.user.friendsCount, tweet.user.favouritesCount, str(tweet.id),
                         str(tweet.rawContent), tweet.quoteCount, tweet.retweetCount, tweet.likeCount, tweet.replyCount,
                         str(tweet.conversationId), tweet.lang, str(tweet.user.username), tweet.user.profileImageUrl,
                         tweet.hashtags, str(tweet.inReplyToTweetId), all_words, mentions])
            else:
                mentions = self.get_mension(tweet=tweets)

                tweets_list.append(
                    [str(tweets.user.id), str(tweets.date.date()), str(tweets.date.time()), str(tweets.user.location),
                     tweets.user.followersCount, tweets.user.friendsCount, tweets.user.favouritesCount, str(tweets.id),
                     str(tweets.rawContent), tweets.quoteCount, tweets.retweetCount, tweets.likeCount, tweets.replyCount,
                     str(tweets.conversationId), tweets.lang, str(tweets.user.username), tweets.user.profileImageUrl,
                     tweets.hashtags, str(tweets.inReplyToTweetId), all_words, mentions])
            return tweets_list
        except :
            pass

    def get_tweet_fields_to_df(self, tweets_list):# favourites_count for users and favorite_count for reply

        tweets_df = pd.DataFrame(tweets_list,
                                 columns=['user_id', 'date', 'time_field', 'location', 'followers_count',
                                          'friends_count',
                                          'favourites_count', 'id_str', 'full_text', 'quote_count',
                                          'retweet_count',
                                          'favorite_count', 'reply_count', 'conversation_id', 'language', 'user_name',
                                          'user_profile', 'Hashtags', 'inReplyToTweetId', 'type_data', 'mentions'])
        return tweets_df

    @staticmethod
    def tweet_write_to_json(PATH_OF_OUT, index, tweets_df, date_version, all_words):
        d = f'{PATH_OF_OUT}{date_version}'
        Utility.load_directory(d)
        tweets_df.to_json(d + f'{os.path.join(os.sep)}{all_words}{index}.json', orient='records', indent=4)


    def get_first_and_last_date(self, default_startday, word):

        lastdates_tweets = f".{os.path.join(os.sep)}output{os.path.join(os.sep)}tweets{os.path.join(os.sep)}{word}"
        lastdates_tweets = self.load_directory(lastdates_tweets)
        lastdates_tweets = os.listdir(lastdates_tweets)

        lastdates_reply = f".{os.path.join(os.sep)}output{os.path.join(os.sep)}replies{os.path.join(os.sep)}{word}"
        lastdates_reply = self.load_directory(lastdates_reply)
        lastdates_reply = os.listdir(lastdates_reply)


        if lastdates_tweets:
            lastdates = sorted(lastdates_tweets)
            start_day = lastdates[-1]
            finish_date = pd.to_datetime(start_day).date() + timedelta(days=31)
        else:
            start_day = default_startday
            until_date = pd.to_datetime(start_day).date() + timedelta(days=31)
            finish_date = until_date
        return start_day, finish_date


    def write_replies(self, reply_list, word, date, max_results, remain=False):

        tweets_df = self.get_tweet_fields_to_df(reply_list)
        while len(reply_list) >= max_results or (remain and reply_list):
            indexF = min(max_results, len(tweets_df))

            d = f'{PATH_OF_REPLIES_OUT}{word}{os.path.join(os.sep)}{date}'
            Utility.load_directory(d)
            tweets_df[:indexF].to_json(d + f'{os.path.join(os.sep)}{word}{self.index_reply}.json', orient='records', indent=4)

            tweets_df = tweets_df[indexF:]
            self.index_reply += 1
        reply_list = []

    def write_tweets(self, tweets_list, word, date, max_results, remain=False):

        tweets_df = self.get_tweet_fields_to_df(tweets_list)
        while len(tweets_df) >= max_results or (remain and max_results):
            indexF = min(max_results, len(tweets_df))

            d = f'{PATH_OF_TWEET_OUT}{word}{os.path.join(os.sep)}{date}'
            Utility.load_directory(d)
            tweets_df[:indexF].to_json(d + f'{os.path.join(os.sep)}{word}{self.index_tweet}.json', orient='records', indent=4)

            tweets_df = tweets_df[indexF:]
            self.index_tweet += 1
        tweets_list = []

import json
import os

if __name__ == "__main__":
    data = [
        {'text': ["طرح صیانت خیلی خر است بخدا که این طرح از زمان رفسنجانی پایه گذاری شده بود به پیر به پیغمبر. لعنت بر جمهوری اسلامی و بازوهای قدرتش"]},
    ]
    try:
        with open(f'.{os.path.join(os.sep)}input{os.path.join(os.sep)}all_words.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    except Exception as err:
        print(err)


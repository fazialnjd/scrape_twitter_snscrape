import json
import glob
from utility import Utility
import os
new_data = []
ALL_DIR_FILES = r'D:\\25-9-2022.json'
with open(ALL_DIR_FILES, 'r') as fson:
    res = json.load(fson)
for dict in res:
    # any_words = dict.get("full_text")
    new_data.append(dict)
# Utility.load_directory(d)
with open('all_data_25-9-2022.json', 'w', encoding='utf-8') as f:
    json.dump(new_data, f, ensure_ascii=False, indent=4)

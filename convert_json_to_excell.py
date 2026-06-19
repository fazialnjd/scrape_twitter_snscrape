import pandas as pd
import glob
if __name__ == "__main__":
    df = pd.DataFrame()
    # for index, item in enumerate(glob.glob(r'D:\twitter_scrape\output\replies\السنكيس_في_خطر\*.json')):
    for index, item in enumerate(glob.glob(r'D:\twitter_scrape\output\#دكتورعبدالجليلالسنكيس\*.json')):
        df_json = pd.read_json(item)
        df = df.append(df_json, ignore_index=True)
        # df.append(df_json, ignore_index=True)
        # df_merged = pd.concat([df, df_json], ignore_index=True, sort=False)
        # result.to_excel(excel_path, index=False)
        # df_json.to_excel(f'D:\\out\\{index}.xlsx')
    df.sort_values(by='reply_count')
    df.to_excel(f'D:\\out\\index.xlsx', index=False)

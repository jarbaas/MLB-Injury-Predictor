# Tool to compile injury database from ProSportsTransactions.com
import pandas as pd
import time

def create_db(row_max, base_url):
        tables = []
        counter = 0
        while counter <= row_max:
            target_url = f'{base_url}{counter}'
            html_table = pd.read_html(url[0])
            tables.append(html_table)
            time.sleep(2)
            counter += 25
        injury_df = pd.concat(tables, ignore_index=True)
        return injury_df

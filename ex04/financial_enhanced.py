from bs4 import BeautifulSoup
import time
import httpx
import sys

class Parcer:
    def __init__(self, ticker, data_name):
        self.url = f'https://finance.yahoo.com/quote/{ticker}/financials?p={ticker}'
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Referer': 'https://finance.yahoo.com/',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'same-origin',
            'Sec-Fetch-User': '?1',
            'Upgrade-Insecure-Requests': '1',
        }  
        self.ticker = ticker
        self.data_name = data_name
        
    async def get_data(self):
        try:
            async with httpx.AsyncClient(follow_redirects=True) as client:
                page = await client.get(self.url, headers=self.headers)
                soup = BeautifulSoup(page.text, 'html.parser')
                rows = soup.find_all('div', class_='row lv-0 yf-t22klz')
        except Exception as e:
            print(f'Error: Something wrong with parse and find rows: Check the error: {e}')
            return None
            
        result = []
        for row in rows:
            row_title = row.find('div', class_='rowTitle')
            title = row_title.get_text(strip=True)
            if title == self.data_name:
                colums_soup = row.find_all('div', class_='column')
                colums = [col.get_text(strip=True) for col in colums_soup]
                for col in colums:
                    result.append(col)
        if result:
            return tuple(result)
        else:
            raise ValueError(f'Error: Value ticker or data are not exist. Please enter correct ticker or data for search in table')

async def main():
    if len(sys.argv) != 3:
        raise ValueError(f"Error: Something wrong with count of args. Please try: ./financial.py 'MSFT' 'Total Revenue'")
    else:
        ticker, data_name = sys.argv[1], sys.argv[2]
        my_app = Parcer(ticker, data_name)
        result = await my_app.get_data()
        
        print(result)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
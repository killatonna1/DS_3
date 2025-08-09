from bs4 import BeautifulSoup
import time
import requests
import sys
import pytest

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
        
    def get_data(self):
        try:
            page = requests.get(self.url, headers=self.headers)
            time.sleep(1)
            soup = BeautifulSoup(page.text, 'html.parser')
            rows = soup.find_all('div', class_='row lv-0 yf-t22klz')
        except Exception as e:
            print(f'Error: Something wron with parce and find rows: Check the error: {e}')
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
            raise ValueError(f'Error: Value ticker or data are nor exist. Please enter correct ticker or data for search in table')
        
@pytest.mark.parametrize("ticker, data_name", [
    ("MSFT", "Total Revenue"),
    ("AAPL", "Total Revenue"),
    ("GOOG", "Total Revenue")
])

def test_input_data_for_ticker(ticker, data_name):
    parser = Parcer(ticker, data_name)
    result = parser.get_data()
    assert isinstance(result, tuple), "Result should be a tuple"
    assert len(result) > 0, "Result should not be empty"
    assert data_name in result[0], f"Metric '{data_name}' not found in result"
    headers = {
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
    page = requests.get(f'https://finance.yahoo.com/quote/{ticker}/financials?p={ticker}', headers=headers)
    soup = BeautifulSoup(page.text, 'html.parser')
    h1_title = soup.find(class_="yf-4vbjci") 
    assert ticker in h1_title.get_text()

def test_return_type():
    parser = Parcer('MSFT', 'Total Revenue')
    result = parser.get_data()
    assert isinstance(result, tuple)

@pytest.mark.parametrize("ticker, data_name", [
    ("hrenota", "Total Revenue"),
    ("MeganFox", "Total Revenue"),
    ("chelovek-pavuk", "Total Revenue")
])
def test_input_invalid_ticker(ticker, data_name):
    with pytest.raises(Exception):
        parser = Parcer(ticker, data_name)
        parser.get_data()
    
        
def main():
    if len(sys.argv) != 3:
        raise ValueError (f"Error: Something wrong with count of args. Please try: ./financial.py 'MSFT' 'Total Revenue'")
    else:
        ticker, data_name = sys.argv[1], sys.argv[2]
        my_app = Parcer(ticker, data_name)
        print(my_app.get_data())
if __name__ == "__main__":
    main()
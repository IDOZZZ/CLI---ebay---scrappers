import typer
from selenium import webdriver
from scraper.scraper import searchProduct,scrap

app = typer.Typer()

@app.callback()
def main_callback():
    """
    Program untuk membuat file JSON dengan nama pengguna.
    """

# CARI PRODUCT
@app.command("search")
def search(query: str):
     driver = webdriver.Chrome()
     driver.get("https://www.ebay.com/")
     results = searchProduct(driver, query)
     
     getlink = scrap(driver)
     
     driver.quit()
     
    #  print(getlink)
     typer.echo(f"Status pencarian: {results['status']}")
     
# ENTER DETAIL
     
    
        
# ambil funtion query
    #  scrap = scrapProduct(driver, query)
    #  typer.echo(f"Status pencarian: {scrap['status']}")
     
    

if __name__ == "__main__":
    app()
    
    # searchProduct()
# def search(query: str, limit: int = 10, category: str = None, sort: str = None):
    # result = searchProduct(query,limit,category,sort)
  
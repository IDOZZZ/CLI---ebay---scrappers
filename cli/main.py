import typer
from selenium import webdriver
from scraper.scraper import searchProduct,getLink,getDetailProduct
from selenium.webdriver.common.by import By
import pprint
import time

app = typer.Typer()

@app.callback()
def main_callback():
    """
    Program untuk membuat file JSON dengan nama pengguna.
    """
    
# CARI PRODUCT
@app.command("search")
def search(query: str):
    options = webdriver.ChromeOptions()
    options.add_argument('--ignore-certificate-errors')
    driver = webdriver.Chrome(options=options)
    # driver = webdriver.Chrome()
    driver.get("https://www.ebay.com/")
    # START SEARCH
    results = searchProduct(driver, query)
    
    if results["status"] == "success":
    # GET LINK
        all_links = getLink(driver)
        
        if not all_links:
            typer.echo("Tidak ada produk yang ditemukan.")
            driver.quit()
            return
        
        all_products_data = []  
        
        for link in all_links:
          try:
            driver.get(link)
            time.sleep(5)
            
            product_data = getDetailProduct(driver)
            all_products_data.append(product_data)
            pprint.pprint(all_products_data)
          except Exception as e:
            # Jika ada error saat memproses tautan, cetak pesan dan LEWATI iterasi ini
            typer.echo(f"Gagal memproses tautan: {link}. Error: {e}")
            continue
        
        driver.quit()
        
        typer.echo(f"Berhasil mengambil {len(all_products_data)} produk.")
    else:
        typer.echo(f"Pencarian gagal: {results['message']}")
    # ENTER DETAIL  
    # ambil funtion query
    #  scrap = scrapProduct(driver, query)
    #  typer.echo(f"Status pencarian: {scrap['status']}")
    

if __name__ == "__main__":
    app()
    
    # searchProduct()
# def search(query: str, limit: int = 10, category: str = None, sort: str = None):
    # result = searchProduct(query,limit,category,sort)

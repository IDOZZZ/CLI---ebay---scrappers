from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# SEARCH PRODUCT
def searchProduct(driver: webdriver, query: str,):
    try:
        input_element = driver.find_element(By.CSS_SELECTOR, 'div #gh-ac-wrap input')
        input_element.send_keys(query)
        input_element.send_keys(Keys.ENTER)
        
        WebDriverWait(driver, 10).until(
            EC.url_contains(query)
        ) 
        return {"status": "success"}
    except Exception as e:
        # print(f"Terjadi kesalahan: {e}")
        return {"status": "error", "message": str(e)}
    
# GET LINK 
def getLink(driver: webdriver):
 all_links = []
 try:
# VISITING EVERY CARD
  products =  driver.find_elements(By.CSS_SELECTOR, '.s-card')
  for product in products:
     try:
        link = product.find_element(By.CSS_SELECTOR, '.su-link').get_attribute('href')
        all_links.append(link)
     except Exception as e:
        print(f"Error menemukan tautan: {e}")     
#   for link in all_links:
#         # print(f"Mengakses tautan: {link}")
#         driver.get(link)
#         time.sleep(2)         
 except Exception as e:
        print(f"Error finding products: {e}")
 return all_links

# GET DETAIL PRODUCT     
def getDetailProduct(driver:webdriver):  
  product_details = {}
    
  # Ambil nama product
  try:  
    name = driver.find_element( By.CSS_SELECTOR, 'div.vim.x-item-title h1 span').text
    product_details['name'] = name
  except:
    product_details['name'] = "Name not found"
  return product_details


    # price:
    # product_specification:
    # item_number:
        
# Open link in card
    #  driver.get(link)
    # print(link)
    
# def scrapProduct(driver : webdriver, link: str):
     
#     # cards = driver.find_element( By.CSS_SELECTOR, 'li.s-card')
    
#     # for card in cards :
#     #  title = card.driver.find_element(By.CSS_SELECTOR, 'div.su-card-container__header > a > div > span').text
#     #  price = car
#     # #  image = card.driver.find_element(By.CSS_SELECTOR, '.su-media.su-media--image img').get_attribute("src")
#     #  content = card.driver.find_element(By.CSS_SELECTOR, '.su-card-container__content').text

#      print(title,content)
     
     
    
  
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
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
        return {"status": "error", "message": str(e)}
    
    
# GET LINK 
def getLink(driver: webdriver):
 all_links = []
 try:
  wait = WebDriverWait(driver, 15) 
  products = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, '.s-card')))
  for product in products:
     try:
        link_element = WebDriverWait(product, 5).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, '.su-link')))
        link = link_element.get_attribute('href')
        all_links.append(link)
     except Exception as e:
        print(f"Error menemukan tautan: {e}")     
         
 except Exception as e:
        print(f"Error finding products: {e}")
 return all_links


# GET DETAIL PRODUCT     
def getDetailProduct(driver:webdriver):  
  product_details = {}  
  try:  
    wait = WebDriverWait(driver, 15)
    name_element = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, 'div.vim.x-item-title h1 span')))
    name = name_element.text
    price = driver.find_element(By.CSS_SELECTOR, 'div.x-price-primary span').text
    item_number = driver.find_element(By.CSS_SELECTOR, 'div.vim.d-item-details-tab-header span.ux-textspans.ux-textspans--BOLD').text
    product_specifications = {}   

    items = driver.find_elements(By.CSS_SELECTOR, 'div.ux-layout-section-evo.ux-layout-section--features div dl')
    
    for item in items:
# label
     try:  
       label = item.find_element(By.CSS_SELECTOR, 'dt span.ux-textspans').text
# Description        
       description_container = item.find_element(By.CSS_SELECTOR, 'dd.ux-labels-values__values')
       try: 
        readmore = description_container.find_element(By.CSS_SELECTOR, '.ux-expandable-textual-display-block-inline__control button')
        readmore.click()
        wait_description = WebDriverWait(description_container, 5)
        description = wait_description.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '.ux-expandable-textual-display-block-inline .ux-textspans'))
        ).text
        
       except NoSuchElementException:
        description = description_container.find_element(By.CSS_SELECTOR, '.ux-textspans').text

       product_specifications[label] = description
     except Exception as e:
      print(f"Error finding item specification:{e}")
          
    # product_details['name','price','item-number','product-specififications'] = name_element.text,price,item_number,product_specifications
    product_details['name'] = name
    product_details['price'] = price
    product_details['item-number'] = item_number
    product_details['product-specifications'] = product_specifications
    
  except Exception as e:
    product_details['name','price'] = "Name not found"
    print(f"Error finding product name: {e}")
  return product_details


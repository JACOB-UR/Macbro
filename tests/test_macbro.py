import time

from selenium.webdriver.common.by import By

from conftest import driver_firefox, driver_edge, driver_chrome
from pages.home_page import HomePage
from pages.catalog_page import CatalogPage


def check_captcha(driver):
    if driver.find_elements(By.CSS_SELECTOR, "iframe[src*='recaptcha']") or \
       driver.find_elements(By.CSS_SELECTOR, "iframe[src*='cloudflare']"):
        raise Exception("Captcha detected - test environment misconfigured")

def test_home_page_chrome(driver_chrome, driver_firefox, driver_edge):
    driver_chrome.get("https://macbro.uz/")
    check_captcha(driver_chrome)

    if driver_chrome.find_elements(By.CSS_SELECTOR, "iframe[src*='recaptcha']"):
        raise Exception("Captcha detected - test environment misconfigured")

    home_page = HomePage(driver_chrome)
    home_page.click_btn_all_product()
    check_captcha(driver_chrome)
    time.sleep(2)
    home_page.click_btn_product_cart()
    time.sleep(2)
    home_page.click_btn_add_basket()
    time.sleep(2)
    home_page.click_btn_close()
    time.sleep(2)
    home_page.click_btn_home()
    time.sleep(2)



    catalog_page = CatalogPage(driver_chrome)
    catalog_page.click_catalog_btn()
    time.sleep(2)
    catalog_page.click_macbook_input_btn()
    time.sleep(2)
    catalog_page.click_cart_macbook_btn()
    time.sleep(2)
    catalog_page.click_basket_add_btn()
    time.sleep(2)
    catalog_page.click_close_basket_btn()
    time.sleep(2)
    catalog_page.click_discounts_btn()
    time.sleep(2)
    catalog_page.click_watch_btn()
    time.sleep(2)
    catalog_page.click_add_btn()
    time.sleep(2)
    catalog_page.click_closet_basket_btn()
    time.sleep(2)
    catalog_page.click_dyson_cart_btn()
    time.sleep(2)
    catalog_page.click_add_dyson_basket_btn()
    time.sleep(2)
    catalog_page.click_basket_panel_close()
    time.sleep(2)



    home_page.click_btn_search()
    time.sleep(2)
    home_page.search_write("iphone")
    time.sleep(4)
    home_page.click_btn_prodct_cart()
    time.sleep(2)
    home_page.click_btn_add_basket_two()
    time.sleep(2)
    home_page.click_delete_watch()
    time.sleep(2)
    home_page.click_delete_dyson()
    time.sleep(2)
    home_page.click_delete_macbook()
    time.sleep(2)
    home_page.click_btn_close_bascet()
    time.sleep(2)



#Firefox

    home_page = HomePage(driver_firefox)
    home_page.click_btn_all_product()
    time.sleep(2)
    home_page.click_btn_product_cart()
    time.sleep(2)
    home_page.click_btn_add_basket()
    time.sleep(2)
    home_page.click_btn_close()
    time.sleep(2)
    home_page.click_btn_home()
    time.sleep(2)



    catalog_page = CatalogPage(driver_firefox)
    catalog_page.click_catalog_btn()
    time.sleep(2)
    catalog_page.click_macbook_input_btn()
    time.sleep(2)
    catalog_page.click_cart_macbook_btn()
    time.sleep(2)
    catalog_page.click_basket_add_btn()
    time.sleep(2)
    catalog_page.click_close_basket_btn()
    time.sleep(2)
    catalog_page.click_discounts_btn()
    time.sleep(2)
    catalog_page.click_watch_btn()
    time.sleep(2)
    catalog_page.click_add_btn()
    time.sleep(2)
    catalog_page.click_closet_basket_btn()
    time.sleep(2)
    catalog_page.click_dyson_cart_btn()
    time.sleep(2)
    catalog_page.click_add_dyson_basket_btn()
    time.sleep(2)
    catalog_page.click_basket_panel_close()
    time.sleep(2)



    home_page.click_btn_search()
    time.sleep(2)
    home_page.search_write("iphone")
    time.sleep(4)
    home_page.click_btn_prodct_cart()
    time.sleep(2)
    home_page.click_btn_add_basket_two()
    time.sleep(2)
    home_page.click_delete_watch()
    time.sleep(2)
    home_page.click_delete_dyson()
    time.sleep(2)
    home_page.click_delete_macbook()
    time.sleep(2)
    home_page.click_btn_close_bascet()
    time.sleep(2)

#EDGE

    home_page = HomePage(driver_edge)
    home_page.click_btn_all_product()
    check_captcha(driver_edge)
    time.sleep(2)
    home_page.click_btn_product_cart()
    time.sleep(2)
    home_page.click_btn_add_basket()
    time.sleep(2)
    home_page.click_btn_close()
    time.sleep(2)
    home_page.click_btn_home()
    time.sleep(2)



    catalog_page = CatalogPage(driver_edge)
    catalog_page.click_catalog_btn()
    time.sleep(2)
    catalog_page.click_macbook_input_btn()
    time.sleep(2)
    catalog_page.click_cart_macbook_btn()
    time.sleep(2)
    catalog_page.click_basket_add_btn()
    time.sleep(2)
    catalog_page.click_close_basket_btn()
    time.sleep(2)
    catalog_page.click_discounts_btn()
    time.sleep(2)
    catalog_page.click_watch_btn()
    time.sleep(2)
    catalog_page.click_add_btn()
    time.sleep(2)
    catalog_page.click_closet_basket_btn()
    time.sleep(2)
    catalog_page.click_dyson_cart_btn()
    time.sleep(2)
    catalog_page.click_add_dyson_basket_btn()
    time.sleep(2)
    catalog_page.click_basket_panel_close()
    time.sleep(2)



    home_page.click_btn_search()
    time.sleep(2)
    home_page.search_write("iphone")
    time.sleep(4)
    home_page.click_btn_prodct_cart()
    time.sleep(2)
    home_page.click_btn_add_basket_two()
    time.sleep(2)
    home_page.click_delete_watch()
    time.sleep(2)
    home_page.click_delete_dyson()
    time.sleep(2)
    home_page.click_delete_macbook()
    time.sleep(2)
    home_page.click_btn_close_bascet()
    time.sleep(2)
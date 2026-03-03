from idlelib.searchengine import search_reverse

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains


class CatalogPage:
    def __init__(self, driver):
        self.driver = driver
        self.catalog_btn = (By.CSS_SELECTOR, "#header > div > full-menu > ul > li.menu-item-has-children.menu-item-has-megamenu")
        self.macbook_input_btn = (By.CSS_SELECTOR, "#FacetFiltersForm > div > collapsible-row:nth-child(3) > details > div > scroll-shadow > ul > li:nth-child(4) > label")
        self.cart_macbook_btn = (By.CSS_SELECTOR, "#product-grid > li:nth-child(1) > product-card > div")
        self.basket_add_btn = (By.CSS_SELECTOR, "#AddToCart")
        self.close_basket_btn = (By.CSS_SELECTOR, "#Cart-Drawer > div > div.side-panel-header > div > side-panel-close")
        self.discounts_btn = (By.CSS_SELECTOR, "#header > div > full-menu > ul > li:nth-child(2) > a")
        self.watch_btn = (By.CSS_SELECTOR, "#product-grid > li:nth-child(5) > product-card > div > a")
        self.add_btn = (By.CSS_SELECTOR, "#AddToCart")
        self.closet_basket_btn = (By.CSS_SELECTOR, "#Cart-Drawer > div > div.side-panel-header > div > side-panel-close")
        self.dyson_btn = (By.CSS_SELECTOR, "#header > div > full-menu > ul > li:nth-child(9) > a")
        self.dyson_cart_btn =(By.CSS_SELECTOR, "#product-grid > li:nth-child(2) > product-card > div > a")
        self.add_dyson_basket_btn = (By.CSS_SELECTOR, "#AddToCart")
        self.basket_panel_close = (By.CSS_SELECTOR, "#Cart-Drawer > div > div.side-panel-header > div > side-panel-close")




    def click_catalog_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.catalog_btn)).click()

    def click_macbook_input_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.macbook_input_btn)).click()

    def click_cart_macbook_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.cart_macbook_btn)).click()

    def click_basket_add_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.basket_add_btn)).click()

    def click_close_basket_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.close_basket_btn)).click()

    def click_discounts_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.discounts_btn)).click()

    def click_watch_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.watch_btn)).click()

    def click_add_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.add_btn)).click()

    def click_closet_basket_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.closet_basket_btn)).click()

    def click_dyson_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.dyson_btn)).click()

    def click_dyson_cart_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.dyson_cart_btn)).click()

    def click_add_dyson_basket_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.add_dyson_basket_btn)).click()

    def click_basket_panel_close(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.basket_panel_close)).click()





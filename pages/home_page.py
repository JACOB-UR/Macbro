from idlelib.searchengine import search_reverse

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains



class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.btn_all_product = (By.CSS_SELECTOR, "#header > div > full-menu > ul > li.menu-item-has-children.menu-item-has-megamenu")
        self.btn_product_cart = (By.CSS_SELECTOR, "#product-grid > li:nth-child(1) > product-card > div")
        self.btn_add_basket = (By.CSS_SELECTOR, "#AddToCart")
        self.btn_close = (By.CSS_SELECTOR, "#Cart-Drawer > div > div.side-panel-header > div > side-panel-close")
        self.btn_home = (By.CSS_SELECTOR, "#header > div > a")
        self.btn_search = (By.CSS_SELECTOR, "#header > div > div.thb-secondary-area.thb-header-right > a.thb-secondary-area-item.thb-quick-search")
        self.search_input = (By.CSS_SELECTOR, "#Search-Drawer > div > div.side-panel-header > div > form")
        self.btn_prodct_cart = (By.CSS_SELECTOR,"#product-grid > li:nth-child(7) > product-card > div")
        self.btn_add_basket_two = (By.CSS_SELECTOR, "#AddToCart")
        self.delete_watch = (By.CSS_SELECTOR, "#CartDrawerItem-3 > div.product-cart-item-info > a.remove")
        self.delete_dyson = (By.CSS_SELECTOR, "#CartDrawerItem-2 > div.product-cart-item-info > a.remove")
        self.delete_macbook = (By.CSS_SELECTOR, "#CartDrawerItem-2 > div.product-cart-item-info > a.remove")
        self.btn_close_bascet = (By.CSS_SELECTOR, "#Cart-Drawer > div > div.side-panel-header > div > side-panel-close")





    def click_btn_all_product(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_all_product)).click()

    def click_btn_product_cart(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_product_cart)).click()

    def click_btn_add_basket(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_add_basket)).click()

    def click_btn_close(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_close)).click()

    def click_btn_home(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_home)).click()

    def click_btn_search(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_search)).click()

    def search_write(self, search_input):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.presence_of_element_located(self.search_input))
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().send_keys(search_input).send_keys(Keys.ENTER).perform()

    def click_btn_prodct_cart(self):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.presence_of_element_located(self.btn_prodct_cart))
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().perform()

    def click_btn_add_basket_two(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_add_basket_two)).click()

    def click_delete_watch(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.delete_watch)).click()

    def click_delete_dyson(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.delete_dyson)).click()

    def click_delete_macbook(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.delete_macbook)).click()

    def click_btn_close_bascet(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_close_bascet)).click()











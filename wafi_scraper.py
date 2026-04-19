"""Test Stop & Shop search. Non-US IPs might be blocked."""
from seleniumbase import SB
from dict_to_csv import map_to_csv
with SB(uc=True, test=True, ad_block=True) as sb:
    url = "https://wafi4.com/ar/category/YAKlER"
    sb.activate_cdp_mode(url)
    sb.sleep(10)
    if not sb.is_element_present("#mainnav"):
        sb.refresh()
        sb.sleep(2.6)
        sb.wait_for_element("#mainnav", timeout=3)
    # query = "Fresh Turkey"
    # required_text = "Turkey"
    # search_box = 'input[type="search"]'
    # sb.wait_for_element(search_box)
    # sb.sleep(1.2)
    # sb.press_keys(search_box, query)
    # sb.sleep(1.2)
    # sb.click("button.search-btn")
    # sb.sleep(3.2)
    # print('*** Stop & Shop Search for "%s":' % query)
    # print('    (Results must contain "%s".)' % required_text)
    # print('    (Results cannot contain "Out of Stock")')
    text_items = []
    item_selector = "div.product-card__content"
    items = sb.find_elements(item_selector)
    for item in items:
        sb.sleep(0.06)
        text_items.append(item.text)
        print("* " + item.text)
    map_to_csv({"col_name": "Product Name", "values": text_items}, filename="wafi.csv")
        
        

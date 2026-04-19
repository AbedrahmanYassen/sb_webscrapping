from seleniumbase import SB
import csv
import re
from dict_to_csv import store_to_csv
from utils import clean_and_check



def scrape_google_maps(search_query):
    # 'uc=True' activates Undetected-Chromedriver mode
    with SB(uc=True, test=True) as sb:
        url = f"https://www.google.com/maps/search/{search_query.replace(' ', '+')}"
        sb.driver.uc_open_with_reconnect(url, reconnect_time=3)        
        if sb.is_element_visible('button[aria-label="Accept all"]'):
            sb.click('button[aria-label="Accept all"]')
        results_selector = 'div[role="feed"]'
        print("Failed Here : 2")
        for _ in range(3): 
            sb.execute_script(f"document.querySelector('{results_selector}').scrollBy(0, 2000);")
            sb.sleep(2) 
        print("Failed Here : 3")


        listings = sb.find_elements('a[href*="/maps/place/"]')
        
        
        print("Failed Here : 4")
        scraped_data = []
        name = ""
        location = ""
        phone = ""
        for link in listings:
            try :
                # link.click()
                # name = link.get_attribute("aria-label").split("·")[0].strip()
                # sb.wait_for_text(name, "h1.DUwDvf.lfPIob", timeout=50)
                # name = sb.get_text("h1.DUwDvf.lfPIob")
                full_label = link.get_attribute("aria-label")
                name_from_list = full_label.split("·")[0].strip()
                name = name_from_list 
                mobile  = link.get_attribute("span.UsdlK")
                location = ""
                old_title = sb.get_text("h1.DUwDvf.lfPIob") if sb.is_element_present("h1.DUwDvf.lfPIob") else ""
                link.click()
                sb.wait_for_element_not_visible(f'h1:contains("{old_title}")', timeout=5)
                sb.wait_for_element_visible("h1.DUwDvf.lfPIob", timeout=10)
                actual_name = sb.get_text("h1.DUwDvf.lfPIob")
                print(f"Successfully loaded: {actual_name}")
                target_selector = ".Io6YTe.fontBodyMedium.kR99db.fdkmkc"
                details_elements = sb.find_elements(target_selector)
                extracted_details = [el.text for el in details_elements]
                # print(f"Name: {name}")
                location = extracted_details[0] if len(extracted_details) > 0 else "N/A"
                if len(extracted_details) > 1 and clean_and_check(extracted_details[1]):
                    phone = extracted_details[1]
                else :
                    phone = "N/A"
                print(f"Location: {location}")
                print(f"Phone: {phone}")
                print("-" * 40)

                if actual_name:
                    scraped_data.append({
                        "name": actual_name,
                        "location": location,
                        "phone": phone,
                    })
            except Exception as e:
                print(f"Error processing link: {e}")
                continue
            
        return scraped_data




results = scrape_google_maps("retail jewellers in Delhi")

store_to_csv(results)

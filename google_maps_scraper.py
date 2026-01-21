from seleniumbase import SB
import csv
import re


def clean_and_check(phone_string):
    # Remove all non-numeric characters except the '+'
    clean_number = re.sub(r'[^\d+]', '', phone_string)
    
    # Check if the result looks like a phone number
    return len(clean_number) >= 10 and clean_number.replace('+', '').isdigit()

def scrape_google_maps(search_query):
    # 'uc=True' activates Undetected-Chromedriver mode
    with SB(uc=True, test=True) as sb:
        url = f"https://www.google.com/maps/search/{search_query.replace(' ', '+')}"
        sb.driver.uc_open_with_reconnect(url, reconnect_time=3)
        
        # Handle the initial "Accept Cookies" or Consent pop-up (if it appears)
        if sb.is_element_visible('button[aria-label="Accept all"]'):
            sb.click('button[aria-label="Accept all"]')
        # Select the results side-panel (it usually has a specific class or role)
        results_selector = 'div[role="feed"]'
        print("Failed Here : 2")
        for _ in range(10): 
            sb.execute_script(f"document.querySelector('{results_selector}').scrollBy(0, 2000);")
            sb.sleep(2) # Give it time to load new items
        # Find all business links in the results
        # These are usually <a> tags with a specific href pattern
        print("Failed Here : 3")


        listings = sb.find_elements('a[href*="/maps/place/"]')
        
        
        print("Failed Here : 4")
        scraped_data = []
        for link in listings:
            try :
                link.click()
                name = link.get_attribute("aria-label").split("·")[0].strip()
                name = sb.get_text("h1.DUwDvf.lfPIob")
                target_selector = ".Io6YTe.fontBodyMedium.kR99db.fdkmkc"
                details_elements = sb.find_elements(target_selector)
                extracted_details = [el.text for el in details_elements]
                print(f"Name: {name}")
                location = extracted_details[0] if len(extracted_details) > 0 else "N/A"
                if len(extracted_details) > 1 and clean_and_check(extracted_details[1]):
                    phone = extracted_details[1]
                else :
                    phone = "N/A"
                print(f"Location: {location}")
                print(f"Phone: {phone}")
                print("-" * 40)

                if name:
                    scraped_data.append({
                        "name": name,
                        "location": location,
                        "phone": phone,
                    })
            except Exception as e:
                print(f"Error processing link: {e}")
                continue
            
        return scraped_data



def store_to_csv(data, filename="google_maps_results.csv"):

    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        fieldnames = ["name", "location", "phone"]  # These must match your dictionary keys
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()  # Write the header row
        writer.writerows(data) # Write all data rows

    print(f"Data successfully saved to {filename}")
results = scrape_google_maps("retail jewellers in Delhi")

store_to_csv(results)

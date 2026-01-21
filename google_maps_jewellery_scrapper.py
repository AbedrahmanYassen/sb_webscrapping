from seleniumbase import SB
import csv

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
        for _ in range(3): 
            sb.execute_script(f"document.querySelector('{results_selector}').scrollBy(0, 2000);")
            sb.sleep(2) # Give it time to load new items
        # Find all business links in the results
        # These are usually <a> tags with a specific href pattern
        print("Failed Here : 3")
        listings = sb.find_elements('a[href*="/maps/place/"]')
        
        print("Failed Here : 4")
        scraped_data = []
        for link in listings:
            name = link.get_attribute("aria-label")
            if name:
                scraped_data.append({
                    "name": name,
                    "url": link.get_attribute("href")
                })
        
        return scraped_data

def store_to_csv(data, filename="google_maps_results.csv"):


# File name

# Writing to CSV
# 'newline=""' is important to prevent blank lines on Windows
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        fieldnames = ["name", "url"]  # These must match your dictionary keys
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()  # Write the header row
        writer.writerows(data) # Write all data rows

    print(f"Data successfully saved to {filename}")
results = scrape_google_maps("coffee shops in New York")

store_to_csv(results)


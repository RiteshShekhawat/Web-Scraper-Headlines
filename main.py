
import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = soup.find_all("span", class_="titleline")

    print("\n===== LATEST TECH HEADLINES =====\n")

    with open("headlines.txt", "w", encoding="utf-8") as file:

        for index, headline in enumerate(headlines, start=1):
            title = headline.find("a").text

            print(f"{index}. {title}")

            file.write(f"{index}. {title}\n")

    print("\nHeadlines saved successfully in headlines.txt!")

except requests.exceptions.RequestException as error:
    print("Error: Unable to fetch headlines.")
    print("Details:", error)

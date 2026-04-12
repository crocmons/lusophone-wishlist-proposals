import csv
import requests  # pip install requests

import utils.transport
import utils.session
def url_status_code(url):
    try:
        response = requests.head(url, timeout=5)
        return response.status_code
    except requests.exceptions.Timeout:
        return "Error: Request timed out"
    except requests.exceptions.RequestException as e:
        return f"{e}"
    
def urls_from_csv(csv_file):
    urls = []
    with open(csv_file, 'r', encoding="utf-8-sig") as file:  # utf-8-sig is used to remove the BOM character
        csv_reader = csv.reader(file)
        next(csv_reader)  # Skip the header row

        for row in csv_reader:
            if row:
                urls.append(row[0].strip())   # The Actual URL starts from the first column and strip() for any extra whitespace or BOM
    return urls


def main():
    csv_file = "Task 2 - Intern.csv"
    urls = urls_from_csv(csv_file)

    for url in urls:
        status_code = url_status_code(url)
        print(f"({status_code}) {url}")


if __name__ == "__main__":
    main()

import csv
import requests  # pip install requests

def url_status_code(url):
    try:
        response = requests.get(url, timeout=5)
        return response.status_code
    except requests.exceptions.Timeout:
        return "Error: Request timed out"
    except requests.exceptions.RequestException as e:
        return f"{e}"
    
def urls_from_csv(csv_file):
    urls = []
    with open(csv_file, 'r', encoding="utf-8-sig") as file:  # utf-8-sig is used to remove the BOM character
        csv_reader = csv.reader(file)

        for row in csv_reader:
            if row and row[0].lower() != 'urls':  # Skip header and empty rows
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

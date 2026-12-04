import argparse
import requests
from typing import Dict, List, Union
from bs4 import BeautifulSoup

# Function to read a public Google doc and extract its contents text.
# Input is the Google doc URL
# Output is the text contents of the Google doc
def read_input_google_doc(url: str) -> str:
    # The requests library is used to make the HTTP GET request to the Google doc URL
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    # The BeautifulSoup library is used to parse the HTML content of the response into a structure which can be searched for fields like contents.
    soup = BeautifulSoup(response.text, "html.parser")
    content = soup.find(id="contents")
    if content is None:
        raise ValueError("Could not find the field contents in the HTML object.")

    return content.get_text(separator="\n", strip=True)

# Function to parse the contents of the Google doc and save them as a list of dictionaries
# Assuming each row contains x-coordinate, character, and y-coordinate columns.
def parse_coordinates(contents: str) -> List[Dict[str, Union[int, str]]]:
    lines = [line.strip() for line in contents.splitlines() if line.strip()]

    # Declares the headers of the input table containing column names x-coordinate, Character, y-coordinate.
    headers = [
        "x-coordinate",
        "Character",
        "y-coordinate",
    ]

    # After parsing the HTML contents, each column value of the table is represented as a line in a list of lines seperated by newlines.
    # Assuming that the input file might contain some extra lines before the table, we will search for the headers in the list of lines and start parsing table values from there.    
    for start in range(len(lines) - len(headers) + 1):
        if [line.lower() for line in lines[start:start + len(headers)]] == [header.lower() for header in headers]:
            lines = lines[start + len(headers):]
            break

    # Raise exception if number of lines is not a multiple of 3 as expected.
    if len(lines) % 3 != 0:
        raise ValueError("Expected contents to be in format {x-coordinate, Character, y-coordinate}, but there seems to be a mismatch in the number of lines. Each row should have 3 lines.")

    # Extract the triplet (x-coordinate, Character, y-coordinate) from each row in the table and append to the list rows.
    rows = []
    for index in range(0, len(lines), 3):
        try:
            x_coordinate = int(lines[index])
            Character = lines[index + 1]
            y_coordinate = int(lines[index + 2])
        except ValueError as exc:
            raise ValueError(f"Invalid coordinate value found in row number: {index // 3 + 1}")

        rows.append({
            "x-coordinate": x_coordinate,
            "Character": Character,
            "y-coordinate": y_coordinate,
        })

    return rows

# Function to render the grid based on the coordinates in the table.
def render_grid(rows: List[Dict[str, Union[int, str]]]) -> str:
    if not rows:
        return ""

    coordinates = []
    for row in rows:
        x_coordinate = int(row["x-coordinate"])
        y_coordinate = int(row["y-coordinate"])
        coordinates.append((x_coordinate, y_coordinate))
    
    if any(x < 0 or y < 0 for x, y in coordinates):
        raise ValueError("Coordinates must be non-negative")

    x_values = []
    y_values = []
    for coordinate in coordinates:
        x_values.append(coordinate[0])
        y_values.append(coordinate[1])

    # max_x would represent width of the grid and max_y would represent the height of the grid. 
    # The grid is initialized with spaces and then filled with characters based on the coordinates.
    max_x = max(x_values)
    max_y = max(y_values)
    grid = [[" " for grid_column in range(max_x + 1)] for grid_row in range(max_y + 1)]

    # Finally iterate through each row and fill the grid based on the (x, y) coordinates with the corresponding character.
    for index in range(len(rows)):
        row = rows[index]
        x_coordinate, y_coordinate = coordinates[index]
        grid[max_y - y_coordinate][x_coordinate] = str(row["Character"])

    return "\n".join("".join(line).rstrip() for line in grid)

# Primary Wrapper function that takes in the Google doc URL as input, retrieves and parses data in the document and prints the grid of characters.
def print_grid_from_google_doc(url: str) -> None:
    contents = read_input_google_doc(url)
    rows = parse_coordinates(contents)
    print(render_grid(rows))

# Main function to parse the input URL arguments and then invoke functions to read the Google doc, parse coordinates and render the grid.
def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("url", help="Input URL of the Google Doc")
    args = parser.parse_args()

    try:
        print_grid_from_google_doc(args.url)
    except (ValueError, requests.RequestException) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()

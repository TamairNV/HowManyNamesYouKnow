import bz2
import glob
import csv
import multiprocessing as mp
import os


NAMES_LIST_FILE = "wikidata_names_final.csv" 
DATA_FILES_PATH = "data/pageviews-*-user.bz2" # Path to bz2 files
OUTPUT_FILE = "name_popularity_results.csv"

def process_single_file(filename):
    """Processes one .bz2 file and returns a dictionary of counts."""
    print(f"-> Processing: {os.path.basename(filename)}")
    
    # Load names into a SET for O(1) instant lookup

    valid_names = set()
    try:
        with open(NAMES_LIST_FILE, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                # Wikidata titles have spaces; Pageview files use underscores
                name = row[1].replace(" ", "_")
                valid_names.add(name)
    except FileNotFoundError:
        print(f"Error: {NAMES_LIST_FILE} not found!")
        return {}

    local_counts = {}

    # Open the compressed file and stream it line-by-line
    try:
        with bz2.open(filename, "rt") as f:
            for line in f:
                if line.startswith("en.wikipedia "):
                    parts = line.split()
            
                    # [0]Project [1]Title [2]PageID [3]Platform [4]Views [5]Hourly
                    if len(parts) < 5:
                        continue
                    
                    title = parts[1]
                
                    if title in valid_names:
                        try:
                            views = int(parts[4])
                            local_counts[title] = local_counts.get(title, 0) + views
                        except ValueError:
                            continue
                            
    except EOFError:
        print(f"Warning: {os.path.basename(filename)} is corrupted or truncated. Saved partial counts.")
    except Exception as e:
        print(f"Unexpected error reading {os.path.basename(filename)}: {e}")
                        
    print(f"<- Finished: {os.path.basename(filename)}")
    return local_counts

if __name__ == "__main__":

    files = sorted(glob.glob(DATA_FILES_PATH))
    
    if not files:
        print("No data files found in the specified path!")
        exit()

    print(f"Starting analysis on {len(files)} files using {mp.cpu_count()} CPU cores...")


    with mp.Pool(processes=mp.cpu_count()) as pool:
        results = pool.map(process_single_file, files)


    print("Merging results...")
    total_popularity = {}
    for report in results:
        for name, count in report.items():
            total_popularity[name] = total_popularity.get(name, 0) + count

    # Sort by most popular and save to CSV
    print(f"Saving results to {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("Name,Total_Views\n")
        # Sort by value (views) in descending order
        sorted_results = sorted(total_popularity.items(), key=lambda x: x[1], reverse=True)
        for name, count in sorted_results:
            f.write(f"{name},{count}\n")

    print("\nDONE")

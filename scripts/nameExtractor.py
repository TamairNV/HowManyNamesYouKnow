import sys
import orjson
import csv


def load_codes(filename):
    codes = set()
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            next(f) 
            for line in f:
                
                q_id = line.strip().split('/')[-1]
                if q_id.startswith('Q'):
                    codes.add(q_id)
    except FileNotFoundError:
        print(f"Make sure {filename} is in the same folder!")
    return codes

print("Loading massive category trees into memory...")


FICTIONAL = load_codes('FictionalSubClasses.csv')
MYTH_ANIMAL = load_codes('GodsAndAnimalsClasses.csv')
HUMAN = {'Q5'}

TARGET_CLASSES = HUMAN | FICTIONAL | MYTH_ANIMAL
print(f"Loaded {len(FICTIONAL)} Fictional and {len(MYTH_ANIMAL)} Myth/Animal sub-categories.")

output_file = "wikidata_names_final.csv"


with open(output_file, 'w', newline='', encoding='utf-8') as f_out:
    writer = csv.writer(f_out)
    writer.writerow(["ID", "Name", "Category"])
    
    count = 0
    found = 0

    for line in sys.stdin:
        if '"enwiki":{"site":"enwiki"' not in line:
            continue
            
        line = line.strip()
        if line in ["[", "]"]: continue
        if line.endswith(","): line = line[:-1]

        try:
            item = orjson.loads(line)
            wiki_title = item.get('sitelinks', {}).get('enwiki', {}).get('title')
            if not wiki_title:
                continue
                
            claims = item.get('claims', {}).get('P31', [])
            item_classes = set()
            
            for c in claims:
                snak = c.get('mainsnak', {})
                if snak.get('snaktype') == 'value' and 'datavalue' in snak:
                    val = snak['datavalue'].get('value', {})
                    if isinstance(val, dict) and 'id' in val:
                        item_classes.add(val['id'])
            

            match = item_classes.intersection(TARGET_CLASSES)
            
            if match:
                q_id = item.get('id', 'Unknown')
                
           
                if 'Q5' in match: category = "Human"
                elif match.intersection(FICTIONAL): category = "Fictional"
                elif match.intersection(MYTH_ANIMAL): category = "Myth/Animal/Deity"
                else: category = "Other"
                    
                writer.writerow([q_id, wiki_title, category])
                found += 1
            
            count += 1
            if count % 100000 == 0:
                print(f"Parsed {count} enwiki pages... Found {found} names.")
                f_out.flush() 

        except Exception:
            pass 

print(f"Done! Total names extracted: {found}")


"""

tmux new -s name_extraction
pigz -dc ../wiki/latest-all.json.gz | python3 scripts/nameExtractor.py > output.log
tmux attach -t name_extraction

"""




import sys
import orjson
import csv

output_file = "wikidata_names_final.csv"
TARGET_CLASSES = {'Q5', 'Q95074', 'Q39201', 'Q11073', 'Q3629221', 'Q729', 'Q427443'}

print("Starting the extraction...")

with open(output_file, 'w', newline='', encoding='utf-8') as f_out:
    writer = csv.writer(f_out)
    writer.writerow(["ID", "Name", "Category"])
    
    count = 0
    found = 0

    for line in sys.stdin:
        #string skip
        if '"enwiki":{"site":"enwiki"' not in line:
            continue
            
        line = line.strip()
        if line in ["[", "]"]: continue
        if line.endswith(","): line = line[:-1]

        try:
            #Rust-powered JSON parser
            item = orjson.loads(line)
            
            # 3. Safe extraction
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
                elif match.intersection({'Q95074', 'Q39201', 'Q11073'}): category = "Fictional/Mythological"
                elif 'Q3629221' in match: category = "Deity"
                else: category = "Animal/Creature"
                    
                writer.writerow([q_id, wiki_title, category])
                found += 1
            
            count += 1
            if count % 100000 == 0:
                print(f"Parsed {count} enwiki pages... Found {found} names.")
                f_out.flush() 

        except Exception:
            pass # Silently ignore corrupted lines

print(f"Done! Total names found: {found}")

#run with pigz -dc ../wiki/latest-all.json.gz | python3 fast_extract.py



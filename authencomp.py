import json
import os



# ) the product JSON files stay separated per brand.
# 2) when program starts, I load all of them into RAM (into a python dict). I do NOT create a full.json file on disk.
# 3) “scans.json” is a separate file that stores only:
# {
#    "<product_id>" : <scan_count>
# }
# 4) whenever a product is searched, I:
# read the scans.json
# increment the counter for that ID
# write back scans.json
# 5) when program ends, nothing special happens. I do NOT delete anything.
# RAM will automatically flush.

class Principal:
    def __init__(self,company_name):
        merged_data = []
        self.merged_data = merged_data
        self.company_name = company_name
        directory_path = "./dataBases"
        try:
            with open("full.json",'r') as f:
                self.merged_data = json.load(f)
        except FileNotFoundError:
            for filename in os.listdir(directory_path):
                if filename.endswith('.json'):
                    with open(os.path.join(directory_path,filename), 'r') as f:
                        data = json.load(f)
                        if isinstance(data,list):
                            new_vars = {"Scanned_times":0}
                            for item in data:
                                for key, value in new_vars.items():
                                    item[key] = value
                                merged_data.append(item)
                            # merged_data.extend(data)  # Add all list items
                        else:
                            new_vars = {"Scanned_times":0}
                            for item in data:
                                for key, value in new_vars.items():
                                    item[key] = value
                                merged_data.append(item)
                            # merged_data.append(data)  # Add single object
            with open("full.json",'w') as f:
                json.dump(self.merged_data,f,indent=2)

    def findInData(self):  
        searchID = input("Pls enter full ID: ")
        found = False

        for item in self.merged_data:
            if item["id"] == searchID:
                for key, value in item.items():
                    print(f"{key}: {value}")
                item["Scanned_times"] += 1
                found = True
                with open("full.json", 'w') as f:
                    json.dump(self.merged_data, f, indent=2)
                break
        if not found:
            print("not found")    


r = Principal("company")
r.findInData()
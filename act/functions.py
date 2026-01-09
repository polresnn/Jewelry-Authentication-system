

# the id codes that are for the jewelry companies should only say the name of the product like "collection from love and the name of it", but inside the company Store 
# they could see the whole description of the piece to try and know what they selling

import secrets
import string
import json
from pathlib import Path

#generates unique ID for the pieces
def generator(length):
        dont_use = ['0','o','O','i','I','l']
        make_code = ''.join(c for c in string.ascii_letters + string.digits if c not in dont_use)
        return ''.join(secrets.choice(make_code)for i in range(length))

class Inventory:
    #init functino for all the variables that should be used inside the class, and creating the file or opening the file
    def __init__(self,company_name):
        self.company_name = company_name
        target_folder = Path("dataBases")
        file_name = f"data-{company_name}.json"
        target_folder.mkdir(parents=True,exist_ok=True)
        json_file_path = target_folder / file_name
        self.json_file_path = json_file_path
        try:
            with open(json_file_path) as l:
                data = json.load(l)
        except FileNotFoundError:
            print("File not found Creating new file")
            data = []
            with open(json_file_path,"w") as l:
                json.dump(data,l,indent=2)
        self.data = data
    



    #asks for the information of the piece so it then saves in data
    def compileInfo(self):
        repetition = int(input("how many ids do you need to make: "))
        type_of_jewelry = input("Name of the collection: ")
        name = input("Name of the product: ")
        initials = str(input("Enter the initial of the brand: "))
        for i in range(repetition):
            code = initials + '-' + generator(9)
            printing = {"id":code,"Collection":type_of_jewelry,"Product_name":name,"brand":self.company_name}
            self.data.append(printing) 
            with open(self.json_file_path, "w") as f:
                json.dump(self.data,f,indent=2)

    #lets you find the information of a piece thanks to the unique ID

    def findInData(self):
        searchID = input("Pls enter full ID: ")
        found = False
        for item in self.data: 
            if item["id"] == searchID:
                for key, value in item.items():
                    print(f"{key}: {value}")
                found = True
                
        with open(self.json_file_path,"w") as f:
            json.dump(self.data,f,indent=2)
        if not found:
            print("not found")

    #deletes the information of that jewelry piece by the ID

    def deletePiece(self):
        searchID = input("Pls enter full ID: ")
        found = False
        for item in self.data: 
            if item["id"] == searchID:
                self.data.remove(item) 
                print("You deleted: ")
                for key, value in item.items():
                    print(f"{key}: {value}")
                found = True
        with open(self.json_file_path,"w") as f:
            json.dump(self.data,f,indent=2)
        if not found:
            print("Not found")
    #prints out all the information from the json file
    def view_data(self):
        print("\n")
        for item in self.data: 
            for key, value in item.items():
                print(f"{key}: {value}")
            print("\n")

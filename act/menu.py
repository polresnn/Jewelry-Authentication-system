import os
from act import functions

def main(name):
    r = functions.Inventory(name)
    while True:
        print("\n")
        listOptions = ["View all jewelry storaged","Save new jewelry info","find jewelry in data by ID","Delete jewelry info by ID","EXIT"]
        actions = {1:r.view_data,2:r.compileInfo,3:r.findInData,4:r.deletePiece}

        for i in range(len(listOptions)):
            print(f"{i+1}.- {listOptions[i]}")
        options = int(input("Select a option number: "))
        if options > len(listOptions):
            print("thats not valid")
        elif options == len(listOptions):
            break
        elif options in actions:
            actions[options]()

import json

def read_personal_data():

    read_file = open("config/starting_point.json", "r")
    data = json.load(read_file)
    
    return data

def calculate_postions():

    pass

if __name__ == "__main__":
    
    read_personal_data()

    calculate_postions()
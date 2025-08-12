import json
import pickle
import numpy as np

__locations = None
__data_columns = None
__model = None

def get_estimated_price(location,sqft,bhk,bath):
    try:
        # Find the index of the location column
        loc_index = __data_columns.index(location.lower())
    except:
        loc_index = -1

    # Initialize an array of zeros with the same length as the number of columns in x
    X = np.zeros(len(__data_columns))
    X[0] = sqft
    X[1] = bath
    X[2] = bhk

    # Set the appropriate location column to 1



    if loc_index >= 0:
        X[loc_index] = 1


    return round(__model.predict([X])[0],2)


def get_location_names():
    return __locations

def load_saved_artifacts():
    print("loading saved artifacts")
    global __data_columns
    global __locations
    global __model
    with open("./artifacts/columns.json",'r') as f:
        __data_columns = json.load(f)['data_columns']
        __locations = __data_columns[3:]

    with open("./artifacts/bengaluru_house_data.pickle",'rb') as f:
        __model = pickle.load(f)
    print("Loading saved artifacts ... completed")

if __name__ == '__main__':
    load_saved_artifacts()
    print(get_location_names())
    print(get_estimated_price('Indira Nagar', 2000, 4, 4))
    print(get_estimated_price('Ejipura', 1000, 2, 2))
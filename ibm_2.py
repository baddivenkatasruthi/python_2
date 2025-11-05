# Cell 1: Load the dataset (adjust filename if needed)
# Replace 'kc_house_data.csv' with your file name if different.
possible_names = ["kc_house_data.csv", "housing.csv", "house_data.csv", "kc_house_data_clean.csv"]
for name in possible_names:
    if os.path.exists(name):
        datafile = name
        break
else:
    # if not found, try to list current dir and instruct user
    raise FileNotFoundError(f"Dataset not found. Put your dataset file (e.g. kc_house_data.csv) in this folder. Files here: {os.listdir('.')}")
    
df = pd.read_csv(datafile)
print("Loaded:", datafile, " Rows:", df.shape[0], "Cols:", df.shape[1])

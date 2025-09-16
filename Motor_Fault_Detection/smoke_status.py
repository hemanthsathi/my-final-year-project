import pandas as pd

# Assuming the dataset is stored in a CSV file, load it into a pandas DataFrame
# df = pd.read_csv('your_dataset.csv', header=None)  # If the dataset is in a CSV file
data = [
    [48759, 0, 45.0, 0, 0, 1, 1.0, 0, 176.48, 24.0, 'formerly smoked', 0],
    [39308, 1, 62.0, 0, 0, 1, 1.0, 1, 145.37, 33.3, 'Unknown', 0],
    [17148, 1, 57.0, 0, 0, 1, 1.0, 1, 189.57, 30.7, 'never smoked', 0],
    [68020, 1, 47.0, 0, 0, 1, 1.0, 1, 111.84, 33.7, 'Unknown', 0],
    [28414, 1, 50.0, 0, 0, 1, 1.0, 1, 103.48, 29.1, 'smokes', 0],
    [53998, 0, 21.0, 0, 0, 0, 1.0, 1, 58.66, 31.3, 'never smoked', 0],
    [40448, 1, 54.0, 0, 0, 1, 1.0, 1, 8196.63, 26.5, 'Unknown', 0]
]

# Creating DataFrame from the given dataset
df = pd.DataFrame(data, columns=['ID', 'gender', 'age', 'hypertension', 'heart_disease', 'ever_married', 
                                 'work_type', 'Residence_type', 'avg_glucose_level', 'bmi', 
                                 'smoking_status', 'stroke'])

# Removing rows where 'smoking_status' contains 'Unknown'
df = df[df['smoking_status'] != 'Unknown']

# Print the cleaned DataFrame
print(df)

# If you want to save the cleaned dataset back to a CSV
# df.to_csv('cleaned_dataset.csv', index=False)

# Import libraries:
import  pandas
import numpy
import matplotlib.pyplot as plt
import requests

# 1. Create a NumPy array of numbers from 1 to 10 and calculate the mean
array = np.arange(1, 11)
mean_value = np.mean(array)
print("NumPy array:", array)
print("Mean of the array:", mean_value)

# 2. Load a small dataset into a pandas DataFrame and display summary statistics
# Using a simple built-in dataset from seaborn for demonstration (requires internet if not cached)
url = "https://people.sc.fsu.edu/~jburkardt/data/csv/hw_200.csv"
df = pd.read_csv(url)
print("\nSummary statistics of the dataset:")
print(df.describe())

# 3. Fetch data from a public API using requests and print a key piece of information
# Using a free JSON placeholder API for demonstration
response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
if response.status_code == 200:
    data = response.json()
    print("\nFetched data from API:")
    print("Title of TODO item:", data["title"])
else:
    print("Failed to fetch data from API.")

# 4. Plot a simple line graph using matplotlib (e.g., a list of numbers)
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y, marker='o')
plt.title("Simple Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()

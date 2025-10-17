import pandas as pd

def main():
    df = pd.read_csv("data/patients.csv")
    df.head()
# Run basic descriptive statisctics using :
    df.describe()
    df['Sex'].value_counts()
    df['Diagnosis'].value_counts()

# Visualize the data : create a simple Plot using matplotlib
    import matplotlib.pyplot as plt
    plt.plot(df['Age'], df['Cholesterol'], marker='o')
    plt.xlabler('Age')
    plt.ylabler('Cholesterol')
    plt.title('Age vs Cholesterol')
    plt.show()

if __name__ == "__main__":
    main()

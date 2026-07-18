import matplotlib.pyplot as plt

def plot_category_expenses(category_expenses):
    plt.figure(figsize=(10, 6))
    category_expenses.plot(kind='bar')
    plt.title('Total Expenses by Category')
    plt.xlabel('Category')
    plt.ylabel('Total Amount')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    

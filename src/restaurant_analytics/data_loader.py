import os
from datetime import datetime, timedelta
import numpy as np
import pandas as pd

class DataLoader:
    """Load and manage restaurant data from CSV files."""

    def __init__(self, data_dir='data'):
        self.data_dir = data_dir

    def create_sample_data(self):
        """Create sample CSV files if they don't exist."""
        os.makedirs(self.data_dir, exist_ok=True)

        # Sales data
        sales_data = {
            'order_id': range(1, 101),
            'date': pd.date_range(start='2024-01-01', periods=100, freq='D'),
            'item_name': np.random.choice(['Burger', 'Pizza', 'Pasta', 'Salad', 'Steak', 'Sushi'], 100),
            'category': np.random.choice(['Main', 'Appetizer', 'Dessert', 'Beverage'], 100),
            'quantity': np.random.randint(1, 5, 100),
            'unit_price': np.random.uniform(8.99, 29.99, 100),
            'total_amount': np.random.uniform(10.00, 150.00, 100),
            'payment_method': np.random.choice(['Cash', 'Card', 'Mobile'], 100),
            'customer_id': np.random.randint(1, 50, 100)
        }
        sales_df = pd.DataFrame(sales_data)
        sales_df['total_amount'] = sales_df['quantity'] * sales_df['unit_price']
        sales_df.to_csv(f'{self.data_dir}/sales.csv', index=False)

        # Menu data
        menu_data = {
            'item_name': ['Burger', 'Pizza', 'Pasta', 'Salad', 'Steak', 'Sushi', 'Fries', 'Soda'],
            'category': ['Main', 'Main', 'Main', 'Main', 'Main', 'Main', 'Appetizer', 'Beverage'],
            'price': [12.99, 15.99, 13.99, 9.99, 24.99, 18.99, 5.99, 2.99],
            'cost': [4.50, 5.20, 4.80, 3.20, 10.00, 7.50, 1.80, 0.80],
            'prep_time_min': [15, 20, 18, 10, 25, 30, 8, 2]
        }
        menu_df = pd.DataFrame(menu_data)
        menu_df.to_csv(f'{self.data_dir}/menu.csv', index=False)

        # Customer data
        customer_data = {
            'customer_id': range(1, 51),
            'name': [f'Customer {i}' for i in range(1, 51)],
            'email': [f'customer{i}@email.com' for i in range(1, 51)],
            'join_date': pd.date_range(start='2023-01-01', periods=50, freq='W'),
            'total_visits': np.random.randint(1, 20, 50),
            'total_spent': np.random.uniform(50.00, 1000.00, 50)
        }
        customer_df = pd.DataFrame(customer_data)
        customer_df.to_csv(f'{self.data_dir}/customers.csv', index=False)

        print("✓ Sample data created successfully!")
        return sales_df, menu_df, customer_df

    def load_sales(self):
        """Load sales data."""
        return pd.read_csv(f'{self.data_dir}/sales.csv', parse_dates=['date'])

    def load_menu(self):
        """Load menu data."""
        return pd.read_csv(f'{self.data_dir}/menu.csv')

    def load_customers(self):
        """Load customer data."""
        return pd.read_csv(f'{self.data_dir}/customers.csv', parse_dates=['join_date'])
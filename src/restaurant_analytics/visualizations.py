import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class Visualizations:
    """Create visualizations for restaurant analytics."""

    def __init__(self, output_dir='visualizations'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        sns.set_style("whitegrid")

    def create_revenue_chart(self, revenue_data):
        """Create revenue over time chart."""
        plt.figure(figsize=(10, 6))
        plt.plot(revenue_data.index, revenue_data.values, marker='o', linewidth=2)
        plt.title('Daily Revenue Trend', fontsize=14, fontweight='bold')
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Revenue ($)', fontsize=12)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/revenue_trend.png', dpi=300)
        plt.close()
        print("✓ Saved: revenue_trend.png")

    def create_category_pie_chart(self, category_data):
        """Create category distribution pie chart."""
        plt.figure(figsize=(8, 8))
        plt.pie(category_data, labels=category_data.index, autopct='%1.1f%%',
                startangle=90, colors=plt.cm.Set3.colors)
        plt.title('Revenue by Category', fontsize=14, fontweight='bold')
        plt.axis('equal')
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/category_distribution.png', dpi=300)
        plt.close()
        print("✓ Saved: category_distribution.png")

    def create_popular_items_bar(self, popular_items):
        """Create bar chart of popular items."""
        plt.figure(figsize=(10, 6))
        bars = plt.barh(popular_items.index, popular_items['total_amount'], color='steelblue', alpha=0.8)
        plt.title('Top 5 Revenue-Generating Items', fontsize=14, fontweight='bold')
        plt.xlabel('Revenue ($)', fontsize=12)
        plt.ylabel('Menu Item', fontsize=12)
        plt.gca().invert_yaxis()

        for i, (bar, value) in enumerate(zip(bars, popular_items['total_amount'])):
            plt.text(bar.get_width() + 50, bar.get_y() + bar.get_height() / 2,
                     f'${value:.0f}', va='center', fontsize=10)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/popular_items.png', dpi=300)
        plt.close()
        print("✓ Saved: popular_items.png")

    def create_profit_margin_chart(self, profit_data):
        """Create profit margin visualization."""
        fig, ax = plt.subplots(figsize=(10, 6))
        x = np.arange(len(profit_data.index))
        width = 0.35

        bars1 = ax.bar(x - width / 2, profit_data['total_amount'], width, label='Revenue', color='#3498db', alpha=0.8)
        bars2 = ax.bar(x + width / 2, profit_data['profit'], width, label='Profit', color='#2ecc71', alpha=0.8)

        ax.set_xlabel('Menu Item', fontsize=12)
        ax.set_ylabel('Amount ($)', fontsize=12)
        ax.set_title('Revenue vs Profit by Item', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(profit_data.index, rotation=45, ha='right')
        ax.legend()
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/profit_analysis.png', dpi=300)
        plt.close()
        print("✓ Saved: profit_analysis.png")
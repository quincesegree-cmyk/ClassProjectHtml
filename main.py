import sys
import os

# Get the directory where main.py is located (root folder)
root_dir = os.path.dirname(os.path.abspath(__file__))

# Add BOTH src folder AND root folder to path
sys.path.insert(0, os.path.join(root_dir, 'src'))  # For restaurant_analytics package
sys.path.insert(0, root_dir)  # For visualization.py at root level

# Now imports will work
from restaurant_analytics.data_loader import DataLoader
from restaurant_analytics.sales_analyzer import SalesAnalyzer
from restaurant_analytics.api_client import APIClient
from restaurant_analytics.visualizations import Visualizations

def main():
    print("=" * 60)
    print("🍽️ SUNSHINE RESTAURANT ANALYTICS SYSTEM") 
    print("=" * 60)

    print("\n Step 1: Loading Data...")
    loader = DataLoader()

    try:
        sales_df = loader.load_sales()
        menu_df = loader.load_menu()
        customer_df = loader.load_customers()
        print("✓ Loaded existing data")
    except FileNotFoundError:
        print("⚠ Data files not found. Creating sample data...")
        sales_df, menu_df, customer_df = loader.create_sample_data()

    print(f" • Sales records: {len(sales_df)}")
    print(f" • Menu items: {len(menu_df)}")
    print(f" • Customers: {len(customer_df)}")

    print("\n📈 Step 2: Analyzing Sales...")
    analyzer = SalesAnalyzer(sales_df, menu_df, customer_df)

    revenue_summary = analyzer.get_revenue_summary()
    popular_items = analyzer.get_popular_items()
    category_perf = analyzer.get_category_performance()
    profit_margins = analyzer.calculate_profit_margins()

    print(f" • Total Revenue: ${revenue_summary['total_revenue']:.2f}")
    print(f" • Total Orders: {revenue_summary['total_orders']}")
    print(f" • Avg Order Value: ${revenue_summary['avg_order_value']:.2f}")

    print("\n Step 3: Fetching External Data...")
    api_client = APIClient()
    weather_data = api_client.get_weather_data(city='New York', days=7)

    if weather_data:
        print(f" • Weather data fetched: {len(weather_data['temperatures'])} days")

    print("\n📊 Step 4: Creating Visualizations...")
    viz = Visualizations()

    viz.create_revenue_chart(revenue_summary['daily_revenue'])
    viz.create_category_pie_chart(category_perf[('total_amount', 'sum')])
    viz.create_popular_items_bar(popular_items)
    viz.create_profit_margin_chart(profit_margins)

    print("\n🔍 Step 5: Key Insights")
    print("-" * 60)

    print("\n🏆 Top 3 Revenue-Generating Items:")
    # ADD  .head(3) HERE TO MATCH THE HEADER:
    for i, (item, row) in enumerate(popular_items.head(3).iterrows(), 1):
        print(f"  {i}. {item}: ${row['total_amount']:.2f}")

    print("\n💰 Profitability Analysis:")
    top_profit = profit_margins.head(3)
    for item, row in top_profit.iterrows():
        print(f"  • {item}: ${row['profit']:.2f} profit ({row['margin_percent']:.1f}% margin)")

    print("\n" + "=" * 60)
    print("✅ Analysis complete! Check the 'visualizations' folder for charts.")
    print("=" * 60)

if __name__ == "__main__":
    main()
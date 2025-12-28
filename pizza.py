import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class PizzaSalesAnalyzer:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)
        self.prepare_data()

    # -------------------- Data Preparation --------------------
    def prepare_data(self):
        self.df['order_date'] = pd.to_datetime(self.df['order_date'])
        self.df['order_time'] = pd.to_datetime(
            self.df['order_time'], format='%H:%M:%S'
        )

        self.df['day_of_week'] = self.df['order_date'].dt.day_name()
        self.df['hour'] = self.df['order_time'].dt.hour
        self.df['month'] = self.df['order_date'].dt.month_name()
        self.df['total_price'] = self.df['unit_price'] * self.df['quantity']

    # -------------------- Basic Information --------------------
    def data_overview(self):
        print(self.df.head())
        print(self.df.info())
        print(self.df.describe())

    # -------------------- Revenue Analysis --------------------
    def revenue_analysis(self):
        total_revenue = self.df['total_price'].sum()
        avg_order_value = (
            self.df.groupby('order_id')['total_price'].sum().mean()
        )

        print(f"Total Revenue: ${total_revenue:.2f}")
        print(f"Average Order Value: ${avg_order_value:.2f}")

    # -------------------- Pizza Sales Analysis --------------------
    def pizza_sales_analysis(self):
        pizza_sales = (
            self.df.groupby('pizza_name')['quantity']
            .sum()
            .sort_values(ascending=False)
        )

        print("\nTop 5 Best Selling Pizzas:")
        print(pizza_sales.head(5))

        print("\nTop 5 Worst Selling Pizzas:")
        print(pizza_sales.tail(5))

        return pizza_sales

    # -------------------- Time Based Analysis --------------------
    def peak_hour_analysis(self):
        return self.df.groupby('hour')['quantity'].sum()

    def orders_by_day(self):
        return self.df.groupby('day_of_week')['order_id'].count()

    # -------------------- Visualization --------------------
    def plot_peak_hours(self, peak_hours):
        sns.set(style="whitegrid")
        plt.figure(figsize=(10, 6))
        sns.lineplot(x=peak_hours.index, y=peak_hours.values, marker='o')
        plt.title("Total Pizzas Sold by Hour")
        plt.xlabel("Hour of Day")
        plt.ylabel("Number of Pizzas")
        plt.xticks(range(0, 24))
        plt.tight_layout()
        plt.show()

    def plot_orders_by_day(self, orders_by_day):
        day_order = orders_by_day.reindex(
            ['Monday', 'Tuesday', 'Wednesday', 'Thursday',
             'Friday', 'Saturday', 'Sunday']
        )

        plt.figure(figsize=(10, 6))
        sns.barplot(
            x=day_order.index,
            y=day_order.values,
            hue=day_order.index,
            palette='viridis',
            legend=False
        )
        plt.title("Orders by Day of Week")
        plt.xlabel("Day of Week")
        plt.ylabel("Number of Orders")
        plt.tight_layout()
        plt.show()

    def plot_top_pizzas(self, pizza_sales):
        plt.figure(figsize=(12, 6))
        sns.barplot(
            x=pizza_sales.head(10).values,
            y=pizza_sales.head(10).index,
            hue=pizza_sales.head(10).index,
            palette='magma',
            legend=False
        )
        plt.title("Top 10 Best Selling Pizzas")
        plt.xlabel("Number Sold")
        plt.ylabel("Pizza Name")
        plt.tight_layout()
        plt.show()

    # -------------------- Seating Utilization --------------------
    def seating_utilization(self):
        total_orders = self.df['order_id'].nunique()
        avg_seats_used = total_orders * 2
        capacity = 60

        utilization = (avg_seats_used / (capacity * 365 * 3)) * 100
        print(f"Estimated Seating Utilization: {utilization:.2f}%")


# -------------------- Main Execution --------------------
def main():
    analyzer = PizzaSalesAnalyzer("pizza_sales.csv")

    analyzer.data_overview()
    analyzer.revenue_analysis()

    pizza_sales = analyzer.pizza_sales_analysis()
    peak_hours = analyzer.peak_hour_analysis()
    orders_by_day = analyzer.orders_by_day()

    analyzer.plot_peak_hours(peak_hours)
    analyzer.plot_orders_by_day(orders_by_day)
    analyzer.plot_top_pizzas(pizza_sales)

    analyzer.seating_utilization()


if __name__ == "__main__":
    main()
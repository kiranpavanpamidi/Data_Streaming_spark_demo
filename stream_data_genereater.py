import pandas as pd
import time
import os
import random

# Input directory
input_path = "stream_input"

# Create directory if it doesn't exist
os.makedirs(input_path, exist_ok=True)

# Customers and products
customers = ["Rahul", "Amit", "Priya", "Neha", "Rohit"]

products = ["Laptop", "Mobile", "Tablet",
            "Headphones", "Keyboard", "Mouse"]

# Generate files continuously
file_count = 1
transaction_count = 1

print("Starting CSV Data Generator...")
print("Generating a new CSV file every 10 seconds")
print("Press CTRL+C to stop\n")

try:
    while True:

        data = []

        # Generate 5 transactions per file
        for i in range(90):

            transaction = {
                "Transaction_ID": f"T{transaction_count:03d}",
                "Customer": random.choice(customers),
                "Product": random.choice(products),
                "Amount": round(random.uniform(500, 60000), 2)
            }

            data.append(transaction)
            transaction_count += 1

        # Convert data into DataFrame
        df = pd.DataFrame(data)

        # Generate filename
        filename = f"data{file_count}.csv"

        filepath = os.path.join(input_path, filename)

        # Save CSV file
        df.to_csv(filepath, index=False)

        print(f"Generated: {filename}")
        print(df)

        file_count += 1

        # Wait for 10 seconds
        time.sleep(10)

except KeyboardInterrupt:
    print("\nData Generator Stopped!")
# Run this once to generate a sample contacts.xlsx
import pandas as pd

data = {
    "phone": ["919876543210", "919823456789", "919812345678"],
    "name": ["Rahul", "Priya", "Amit"],
    "message": [
        "Hi Rahul! Special offer just for you - 20% off today only!",
        "Hi Priya! We miss you, here's 30% off your next order.",
        ""  # Empty = will use SAME_MESSAGE
    ]
}

df = pd.DataFrame(data)
df.to_excel("contacts.xlsx", index=False)
print("contacts.xlsx created successfully!")

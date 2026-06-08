import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("reviews.csv")

# Store sentiments
sentiments = []

for review in data["Review"]:
    score = TextBlob(review).sentiment.polarity

    if score > 0:
        sentiments.append("Positive")
    elif score < 0:
        sentiments.append("Negative")
    else:
        sentiments.append("Neutral")

# Add results to dataset
data["Sentiment"] = sentiments

# Display results
print(data)

# Count sentiments
counts = data["Sentiment"].value_counts()

print("\nSummary:")
print(counts)

# Create chart
counts.plot(kind="bar")
plt.title("Sentiment Analysis Results")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.show()
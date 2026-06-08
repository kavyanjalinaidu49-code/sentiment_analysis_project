# Sentiment Analysis Using NLP

## Project Title
Sentiment Analysis of Customer Reviews Using Natural Language Processing (NLP)

## Project Description
This project analyzes customer reviews and classifies them into Positive, Negative, or Neutral sentiments using Natural Language Processing (NLP) techniques. The TextBlob library is used to calculate sentiment polarity, and the results are visualized using charts to understand public opinion.

## Objectives
- Analyze customer reviews.
- Classify reviews as Positive, Negative, or Neutral.
- Apply NLP techniques for sentiment detection.
- Understand public opinion from review data.
- Visualize sentiment distribution using charts.

## Technologies Used
- Python
- Pandas
- TextBlob
- Matplotlib
- VS Code

## Dataset
The dataset consists of customer reviews stored in a CSV file named `reviews.csv`.

### Sample Dataset

| Review |
|----------|
| This product is amazing |
| Very good quality |
| Fast delivery and excellent service |
| Bad quality product |
| Not satisfied with the purchase |
| Average product |
| Delivery was delayed |
| Excellent product and worth the money |
| Poor packaging |
| The product arrived yesterday |

## Required Libraries

Install the required libraries before running the project:

pip install pandas textblob matplotlib

## Project Structure

Sentiment_Analysis_Project/

├── reviews.csv

├── sentiment_analysis.py

└── README.md

## How to Run the Project

1. Create or download the dataset file `reviews.csv`.
2. Place the file in the project folder.
3. Open the project folder in VS Code.
4. Open Terminal.
5. Install required libraries:

pip install pandas textblob matplotlib

6. Run the Python file:

python sentiment_analysis.py

## Features

### 1. Sentiment Classification
Classifies customer reviews into:
- Positive
- Negative
- Neutral

### 2. NLP Techniques
Uses the TextBlob NLP library to analyze sentiment polarity and determine review sentiment.

### 3. Dataset Analysis
Reads and processes customer reviews from a CSV file.

### 4. Public Opinion Analysis
Counts the number of positive, negative, and neutral reviews to understand customer opinion.

### 5. Data Visualization
Generates a bar chart showing sentiment distribution.

## Sample Output

| Review | Sentiment |
|----------|----------|
| This product is amazing | Positive |
| Bad quality product | Negative |
| Average product | Neutral |

### Sentiment Summary

Positive Reviews: 4

Negative Reviews: 3

Neutral Reviews: 3

## Visualization
A bar chart is generated to display the distribution of Positive, Negative, and Neutral reviews.

## Future Enhancements
- Analyze larger datasets.
- Detect emotions such as happiness, anger, and sadness.
- Connect with social media platforms for live sentiment analysis.
- Develop an interactive web dashboard.

## Conclusion
This project demonstrates the use of Natural Language Processing (NLP) techniques to analyze customer reviews and classify sentiments. The results help understand public opinion and provide insights for business decision-making.

## Author
Kavya
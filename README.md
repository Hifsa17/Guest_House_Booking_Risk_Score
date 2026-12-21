
# Guest House Booking Risk Score

Project Description:

This project is developed for Hilltop Guest House.
The purpose is to generate sample hotel booking data
and identify bookings that may result in no-shows
or late cancellations.

All records are generated sample data.
No real guest information is used.

Dataset Information:

- Total Records: 2000
- Total Columns: 10
- File Name: guest_house_bookings.csv
- Technology: Python and Pandas

Data Dictionary:

| Column | Description | Allowed Values |
|---|---|---|
| Booking ID | Unique booking number | 1-2000 |
| Guests | Number of guests | 1-5 |
| Nights | Number of stay nights | 1-7 |
| Room type | Room category | Single, Double, Family |
| Lead time | Days before arrival | 0-60 |
| Deposit paid | Deposit payment status | Yes, No |
| Channel | Booking source | Website, Phone, Booking.com |
| Season | Booking season | Peak, Normal, Off season |
| Previous stays | Previous stays count | 0-5 |
| No-show or late cancellation | Booking outcome | 0 or 1 |

Target Variable

- 0 = Normal booking
- 1 = No-show or late cancellation

Tools Used:

- Python
- Pandas
- Jupyter Notebook
- Git
- GitHub


## Task 2: Booking Risk Model Comparison

 Models Used:
Three models were evaluated:

1. Baseline Model: Rule-based baseline  using the most frequent class.
2. Logistic Regression: A machine learning classification model.
3. Random Forest: An ensemble learning model using 100 decision trees.

 Train-Test Split:
- Training records: 1,600
- Testing records: 400
- Test size: 20%
- Random state: 42
- Cross-validation: 5-Fold Stratified Cross-Validation

 Model Evaluation Results

The dataset was divided into 80% training data (1,600 records) and 20% testing data (400 records), using random_state=42 and stratified splitting.

 Test Set and 5-Fold Cross-Validation Results

| Model | Test Accuracy | Test Precision | Test Recall | CV Accuracy | CV Precision | CV Recall |
|---|---:|---:|---:|---:|---:|---:|
| Rule-Based Baseline | 70.50% | 46.15% | 43.64% | 68.85% | 43.19% | 41.01% |
| Logistic Regression | 71.25% | 39.13% | 8.18% | 72.30% | 49.92% | 9.62% |
| Random Forest | 64.75% | 37.19% | 40.91% | 64.15% | 36.51% | 40.66% |

The rule-based baseline classifier is included only as a reference model. It achieved 72.50% test accuracy but 0% precision and recall because it always predicts the majority class.

Data Notice:
This dataset contains randomly generated sample
records for educational and machine learning purposes.
It does not contain real customer or guest records.

 Model Comparison and Conclusion

The Rule-Based Baseline uses two columns: Lead time and Deposit paid. It predicts a high-risk booking when the lead time is greater than 30 days and no deposit has been paid.

Logistic Regression achieved the highest cross-validation accuracy (72.30%) and precision (49.92%), but its recall was low (9.62%). The Rule-Based Baseline achieved a better recall of 41.01%, while Random Forest achieved 40.66%.

The Rule-Based Baseline is useful for identifying more risky bookings in this dataset. Logistic Regression is more precise, but it misses many risky bookings. Therefore, the best model depends on the project's priority. More data and further testing are needed before using these models in a real guest house.

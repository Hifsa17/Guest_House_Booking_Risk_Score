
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

1. Baseline Model: Rule-based baseline using the lead time and deposit paid.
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


Data Notice:
This dataset contains randomly generated sample
records for educational and machine learning purposes.
It does not contain real customer or guest records.

 Model Comparison and Conclusion

The Rule-Based Baseline uses two columns: Lead time and Deposit paid. It predicts a high-risk booking when the lead time is greater than 30 days and no deposit has been paid.

The Rule-Based Baseline is useful for identifying more risky bookings in this dataset. Logistic Regression is more precise, but it misses many risky bookings. Therefore, the best model depends on the project's priority. More data and further testing are needed before using these models in a real guest house.

## Task 3 – Streamlit App Testing

The app was tested with two sample bookings. Test steps and expected results are provided in the Test Checklist below.

## Model Card

 Model Name
Random Forest Classifier

Model Selection

Random Forest was selected because Task 3 required a trained machine learning model to be saved and deployed. The Rule-Based Baseline uses predefined rules and is not a trained model. Although the baseline achieved better accuracy (70.50%) and recall (43.64%), Random Forest was selected to fulfill the trained model deployment requirement.

Model Purpose
The model predicts whether a guest booking may result in a no-show or late cancellation.

 Training Dataset
The model was trained using 2,000 generated sample booking records.

 Input Features
- Guests
- Nights
- Room type
- Lead time
- Deposit paid
- Channel
- Season
- Previous stays

Target Variable
No-show or late cancellation (0 or 1).

 Model Configuration
- Algorithm: Random Forest
- Number of trees: 100
- Random state: 42
- Class weight: Balanced
- Preprocessing: Included in the Pipeline

 Test Performance
- Test Accuracy: 64.75%
- Test Recall: 40.91%

 Limitations
- The dataset contains generated sample data, not real guest records.
- The model may not perform the same way on real hotel bookings.
- A recall of 40.91% means the model identifies only about 41 out of every 100 bookings that actually result in no-show or late cancellation.
- Predictions should be treated as estimates, not guarantees.

 Test Checklist

- [ ] Run the Streamlit app and check that the booking form opens successfully.

- [ ] Enter 2 guests, 1 night, Single room, 7 days lead time, Yes deposit, Website channel, Peak season and 0 previous stays. Click Check Booking Risk and verify that the result shows 25% Risk and Low Risk.

- [ ] Enter 2 guests, 3 nights, Double room, 60 days lead time, No deposit, Website channel, Peak season and 0 previous stays. Click Check Booking Risk and verify that the result shows 75% Risk and High Risk.

- [ ] Check that the app displays both a risk score and a prediction message.

- [ ]  Enter 2 guests, 1 night, Single room, 7 days lead time, Yes deposit, Website channel, Peak season and 0 previous stays. Click Check Booking Risk and verify 25% Risk and Low Risk.

- [ ] Enter 2 guests, 3 nights, Double room, 60 days lead time, No deposit, Website channel, Peak season and 0 previous stays. Click Check Booking Risk and verify 75% Risk and High Risk.

 Final Status

The model and Streamlit application were tested successfully
using two sample booking cases.

## Project Demo Video

https://drive.google.com/file/d/14L-T6e72IxSgBCS8nl_Q9C9vnLFScew-/view?usp=sharing

The video demonstrates the Streamlit application, booking inputs, and two risk prediction test cases.

# Student Performance Predictor

A web app that predicts a student's final maths marks (out of 20).

**Live demo:** https://student-performance-predictor-u9ghzbufuyuddhntjwd87v.streamlit.app/

## Dataset
[Student Performance, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/320/student+performance) (395 students)

## Approach
- Model: Random Forest Regressor
- Inputs: study time, past failures, absences, period 1 and period 2 marks
- Split: 80% training, 20% testing

## Future Improvements
- Add model evaluation metrics (MAE, RMSE, R² score) to the README.
- Includes visualizations for feature importance and prediction trends. 

## Results
- MAE: 1.05 marks
- R2: 0.87

Note: the model uses earlier period marks (G1, G2) as inputs.

## How to Run
    pip install -r requirements.txt
    streamlit run app.py
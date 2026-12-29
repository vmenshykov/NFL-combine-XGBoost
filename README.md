# NFL Combine Results: XGBoost to Predict Rookie Year Performance

Running code: 
1. Download all files (DataCleaning.py is not required)
2. DataCleaning.py has already been ran and the files it produced are uploaded.
3. Run Metric.py
4. Run XGBoost.ipynb

Aim: Use XGBoost Regressor to predict rookie year performance, and compare the models to the new metric models used in https://github.com/vmenshykov/NFL-combine-metrics.

Description: Metric.py uses the same code as in https://github.com/vmenshykov/NFL-combine-metrics with an addition of MAE values for years 2016-2019 for WR and RB new metrics. For WR, an XGBoost Regressor with nested cross-validation was built. For RB, an XGBoost Regressor with nested cross-validation and a second model which was also XGBoost Regressor with nested cross-validation was built, however the second one used log transformed y training data. For all models, to keep consistency when comparing to the new metric models, the training data was from years 2000-2015 and the test data was from year 2016-2019, and the features used are draft position and NFL combine event results.

Results (years 2016-2019):

WR XGBoost: MAE=216.1 R^2=0.261
WR New Metric: MAE=235.8 R^2=0.222 

RB XGBoost: MAE=196.0 R^2=0.279
RB XGBoost (log transformed): MAE=183.0 R^2=0.134
RB New Metric: MAE=173.1 R^2=0.433

For WR, the best performing model was WR XGBoost. For RB, the best performing model was the New Metric model.

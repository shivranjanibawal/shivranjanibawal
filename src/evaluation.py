from sklearn.metrics import r2_score, mean_absolute_percentage_error

def evaluate(y_true, y_pred):
    return {
        "R2": r2_score(y_true, y_pred),
        "MAPE": mean_absolute_percentage_error(y_true, y_pred)
    }
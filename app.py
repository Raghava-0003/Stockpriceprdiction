from flask import Flask, render_template, request
import utils
import train_models as tm
import os
import pandas as pd

app = Flask(__name__)

def perform_training(stock_name, df, models_list):
    all_colors = {
        'SVR_linear': '#FF9EDD',
        'SVR_poly': '#FFFD7F',
        'SVR_rbf': '#FFA646',
        'linear_regression': '#CC2A1E',
        'random_forests': '#8F0099',
        'KNN': '#CCAB43',
        'elastic_net': '#CFAC43',
        'DT': '#85CC43',
        'LSTM_model': '#CC7674'
    }

    print(df.head())
    dates, prices, ml_models_outputs, prediction_date, test_price = tm.train_predict_plot(stock_name, df, models_list)
    origdates = dates

    if len(dates) > 20:
        dates = dates[-20:]
        prices = prices[-20:]

    all_data = []
    all_data.append((prices, 'false', 'Data', '#000000'))

    for model_output in ml_models_outputs:
        model_prices = ml_models_outputs[model_output][0]
        if len(origdates) > 20:
            model_prices = model_prices[-20:]
        all_data.append((model_prices, "true", model_output, all_colors.get(model_output, '#000000')))

    all_prediction_data = []
    all_test_evaluations = []

    all_prediction_data.append(("Original", test_price))
    for model_output in ml_models_outputs:
        all_prediction_data.append((model_output, ml_models_outputs[model_output][1]))
        all_test_evaluations.append((model_output, ml_models_outputs[model_output][2]))

    return all_prediction_data, all_prediction_data, prediction_date, dates, all_data, all_data, all_test_evaluations

# Read all stock files once when app starts
all_files = utils.read_all_stock_files('individual_stocks_5yr')

@app.route('/')
def landing_function():
    stock_files = list(all_files.keys())
    return render_template(
        'index.html',
        show_results="false",
        stocklen=len(stock_files),
        stock_files=stock_files,
        len2=0,
        all_prediction_data=[],
        prediction_date="",
        dates=[],
        all_data=[],
        len=0
    )

@app.route('/process', methods=['POST'])
def process():
    stock_file_name = request.form['stockfile']
    ml_algoritms = request.form.getlist('mlalgos')

    df = all_files.get(stock_file_name)
    if df is None:
        return "Stock data not found", 404

    all_prediction_data, _, prediction_date, dates, all_data, _, all_test_evaluations = perform_training(stock_file_name, df, ml_algoritms)
    stock_files = list(all_files.keys())

    return render_template(
        'index.html',
        all_test_evaluations=all_test_evaluations,
        show_results="true",
        stocklen=len(stock_files),
        stock_files=stock_files,
        len2=len(all_prediction_data),
        all_prediction_data=all_prediction_data,
        prediction_date=prediction_date,
        dates=dates,
        all_data=all_data,
        len=len(all_data)
    )

if __name__ == '__main__':
    app.run(debug=True)

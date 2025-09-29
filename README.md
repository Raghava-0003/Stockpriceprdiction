# 📈 Stock Price Prediction

A machine learning-based web application to predict stock prices using historical data.  
This is my **final year project**, showcasing end-to-end implementation — from data preprocessing to model training and deployment.

---

## 🚀 Features
- 📊 **Data Collection & Preprocessing** – Cleans and prepares historical stock data.
- 🤖 **Machine Learning Models** – Implements multiple models (LSTM, Linear Regression, etc.) for prediction.
- 🌐 **Web Interface** – Simple and interactive web app built using Flask.
- 📉 **Visualization** – Displays historical trends and predicted stock prices.
- 🛠 **Reusable Code** – Modular design with `utils.py` for helper functions.

---

## 🗂 Project Structure

```bash
Stockpriceprdiction/
│
├── individual_stocks_5yr/     # Dataset (historical stock prices)
├── static/                    # CSS, JS, images
├── templates/                 # HTML templates for web pages
│
├── app.py                     # Main Flask application
├── requirements.txt           # Required dependencies
├── train_models.py            # Model training script
├── utils.py                   # Helper functions
├── README.md                  # Project documentation
└── __pycache__/               # Compiled Python files
🖥️ Tech Stack
Frontend: HTML, CSS, JavaScript

Backend: Flask (Python)

Machine Learning: TensorFlow / scikit-learn / pandas / numpy

Visualization: Matplotlib / Plotly

⚙️ Installation & Setup
Clone the repository

bash
Copy code
git clone https://github.com/your-username/Stockpriceprdiction.git
cd Stockpriceprdiction
Create a virtual environment (recommended)

bash
Copy code
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
Install dependencies

bash
Copy code
pip install -r requirements.txt
Run the application

bash
Copy code
python app.py
Open your browser and go to:

cpp
Copy code
http://127.0.0.1:5000/
📊 Example Output
Historical stock price visualization

Predicted next-day stock price

Model performance metrics (RMSE, MAPE)

📚 Future Improvements
Add more advanced models (e.g., GRU, Transformer-based models)

Improve UI for better user experience

Include live stock market data fetching

Deploy on cloud (Heroku/AWS)

🤝 Contributing
Contributions, issues, and feature requests are welcome!
Feel free to fork this repo and submit pull requests.

🏆 Author
Raghava Kayala
📧 [kayalaraghava03@gmail.com]
🔗 [www.linkedin.com/in/raghavendra-kayala]


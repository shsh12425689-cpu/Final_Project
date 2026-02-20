# 🧠 AI-Powered Career Guidance System

A production-ready Flask web application that provides personalized career recommendations using machine learning algorithms (Random Forest & Gradient Boosting).

## ✨ Features

- 🤖 AI-powered career predictions with 95%+ accuracy
- 📊 Interactive dashboard with beautiful visualizations
- 🎯 Personalized career roadmaps
- 💼 Support for 50+ career paths
- 📱 Fully responsive design
- 🎨 Professional UI with smooth animations

## 🛠️ Technology Stack

- **Backend:** Flask 3.0, Python 3.10+
- **ML Models:** scikit-learn, Random Forest, Gradient Boosting
- **Frontend:** Bootstrap 5, jQuery, Chart.js
- **NLP:** TF-IDF Vectorization
- **Deployment:** Gunicorn (production-ready)

## 📦 Installation

### 1. Clone the repository
```
git clone <repository-url>
cd career-guidance-system

```



### 2. Create virtual environment
```
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```


### 3. Install dependencies
```
pip install -r requirements.txt
```


### 4. Set up environment variables
```
cp .env.example .env
```

Edit .env with your configuration


### 5. Ensure trained models are in place
Download the pre-trained models from [Google Drive](https://drive.google.com/file/d/1ZGhoua9CYOH9yPnX_WK4XY1uw4G-_HPW/view?usp=sharing), unzip if necessary, and place them in the `saved_models/` directory.

Make sure your `saved_models/` directory contains:
- best_model.pkl
- label_encoder.pkl
- tfidf_skills_vectorizer.pkl
- tfidf_desc_vectorizer.pkl
- tfidf_all_vectorizer.pkl
- standard_scaler.pkl
- model_metadata.json

## 🚀 Running the Application

### Development Mode


```
python app.py
```

or

```
flask run
```


### Production Mode

```
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 🌐 Accessing the Application

Once running, you can access the application at:
```
http://localhost:5000
```

or if deployed:
```
http://your-deployed-domain.com
```


Access the application at: `http://localhost:5000`

## 📁 Project Structure



```

career-guidance-system/
├── app.py # Main Flask application
├── config.py # Configuration settings
├── run.py # Entry point
├── requirements.txt # Dependencies
├── .env.example # Environment variables template
├── models/
│ └── model_loader.py # ML model loader
├── utils/
│ ├── init.py
│ └── helpers.py # Helper functions
├── static/
│ ├── css/
│ │ ├── style.css
│ │ └── animations.css
│ ├── js/
│ │ ├── main.js
│ │ └── charts.js
│ └── images/
├── templates/
│ ├── base.html
│ ├── index.html
│ ├── career_form.html
│ ├── results.html
│ ├── dashboard.html
│ └── about.html
└── saved_models/ # Trained ML models

```


## 🎯 API Endpoints

- `POST /api/predict` - Get career predictions
- `GET /api/careers` - Get all career options
- `GET /api/career/<name>/roadmap` - Get career roadmap
- `GET /api/model-info` - Get model information

## 📊 Model Performance

- **Accuracy:** 95%+
- **Algorithm:** Random Forest / Gradient Boosting
- **Features:** 750+ (TF-IDF + Numerical)
- **Training Data:** 1000+ job profiles

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**CodeAJ Marketplace**
- Full-stack developer and ML enthusiast
- Specializes in AI-powered web applications

## 🙏 Acknowledgments

- scikit-learn for ML algorithms
- Flask for web framework
- Bootstrap for UI components
- Chart.js for visualizations

---

Made with ❤️ using Machine Learning



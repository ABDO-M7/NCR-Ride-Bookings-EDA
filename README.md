# NCR Ride Bookings - Exploratory Data Analysis (EDA)

## 📋 Project Overview

This project performs a comprehensive exploratory data analysis on NCR (National Capital Region) ride booking data, focusing on understanding booking patterns, cancellation reasons, and operational insights for a ride-sharing service.

## 🎯 Objectives

- **Data Quality Assessment**: Understand dataset structure, missing values, and data types
- **Data Cleaning**: Handle missing values, outliers, and data type conversions
- **Univariate Analysis**: Analyze key fields (status, vehicle type, payment method, ratings, values, distances)
- **Bivariate Analysis**: Explore relationships between variables (e.g., Booking Value vs Ride Distance, ratings vs status)
- **Time-based Analysis**: Examine daily/hourly trends, completion and cancellation rates
- **Cancellation Insights**: Analyze customer vs driver cancellation reasons
- **Correlation Analysis**: Identify relationships and outliers in the data
- **Business Insights**: Generate actionable recommendations for operational improvements

## 📊 Dataset Information

- **Source**: [Kaggle - Uber Ride Analytics Dashboard](https://www.kaggle.com/datasets/yashdevladdha/uber-ride-analytics-dashboard)
- **Size**: 150,000 records with 21 columns
- **Time Period**: Historical ride booking data
- **Key Features**: Booking details, vehicle types, payment methods, ratings, cancellation reasons

### Dataset Schema

| Column | Type | Description |
|--------|------|-------------|
| Date | Object | Booking date |
| Time | Object | Booking time |
| Booking ID | Object | Unique booking identifier |
| Booking Status | Object | Status of the booking |
| Customer ID | Object | Customer identifier |
| Vehicle Type | Object | Type of vehicle (Auto, Sedan, eBike) |
| Pickup Location | Object | Pickup location |
| Drop Location | Object | Drop-off location |
| Avg VTAT | Float | Average Vehicle Time to Arrive |
| Avg CTAT | Float | Average Customer Time to Arrive |
| Booking Value | Float | Cost of the ride |
| Ride Distance | Float | Distance of the ride |
| Driver Ratings | Float | Rating given to driver |
| Customer Rating | Float | Rating given by customer |
| Payment Method | Object | Payment method used |

## 🛠️ Tools & Technologies

- **Python 3.x**
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Matplotlib**: Basic plotting
- **Seaborn**: Statistical data visualization
- **Plotly**: Interactive visualizations
- **Missingno**: Missing data visualization

## 📁 Project Structure

```
├── EDA PROJECT.ipynb          # Main Jupyter notebook with complete analysis
├── utils.py                   # Utility functions for data analysis
├── ncr_ride_bookings.csv      # Dataset file
└── README.md                  # Project documentation
```

## 🔧 Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ncr-ride-eda
   ```

2. **Install required packages**:
   ```bash
   pip install pandas numpy matplotlib seaborn plotly missingno jupyter
   ```

3. **Launch Jupyter Notebook**:
   ```bash
   jupyter notebook
   ```

4. **Open and run** `EDA PROJECT.ipynb`

## 📈 Key Findings

### Data Quality
- **Missing Values**: Significant missing data in cancellation reasons and ratings
- **Data Types**: Proper handling of datetime, categorical, and numerical variables
- **Outliers**: Identified and analyzed extreme values in booking values and ride distances

### Business Insights

#### 1. **Payment Methods**
- UPI is the most popular payment method
- UPI transactions tend to be slightly more expensive than other methods

#### 2. **Vehicle Types**
- Auto is the most commonly used vehicle type
- eBike shows the highest booking values
- Incomplete rides are proportionally higher for Autos than Sedans

#### 3. **Booking Patterns**
- Strong positive correlation between ride distance and booking value (r≈0.44)
- Driver and customer ratings show minimal correlation (r≈0.01)
- Booking value distribution is right-skewed with most rides under 500 units

#### 4. **Operational Metrics**
- High correlation between VTAT and CTAT (r≈0.72)
- Customer ratings show weak negative correlation with travel times
- Cancellation patterns vary significantly across vehicle types

## 🔍 Analysis Highlights

### Missing Data Strategy
- **MAR (Missing at Random)**: Driver ratings missing when status = Incomplete
- **MCAR (Missing Completely at Random)**: Booking value and ride distance
- **MNAR (Missing Not at Random)**: Cancellation reasons for completed rides

### Data Cleaning Approach
1. **Dropped**: Low-value reason columns with excessive missing data
2. **Imputed**: Missing values using median for numerical, mode for categorical
3. **Flagged**: Created indicators for originally missing values
4. **Handled**: Event-based imputation for cancelled/incomplete rides

### Visualization Insights
- **Time Series**: Daily booking trends show clear patterns
- **Distributions**: Normal distribution for ratings, right-skewed for booking values
- **Correlations**: Strong relationships between travel times and distances
- **Categorical**: Clear preferences for UPI payments and Auto vehicles

## 📊 Utility Functions

The `utils.py` file contains helper functions:

- `check_missing(df)`: Analyzes and reports missing data patterns with percentages

## 🎯 Recommendations

### Operational Improvements
1. **Reduce Cancellations**: Address top driver and customer cancellation reasons
2. **ETA Accuracy**: Improve VTAT/CTAT predictions to reduce cancellations
3. **Vehicle Reliability**: Focus on Auto segment reliability issues
4. **Quality Initiatives**: Implement rating improvement programs for problematic segments

### Product Enhancements
1. **UX Improvements**: Better ETA communication to reduce cancellations
2. **Supply Optimization**: Adjust vehicle type availability based on demand patterns
3. **Pricing Strategy**: Consider surge pricing analysis for high-value short rides

## 📝 Usage

1. **Load the notebook**: Open `EDA PROJECT.ipynb` in Jupyter
2. **Run cells sequentially**: Execute cells in order for complete analysis
3. **Customize visualizations**: Modify color schemes and plot parameters as needed
4. **Export results**: Save plots and insights for reporting

## 🤝 Contributing

Feel free to contribute to this project by:
- Adding new analysis sections
- Improving visualizations
- Enhancing utility functions
- Adding more business insights

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👥 Author

Created as part of data science exploration and analysis project.

---

*For questions or suggestions, please open an issue or contact the project maintainer.*

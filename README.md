# Customer Pattern Finder (ML-based)

A machine learning project that analyzes customer behavior and detects unusual patterns using AI.


## What This Does

This project uses the Isolation Forest algorithm to find customers with unusual shopping behavior. It can identify:
- High-value customers (VIP potential)
- Low-engagement customers (at-risk)
- Very frequent visitors (loyal customers)
- Other unusual patterns in customer data

## Why I Made This

I created this to learn about:
- Data analysis with Python
- Machine learning basics
- Working with real-world datasets
- Data visualization
- Using AI for business insights

## Technologies Used

- **Python** - Programming language
- **pandas** - Data manipulation
- **scikit-learn** - Machine learning (Isolation Forest)
- **matplotlib & seaborn** - Data visualization
- **numpy** - Numerical operations

## How to Run

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Generate sample data:
```bash
python generate_data.py
```

3. Run the pattern finder:
```bash
python find_patterns.py
```

4. Visualize the results:
```bash
python visualize.py
```

## Sample Output

The program will show:
- Number of normal vs unusual customers
- List of customers with unusual patterns
- Insights about spending behavior
- Charts showing the patterns visually


## Screenshots

![Screenshot 3](Screenshot3.png)

![Screenshot 4](Screenshot4.png)

![Screenshot 1](Screenshot1.png)

![Screenshot 2](Screenshot2.png)

## License

MIT License - See LICENSE file

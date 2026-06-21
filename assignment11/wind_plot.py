import plotly.express as px
import plotly.data as pldata
import pandas as pd

# Load the wind dataset
df = pldata.wind(return_type='pandas')

# Print first and last 10 rows
print("First 10 rows:")
print(df.head(10))
print("\nLast 10 rows:")
print(df.tail(10))

# Convert 'strength' to numeric: extract first number (e.g., '0-1' -> 0, '6+' -> 6)
df['strength'] = df['strength'].str.extract(r'(\d+)', expand=False).astype(float)

# Create interactive scatter plot: strength vs frequency, color by direction
fig = px.scatter(df, x='frequency', y='strength', color='direction',
                 title='Wind Strength vs Frequency by Direction',
                 labels={'frequency': 'Frequency', 'strength': 'Strength (numeric)'},
                 hover_data=['direction'])

# Save as HTML file and open in browser
fig.write_html("wind.html", auto_open=True)
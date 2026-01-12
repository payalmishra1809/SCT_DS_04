import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. SET YOUR FILE PATH
# Update the filename if yours is named differently (e.g., 'US_Accidents_March23.csv')
file_path = r'D:\ARRANGEMENT\PROJECTS\PROJECT 24=TRAFFIC ACCIDENT\US_Accidents_March23.csv'

if not os.path.exists(file_path):
    print(f"Error: Could not find the file at {file_path}")
    print("Please check if the filename matches exactly.")
    exit()

# 2. LOAD DATA (Sampling 100k rows for speed)
print("Loading dataset... this may take a few seconds due to file size.")
df = pd.read_csv(file_path, nrows=100000)

# 3. PREPROCESSING
# Convert time to datetime objects
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
df['Hour'] = df['Start_Time'].dt.hour
df['Day'] = df['Start_Time'].dt.day_name()

# 4. DASHBOARD VISUALIZATION
fig, axes = plt.subplots(2, 2, figsize=(20, 12))
plt.subplots_adjust(hspace=0.4)

# GRAPH 1: Hourly Distribution (Rush Hour Analysis)
sns.histplot(df['Hour'].dropna(), bins=24, kde=True, color='darkred', ax=axes[0,0])
axes[0,0].set_title('Accident Frequency by Hour (24h)')
axes[0,0].set_xlabel('Hour of Day')

# GRAPH 2: Top 10 Most Dangerous States
state_counts = df['State'].value_counts().head(10)
sns.barplot(x=state_counts.values, y=state_counts.index, palette='viridis', ax=axes[0,1])
axes[0,1].set_title('Top 10 States with Highest Accident Counts')

# GRAPH 3: Weather Condition Impact
weather_counts = df['Weather_Condition'].value_counts().head(10)
sns.barplot(x=weather_counts.values, y=weather_counts.index, palette='magma', ax=axes[1,0])
axes[1,0].set_title('Top 10 Weather Conditions During Accidents')

# GRAPH 4: Severity vs Distance (How much road is affected?)
sns.boxplot(data=df, x='Severity', y='Distance(mi)', palette='coolwarm', ax=axes[1,1])
axes[1,1].set_ylim(0, 5) # Zooming in to see the distribution clearly
axes[1,1].set_title('Impact of Accident Severity on Traffic Distance')

plt.show()

# 5. CONSOLE SUMMARY
print("\n--- Quick Dataset Insights ---")
print(f"Sample Size: {len(df)} rows")
print(f"Most Common Weather: {df['Weather_Condition'].mode()[0]}")
print(f"Peak Accident Hour: {int(df['Hour'].mode()[0])}:00")
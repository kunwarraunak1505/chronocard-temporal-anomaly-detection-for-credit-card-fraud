import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

# Generate synthetic transaction data
np.random.seed(42)
data = {
    'user_id': [1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3],
    'timestamp': pd.to_datetime(['2024-01-26 10:00:00', '2024-01-26 12:00:00', '2024-01-26 18:00:00', '2024-01-27 09:00:00', '2024-01-27 22:00:00',
                                 '2024-01-26 11:00:00', '2024-01-26 15:00:00', '2024-01-27 10:00:00', '2024-01-27 16:00:00',
                                 '2024-01-26 13:00:00', '2024-01-26 14:00:00', '2024-01-26 19:00:00', '2024-01-27 11:00:00', '2024-01-27 17:00:00', '2024-01-28 08:00:00'], format='%Y-%m-%d %H:%M:%S'),
    'amount': [10, 15, 20, 12, 500, 25, 30, 22, 18, 10, 12, 8, 15, 20, 90]
}
df = pd.DataFrame(data)


# Feature Engineering: Time since last transaction
df['time_since_last'] = df.groupby('user_id')['timestamp'].diff().dt.total_seconds() / 3600  # in hours
df['time_since_last'] = df['time_since_last'].fillna(0)


# Feature Engineering: Amount relative to average transaction
df['amount_relative'] = df.groupby('user_id')['amount'].transform(lambda x: (x - x.mean()) / x.std())
df['amount_relative'] = df['amount_relative'].fillna(0)


# Anomaly Detection using Isolation Forest
X = df[['time_since_last', 'amount_relative']]
model = IsolationForest(contamination='auto', random_state=42)
model.fit(X)
df['anomaly'] = model.predict(X)
df['anomaly'] = df['anomaly'].map({1: 0, -1: 1}) # 1 for anomaly, 0 for normal


# Output
print(df)

#Further analysis could involve visualizing the anomalies or using more sophisticated models.  This is a basic example.
import pandas as pd
import numpy as np

np.random.seed(42)

df = pd.DataFrame({
    'study_hours'   : np.round(np.random.uniform(1, 10, 300), 1),
    'attendance'    : np.random.randint(50, 100, 300),
    'previous_score': np.random.randint(40, 100, 300),
})

df['result'] = ((df['study_hours'] >= 5) &
                (df['attendance']  >= 75) &
                (df['previous_score'] >= 60)).astype(int)

df.to_csv('students.csv', index=False)
print(df.head())
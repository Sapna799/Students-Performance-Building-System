import pandas as pd
import numpy as np

np.random.seed(42)
n = 300

study_hours    = np.round(np.random.uniform(1, 10, n), 1)
attendance     = np.random.randint(50, 100, n)
previous_score = np.random.randint(40, 100, n)

result = (
    (study_hours    >= 5)  &
    (attendance     >= 75) &
    (previous_score >= 60)
).astype(int)

df = pd.DataFrame({
    'student_id'    : range(1, n + 1),
    'study_hours'   : study_hours,
    'attendance'    : attendance,
    'previous_score': previous_score,
    'result'        : result
})

df.to_csv('students.csv', index=False)
print("Done! students.csv created.")
print(df.head())

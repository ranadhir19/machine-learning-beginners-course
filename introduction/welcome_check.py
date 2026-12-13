"""Welcome check for Machine Learning for Beginners.

Confirms the three libraries this course uses are installed,
and prints one tiny prediction-from-examples illustration.
No dataset is downloaded and no model library is needed yet.
"""

import numpy as np
import pandas as pd
import sklearn

# Tiny fictional teaching example: hours revised and quiz scores
# for eight fictional learners. Fictional composite, created for
# teaching, named as such in the lesson.
hours = np.array([1, 2, 3, 4, 5, 6, 7, 8], dtype=float)
scores = np.array([42, 47, 55, 58, 66, 71, 79, 84], dtype=float)

table = pd.DataFrame({"hours_revised": hours, "quiz_score": scores})
print(table)
print("numpy", np.__version__)
print("pandas", pd.__version__)
print("scikit-learn", sklearn.__version__)
print("Mean quiz score:", round(float(scores.mean()), 1))
print("Median quiz score:", round(float(np.median(scores)), 1))

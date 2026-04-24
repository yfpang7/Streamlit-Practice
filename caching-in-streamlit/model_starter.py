import pandas as pd
import polars as pl
from sklearn.preprocessing import LabelEncoder, OrdinalEncoder
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from joblib import dump

# URL = "https://raw.githubusercontent.com/marcopeix/MachineLearningModelDeploymentwithStreamlit/master/17_caching_capstone/data/mushrooms.csv"
URL = 'https://raw.githubusercontent.com/marcopeix/MachineLearningModelDeploymentwithStreamlit/master/18_caching_capstone/data/mushrooms.csv'

COLS = ['class', 'odor', 'gill-size', 'gill-color', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'ring-type', 'spore-print-color']

FEATURE_COLS = ['odor', 'gill-size', 'gill-color', 'stalk-surface-above-ring',
                'stalk-surface-below-ring', 'stalk-color-above-ring',
                'stalk-color-below-ring', 'ring-type', 'spore-print-color']


# read data
df = pl.read_csv(URL)
df = df[COLS].to_pandas()

pipe = Pipeline(
    [('encoder', OrdinalEncoder(handle_unknown='use_encoded_value', unknown_value=-1)),
    ('gbc', GradientBoostingClassifier(max_depth=5, random_state=42))]
)

# fit the pipeline
X = df.drop('class', axis=1)
y = df['class'].to_numpy()

pipe.fit(X, y)

# save the pipeline
dump(pipe, 'model.joblib')
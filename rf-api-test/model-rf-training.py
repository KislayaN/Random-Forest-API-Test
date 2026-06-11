import numpy as np
import pandas as pd

df = pd.read_csv("rf-api-test/covid-toy.csv")

from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()

df['gender'] = le.fit_transform(df['gender'])
df['cough'] = le.fit_transform(df['cough'])
df['city'] = le.fit_transform(df['city'])

X = df.drop(columns=['has_covid'])
y = le.fit_transform(df['has_covid'])

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=43)

from sklearn.ensemble import RandomForestClassifier

print(X)

# train the model

rfc = RandomForestClassifier()
rfc.fit(X_train, y_train)

# Export the model
import joblib 
joblib.dump(rfc, 'rfc-model.pkl')
print("Model saved successfully !")
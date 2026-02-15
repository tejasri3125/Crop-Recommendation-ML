#!/usr/bin/env python
# coding: utf-8

# In[6]:


import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# In[7]:


data=pd.read_csv("Crop_recommendation.csv")


# In[8]:


data.head()


# In[9]:


data.info()


# In[10]:


data.describe()


# In[11]:


data['label'].value_counts()


# In[16]:


plt.figure(figsize=(10,6))
sns.countplot(x='label', data=data)
plt.xticks(rotation=90)
plt.show()


# In[17]:


X = data.drop("label", axis=1)
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)



# In[18]:


model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)


# In[19]:


pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))


# In[20]:


with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")


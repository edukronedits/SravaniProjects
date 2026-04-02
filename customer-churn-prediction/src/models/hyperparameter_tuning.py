from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestClassifier

def tune(X,y):
    grid = {'n_estimators':[50,100]}
    search = GridSearchCV(RandomForestClassifier(random_state=42), grid, cv=3)
    search.fit(X,y)
    return search.best_estimator_

### [`EDA_energy.ipynb`](notebooks/EDA_energy.ipynb)

- **Тип работы:** исследовательский анализ и подготовка данных об энергопотреблении.
- **Данные:** `energy_task.csv`; основной анализируемый показатель — `Appliances`.
- **Что выполнено:** заполнение числовых пропусков медианами, восстановление временных меток, создание календарных признаков (`Year`, `Month`, день недели, время суток, выходной), оптимизация типов, анализ распределений, корреляций и выбросов методом IQR.
- **Инструменты:** Pandas, NumPy, Matplotlib, Seaborn.
- **Модели и подбор гиперпараметров:** не используются; результат предобработки сохраняется в `energyoutput.csv`.

### [`EDA_smoke.ipynb`](notebooks/EDA_smoke.ipynb)

- **Тип работы:** EDA и подготовка данных датчиков дыма для последующей классификации пожара.
- **Данные:** `smoke_detector_task.csv`; целевой признак — `Fire Alarm`.
- **Что выполнено:** заполнение пропусков медианами, преобразование типов и времени, анализ баланса классов и выбросов, создание признаков изменения температуры, суммы и отношения газовых показателей, корреляционный и временной анализ.
- **Инструменты:** Pandas, NumPy, Matplotlib, Seaborn.
- **Модели и подбор гиперпараметров:** не используются; подготовленные данные сохраняются в `datasmoke.csv`.

### [`lab2_linearregresion.ipynb`](notebooks/lab2_linearregresion.ipynb)

- **Тип задачи:** регрессия энергопотребления; целевая переменная — `Appliances`.
- **Модели:** `LinearRegression`, Lasso, Ridge, ElasticNet, полиномиальная регрессия (`PolynomialFeatures` + `LinearRegression`), а также собственная реализация Ridge-регрессии с L2-регуляризацией.
- **Предобработка:** разделение train/test, `StandardScaler`, `Pipeline`.
- **Подбор гиперпараметров:** `GridSearchCV` для Lasso, `RandomizedSearchCV` с распределением `loguniform` для Ridge, Optuna для ElasticNet и полиномиальной модели.
- **Метрики:** MAE, MSE, RMSE, MAPE, R²; часть метрик дополнительно реализована вручную на NumPy.
- **Основной стек:** scikit-learn, Optuna, SciPy, Pandas, NumPy, Matplotlib, Seaborn.

### [`lab3_classifiers.ipynb`](notebooks/lab3_classifiers.ipynb)

- **Тип задачи:** бинарная классификация срабатывания пожарной сигнализации (`Fire Alarm`).
- **Модели:** логистическая регрессия, KNN, Gaussian Naive Bayes и SVM. SVM загружается из сохранённого `pickle`-файла; код его настройки для разных ядер присутствует в ноутбуке, но закомментирован.
- **Предобработка:** стратифицированное train/test-разбиение, масштабирование в `Pipeline`, анализ ближайших соседей и балансировка классов методом ADASYN.
- **Подбор гиперпараметров:** `GridSearchCV` для Logistic Regression и KNN, Optuna для GaussianNB; для SVM подготовлен Optuna-поиск по linear/poly/RBF/sigmoid/exponential kernels.
- **Метрики:** classification report, confusion matrix, Accuracy, Precision, Recall, F1 и ROC-AUC/ROC-кривая. Основные метрики также реализованы вручную на NumPy.
- **Основной стек:** scikit-learn, imbalanced-learn, Optuna, NumPy, Pandas, Matplotlib, Seaborn.

### [`lab4.ipynb`](notebooks/lab4.ipynb)

- **Тип задачи:** сравнение деревьев и ансамблей сразу для регрессии энергопотребления и классификации пожара.
- **Модели:** Decision Tree, Bagging, Gradient Boosting, ElasticNet, Stacking; CatBoost, XGBoost и LightGBM для регрессии и классификации. Также присутствуют собственные реализации дерева, bagging и stacking.
- **Предобработка:** отдельные train/test-выборки; ADASYN для балансировки классификационной задачи; `StandardScaler` и `Pipeline` для линейной модели.
- **Подбор гиперпараметров:** Optuna с кросс-валидацией практически для всех библиотечных моделей; функции качества — `neg_mean_squared_error` для регрессии и F1 для классификации.
- **Метрики:** MAE, MAPE, MSE, RMSE, R²; classification report и confusion matrix.
- **Основной стек:** scikit-learn, Optuna, imbalanced-learn, CatBoost, XGBoost, LightGBM, Pandas, NumPy.

### [`lab5clastering.ipynb`](notebooks/lab5clastering.ipynb)

- **Тип задачи:** обучение без учителя и сравнение алгоритмов кластеризации на синтетических данных и данных датчиков дыма.
- **Алгоритмы:** K-Means, DBSCAN, Gaussian Mixture, Agglomerative Clustering, Affinity Propagation и собственная реализация K-Means.
- **Предобработка:** стандартизация признаков с `StandardScaler`; используются `make_blobs`, `make_classification` и подготовленный `datasmoke.csv`.
- **Настройка:** число кластеров исследуется методом локтя и по silhouette score; `eps` для DBSCAN оценивается по графику расстояний до ближайших соседей. Автоматические фреймворки HPO не применяются.
- **Метрики:** Silhouette Score и Calinski–Harabasz Index; результаты визуально сопоставляются с истинными метками там, где они известны.
- **Основной стек:** scikit-learn, Pandas, NumPy, Matplotlib.

### [`lab6.ipynb`](notebooks/lab6.ipynb)

- **Тип задачи:** отбор признаков и снижение размерности для классификации пожара и регрессии энергопотребления.
- **Методы:** Variance Threshold, SelectKBest, RFE, PCA, Kernel PCA с RBF/poly/sigmoid-ядрами, Isomap, t-SNE и UMAP; дополнительно реализован собственный PCA и показана K-Means-кластеризация в новом пространстве.
- **Базовые модели сравнения:** Logistic Regression для классификации и Ridge для регрессии.
- **Подбор гиперпараметров:** отдельный HPO-фреймворк не применяется; методы сравниваются при заданных параметрах и количестве компонент.
- **Метрики:** Accuracy, Precision, Recall и F1 для классификации; MAE, MAPE и MSE для регрессии; для демонстрации кластеризации — Adjusted Rand Index и Silhouette Score.
- **Основной стек:** scikit-learn, UMAP (`umap-learn`), Pandas, NumPy, Matplotlib, Seaborn.

### [`lab7.ipynb`](notebooks/lab7.ipynb)

- **Тип задачи:** нейронные сети для табличной регрессии и бинарной классификации после снижения размерности UMAP.
- **Модели:** `MLPRegressor` и `MLPClassifier` из scikit-learn; полносвязные сети TensorFlow/Keras с Dense и Dropout; собственная NumPy-реализация MLP, слоёв, функций активации и SGD-оптимизатора.
- **Подбор гиперпараметров:** Optuna для UMAP, sklearn MLP и Keras; `RandomizedSearchCV` для sklearn MLP; Hyperopt/TPE; Keras Tuner; Ray Tune с `AsyncHyperBandScheduler`.
- **Что настраивается:** размер и число скрытых слоёв, функции активации, solver/optimizer, регуляризация, learning rate, batch size и параметры UMAP.
- **Метрики:** MAE, MAPE, MSE, RMSE, R² для регрессии; Accuracy, Precision, Recall, F1 и confusion matrix для классификации.
- **Основной стек:** scikit-learn, TensorFlow/Keras, Optuna, Hyperopt, Keras Tuner, Ray Tune, UMAP, NumPy.

### [`lab8.ipynb`](notebooks/lab8.ipynb)

- **Тип задачи:** классификация изображений с помощью CNN и transfer learning.
- **Модели:** собственная свёрточная сеть (`Conv2D`, `MaxPooling2D`, Dense, Dropout) для бинарной классификации; предобученные InceptionV3 и VGG19 для классификации трёх классов Caltech-101 (`ant`, `butterfly`, `strawberry`).
- **Предобработка:** train/validation/test-разбиение, изменение размера изображений, нормализация и аугментации через `ImageDataGenerator` и Keras preprocessing layers.
- **Обучение:** сначала обучаются новые классификационные слои, затем выполняется fine-tuning — размораживаются последние 50 слоёв InceptionV3 и последние 5 свёрточных слоёв VGG19.
- **Подбор гиперпараметров:** отдельный HPO-фреймворк не используется; применяются `EarlyStopping` и `ReduceLROnPlateau`.
- **Метрики:** loss и Accuracy на обучающей, валидационной и тестовой выборках.
- **Основной стек:** TensorFlow/Keras, scikit-learn, NumPy, Matplotlib.

## Каталог `practice`

### [`practice1.ipynb`](practice/practice1.ipynb)

- **Тип работы:** первичный и исследовательский анализ датасета лесных пожаров `forestfires.csv`.
- **Что выполнено:** проверка типов, пропусков и дубликатов, кодирование месяца и дня недели, анализ распределений и корреляций, поиск выбросов методом IQR и проверка их физической реалистичности.
- **Инструменты:** Pandas, NumPy, Matplotlib, Seaborn.
- **Модели и подбор гиперпараметров:** не используются.

### [`practice2.ipynb`](practice/practice2.ipynb)

- **Тип работы:** EDA датасета о фильмах (`Dataset1.csv`) и проверка аналитических гипотез.
- **Что выполнено:** заполнение пропусков, удаление дубликатов и выбросов, расчёт бюджета и сборов с поправкой на инфляцию, profit и ROI; анализ рейтингов, жанров, стран, режиссёров, бюджетов, кассовых сборов и Facebook-признаков.
- **Методы:** описательная статистика, корреляционный анализ, Z-score, IQR, логарифмические преобразования и визуализация.
- **Инструменты:** Pandas, NumPy, SciPy, Matplotlib, Seaborn, Requests/BeautifulSoup.
- **Модели и подбор гиперпараметров:** ML-модели не обучаются.

### [`practice3.ipynb`](practice/practice3.ipynb)

- **Тип задачи:** регрессия стабильности энергосистемы; целевая переменная — `stab`.
- **Модели:** Linear Regression, Lasso, Ridge и ElasticNet.
- **Предобработка:** EDA, корреляционная матрица, расчёт VIF и устранение идеальной мультиколлинеарности признаков `p1`–`p4`; полиномиальные признаки через `Pipeline`.
- **Подбор гиперпараметров:** для Lasso, Ridge и ElasticNet сравниваются `GridSearchCV`, `RandomizedSearchCV` и Optuna.
- **Метрики:** R², MSE, RMSE, MAE и MAPE на train/test. По сохранённому выводу лучшее качество показала Lasso + GridSearchCV (R² около 0,825 на тесте).
- **Основной стек:** scikit-learn, Optuna, statsmodels, Pandas, NumPy, Matplotlib, Seaborn.

### [`practice4.ipynb`](practice/practice4.ipynb)

- **Тип задачи:** продолжение задачи регрессии стабильности энергосистемы с отдельными train/validation/test-выборками.
- **Модели:** `SGDRegressor`; дополнительно загружаются лучшие Lasso, Ridge и ElasticNet из предыдущей работы для итогового сравнения.
- **Предобработка:** удаление признака `p4` для устранения мультиколлинеарности; масштабирование внутри `Pipeline`.
- **Подбор гиперпараметров:** Optuna для `SGDRegressor` — penalty, alpha, `l1_ratio`, learning rate, `eta0`, `power_t`, tolerance и режим early stopping.
- **Метрики:** R², MSE, RMSE, MAE и MAPE на train/validation/test. По сохранённому выводу лучшей осталась Lasso с параметрами от GridSearchCV.
- **Основной стек:** scikit-learn, Optuna, Pandas, NumPy, Joblib.

### [`practice5.ipynb`](practice/practice5.ipynb)

- **Тип задачи:** многоклассовая классификация уровня зависимости от смартфона (`addiction_level`: Mild, Moderate, None, Severe).
- **Модели:** Logistic Regression и Decision Tree Classifier.
- **Предобработка:** заполнение пропусков, ручное кодирование категорий, `LabelEncoder` для целевого класса, стандартизация для логистической регрессии и стратифицированное train/test-разбиение.
- **Подбор гиперпараметров:** `GridSearchCV` с 5-кратной кросс-валидацией для обеих моделей.
- **Метрики и интерпретация:** Accuracy, classification report, confusion matrix, multiclass macro ROC-AUC (OvR), коэффициенты логистической регрессии, feature importance дерева и partial dependence plots.
- **Результат из ноутбука:** Accuracy около 0,569 у Logistic Regression и 0,576 у Decision Tree; macro ROC-AUC — 0,850 и 0,863 соответственно.
- **Основной стек:** scikit-learn, Pandas, Matplotlib, Seaborn.

## Общий технологический стек

- **Анализ и визуализация:** Pandas, NumPy, Matplotlib, Seaborn, SciPy, statsmodels.
- **Классическое машинное обучение:** scikit-learn, imbalanced-learn.
- **Градиентный бустинг:** CatBoost, XGBoost, LightGBM.
- **Нейронные сети:** TensorFlow/Keras.
- **Подбор гиперпараметров:** GridSearchCV, RandomizedSearchCV, Optuna, Hyperopt, Keras Tuner и Ray Tune.
- **Снижение размерности и кластеризация:** PCA, Kernel PCA, Isomap, t-SNE, UMAP, K-Means, DBSCAN, Gaussian Mixture, Agglomerative Clustering и Affinity Propagation.

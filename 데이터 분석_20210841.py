# -*- coding: utf-8 -*-
import os
import numpy as np
from tensorflow.keras.applications.vgg16 import VGG16, preprocess_input
from tensorflow.keras.preprocessing import image

vgg_model = VGG16(weights='imagenet', include_top=False, input_shape=(128, 128, 3))

def extract_deep_features(img_path):
    try:
        img = image.load_img(img_path, target_size=(128, 128))
        x = image.img_to_array(img)
        x = np.expand_dims(x, axis=0)
        x = preprocess_input(x)
        features = vgg_model.predict(x)
        return features.flatten()
    except:
        return None

X, y = [], []

dataset_path = "dataset"   # dataset

for label in os.listdir(dataset_path):
    class_dir = os.path.join(dataset_path, label)
    if not os.path.isdir(class_dir): continue

    for img_file in os.listdir(class_dir):
        img_path = os.path.join(class_dir, img_file)
        features = extract_deep_features(img_path)
        
        if features is not None:
            X.append(features)
            y.append(label)
        else:
            print(f"XX Skipped: {img_path} XX")  

X = np.array(X)
y = np.array(y)

print("총 이미지 수:", len(X))
print("피처 차원:", X.shape[1])
print("클래스:", set(y))


from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# 라벨 문자 → 숫자 변환
le = LabelEncoder()
y_encoded = le.fit_transform(y)

# 데이터 분리
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)

# 3. SMOTE 적용 (학습 데이터에만)
from imblearn.over_sampling import SMOTE
smote = SMOTE(random_state=42)
X_train, y_train = smote.fit_resample(X_train, y_train)

# 모델들 정의 -> voting에 사용되는 모델들 각각 테스트할 수 있음.
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "SVM": SVC(),
    "Random Forest": RandomForestClassifier(),
}

# 학습 & 평가
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"{name:<20}: 정확도 {acc:.2%}")


from sklearn.ensemble import VotingClassifier

voting_clf = VotingClassifier(
    estimators=[
        ('rf', RandomForestClassifier()),
        ('svm', SVC(probability=True)),
        ('lr', LogisticRegression(max_iter=1000))
    ],
    voting='soft'
)

voting_clf.fit(X_train, y_train)
y_pred = voting_clf.predict(X_test)
print("Voting 정확도:", accuracy_score(y_test, y_pred))


from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, classification_report
import matplotlib.pyplot as plt

# 혼동 행렬 생성
cm = confusion_matrix(y_test, y_pred)
labels = le.classes_  # 원래 클래스 이름
print(cm)

# 혼동 행렬 시각화
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)
fig, ax = plt.subplots(figsize=(8, 6))
disp.plot(ax=ax, cmap=plt.cm.Blues, colorbar=True)
plt.xticks(rotation=90)
plt.title("VotingClassifier - Confusion Matrix")
plt.tight_layout()
plt.show()

# 주요 분류 측정 항목을 보여주는 보고서 모듈
print(classification_report(y_test, y_pred))

import tkinter as tk
from tkinter import filedialog, Label, Frame
from PIL import Image, ImageTk
import numpy as np

# 예측 함수
def predict_image():
    file_path = filedialog.askopenfilename(filetypes=[("이미지 파일", "*.jpg;*.jpeg;*.png")])
    if not file_path:
        return

    img = Image.open(file_path)
    img_resized = img.resize((250, 250))
    img_tk = ImageTk.PhotoImage(img_resized)
    image_label.config(image=img_tk)
    image_label.image = img_tk

    features = extract_deep_features(file_path)
    if features is None:
        result_label.config(text="이미지 처리 실패", fg="red")
        return

    features = np.array(features).reshape(1, -1)
    pred_encoded = voting_clf.predict(features)[0]
    pred_label = le.inverse_transform([pred_encoded])[0]

    result_label.config(text=f"예측된 어종: {pred_label}", fg="#007acc")

# 메인 윈도우 설정
root = tk.Tk()
root.title("열대어 어종 분류기")
root.geometry("700x700")
root.configure(bg="white")

# 상단 제목
title_label = tk.Label(root, text="열대어 이미지 분류기", font=("Helvetica", 24, "bold"), bg="white", fg="#003366")
title_label.pack(pady=(40, 10))

# 프레임으로 구역 구분
content_frame = Frame(root, bg="white")
content_frame.pack()

# 이미지 업로드 버튼
btn = tk.Button(content_frame, text="이미지 업로드", font=("Helvetica", 13), command=predict_image,
                bg="#007acc", fg="white", width=20, height=2, relief="flat", cursor="hand2")
btn.pack(pady=20)

# 이미지 표시 라벨
image_label = Label(content_frame, bg="white")
image_label.pack(pady=10)

# 결과 표시
result_label = Label(content_frame, text="", font=("Helvetica", 16, "bold"), bg="white", fg="#333")
result_label.pack(pady=20)

# 실행
root.mainloop()



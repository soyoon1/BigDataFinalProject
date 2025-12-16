# 열대어 어종 식별 모델 개발(빅데이터 교과목 기말 프로젝트)
## 📌 프로젝트 개요
열대어 이미지를 기반으로 어종을 분류하는 이미지 분류 모델을 개발한 빅데이터 교과목 기말 프로젝트입니다.  
Selenium을 활용한 이미지 수집부터 VGG16 기반 특징 추출, 머신러닝 분류 모델 학습 및 성능 평가까지 전체 파이프라인을 구현했습니다.

## 🔍 프로젝트 핵심 포인트
- Selenium 기반 웹 크롤링으로 어종별 이미지 데이터셋 직접 구축
- VGG16을 활용한 8,192차원 특징 벡터 추출
- SMOTE를 적용해 클래스 불균형 문제 해결
- Soft Voting 앙상블을 통해 약 97% 분류 정확도 달성

## 🛠 사용 기술
- Language: Python 3.12
- Deep Learning: TensorFlow, VGG16
- Machine Learning: scikit-learn (Logistic Regression, SVM, RandomForest, Soft Voting)
- Data Processing: NumPy, PIL
- Crawling: Selenium, Chrome WebDriver
- Visualization: matplotlib
<br>

## 📊 프로젝트 진행 과정 및 결과
<div><img src="./readmeImages/1.png" width="800px;" alt=""/></div>
<br>
<div><img src="./readmeImages/2.png" width="800px;" alt=""/></div>
<br>
<div><img src="./readmeImages/3.png" width="800px;" alt=""/></div>
<br>
<div><img src="./readmeImages/4.png" width="800px;" alt=""/></div>
<br>
<div><img src="./readmeImages/5.png" width="800px;" alt=""/></div>
<br>
<div><img src="./readmeImages/6.png" width="800px;" alt=""/></div>

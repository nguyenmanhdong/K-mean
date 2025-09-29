# 🛍️ Customer Segmentation Web App với Flask & K-Means
## 📌 Giới thiệu

Ứng dụng web đơn giản để dự đoán phân khúc khách hàng dựa trên mô hình K-Means đã huấn luyện.
Người dùng nhập thông tin khách hàng (Gender, Age, Annual Income, Spending Score, Profession, Work Experience, Family Size) → hệ thống phân loại khách hàng vào Cluster và gán Segment dễ hiểu ngay lập tức.

## 🛠️ Công nghệ và công cụ sử dụng
| Thành phần        | Công nghệ sử dụng         |
|-------------------|---------------------------|
| Ngôn ngữ lập trình | Python 3                 |
| Web framework     | Flask                     |
| Machine Learning  | K-Means                   |
| Tối ưu tham số    | Optuna                    |
| Xử lý dữ liệu     | pandas, scikit-learn      |
| Lưu mô hình       | joblib                    |
| Trực quan hóa     | matplotlib, seaborn       |
| Frontend          | HTML, CSS, bootstrap 5    |
## 🧠 Logic & hoạt động
Tiền xử lý dữ liệu:

Encode các cột categorical (Gender, Profession) sang số.

Chuẩn hóa dữ liệu numeric bằng StandardScaler.

Huấn luyện mô hình:

Sử dụng K-Means với tất cả các feature:
Gender, Age, Annual Income, Spending Score, Profession, Work Experience, Family Size.

Xác định số cluster tối ưu bằng Elbow Method.

Gán nhãn Segment dễ hiểu cho mỗi cluster:

High Income - High Spending (VIP)

High Income - Low Spending

Low Income - High Spending

Low Income - Low Spending

Middle Income - Moderate Spending

Lưu mô hình K-Means, scaler, encoders và cluster labels ra file .pkl.

Triển khai Flask app:

Giao diện web gồm form nhập dữ liệu khách hàng.

Khi submit → Flask backend dự đoán cluster bằng K-Means.

Kết quả hiển thị: Cluster số + Segment dễ hiểu.

Dữ liệu vừa nhập sẽ giữ nguyên sau khi dự đoán.

## 🎨 Giao diện

🔹 Form nhập dữ liệu:
<img width="1431" height="440" alt="image" src="https://github.com/user-attachments/assets/791a2ba0-4798-4828-987d-ef5df407d3e5" />

Gender, Age, Annual Income, Spending Score, Profession, Work Experience, Family Size

🔹 Kết quả dự đoán:
<img width="1444" height="532" alt="image" src="https://github.com/user-attachments/assets/f6daebcf-51fc-4bc3-9bd8-55076bb1d094" />

Segment dễ hiểu (ví dụ: "High Income - High Spending (VIP)")

(Có thể thêm screenshot nếu muốn)

## 📂 Cấu trúc dự án
```bash
customer_clustering_web/
│── app.py                       # Flask backend
│── templates/
│   └── index.html               # Trang web chính
│── kmeans_full_features.pkl      # Mô hình K-Means đã train
│── scaler_full_features.pkl      # Scaler dùng chuẩn hóa dữ liệu
│── gender_encoder.pkl            # LabelEncoder cho Gender
│── profession_encoder.pkl        # LabelEncoder cho Profession
```

Lưu ý: Project này không có folder static, Bootstrap 5 được load từ CDN.

## 🚀 Khởi chạy ứng dụng
```bash
# 1. Huấn luyện mô hình
NguyenManhDong_lab5.ipynb

# 2. Chạy Flask app
python app.py

# 3. Mở trình duyệt
http://127.0.0.1:5000
```

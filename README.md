
# 🧠 QC-Studio Advanced – MRI Quality Control Dashboard

A lightweight and modular MRI Quality Control (QC) dashboard built with Streamlit.  
This project provides an integrated interface to visualize MRI scans, inspect quality metrics, and assist users in making QC decisions.

---

## 🎯 Problem Statement

MRI quality control is typically:
- Manual
- Time-consuming
- Fragmented across multiple tools

This project aims to **simplify MRI QC workflows** by providing a unified interface for:
- Visualization
- Quality assessment
- Decision support

---

## 🚀 Features

### 🧠 MRI Visualization
- Supports `.nii` MRI files
- Interactive slice viewer (slider-based)
- Image normalization for better contrast

### 📊 Quality Control
- Upload `.tsv` metrics file
- Displays structured metrics
- **QC Decision Engine**:
  - Automatically classifies scans as PASS / FAIL

### 📄 Metadata Inspection
- Displays:
  - Shape
  - Dimensions
  - Min/Max intensity values

### ⚡ User-Friendly Workflow
1. Upload MRI file
2. Upload metrics file
3. Explore slices
4. Get QC decision instantly

---

## 🏗️ Architecture

```

User Input
↓
Data Loader (MRI / Metrics)
↓
Processing Layer
↓
Visualization (Viewer)
↓
QC Decision Engine
↓
User Insight

```

---

## 📁 Project Structure

```

qc-studio-advanced/
│
├── app.py
├── loaders/
├── components/
├── services/
├── utils/

````

---

## ⚙️ Installation

```bash
git clone <your-repo-link>
cd qc-studio-advanced

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt
````

---

## ▶️ Run the App

```bash
python -m streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 📦 Requirements

* streamlit
* nibabel
* numpy
* pandas
* pillow

---

## 🧪 Sample Data

* `sample.nii` → MRI file
* `metrics.tsv` → QC metrics

---

## 🔒 Error Handling

* Handles invalid file uploads
* Prevents crashes on unsupported formats

---

## 🔮 Future Improvements

* Multi-file dataset QC
* Advanced QC metrics (SNR, motion detection)
* 3D visualization
* Export QC reports

---

## 💡 Key Highlights

* Modular architecture
* Real MRI support
* Interactive visualization
* Decision-based QC system

---
## 🤝 Contributing

Contributions are welcome! Whether it's adding support for DICOM files or improving the normalization algorithms, feel free to fork and submit a PR.
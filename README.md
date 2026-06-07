# 📦 Smart File Compression Utility

A Streamlit-based web application that demonstrates **Huffman Coding**, a lossless data compression algorithm used to reduce file size efficiently.

## 🚀 Features

* Upload Text Files
* Character Frequency Analysis
* Huffman Code Generation
* Text Compression
* Compression Ratio Calculation
* Download Compressed Output
* Interactive Streamlit Dashboard

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Pandas
* Huffman Coding
* Heap Queue (Priority Queue)

---

## 📚 DSA Concepts Used

### Binary Tree

Used to build the Huffman Tree.

### Min Heap (Priority Queue)

Used for selecting nodes with minimum frequency.

### Hash Map / Dictionary

Stores character frequencies and Huffman codes.

### Greedy Algorithm

Huffman Coding follows a greedy approach to generate optimal prefix codes.

---

## 📂 Project Structure

```text
smart-file-compression/
│
├── app.py
├── huffman.py
├── requirements.txt
├── README.md
├── sample.txt
│
├── images/
│   ├── output1.png
│   ├── output2.png
│   ├── output3.png
│
└── compressed.txt
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/perumalachaitanya/Smart-File-Compression-Utility.git
```

Move into project folder:

```bash
cd Smart-File-Compression-Utility
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run application:

```bash
streamlit run app.py
```

---

## 📊 Workflow

```text
Input Text File
      ↓
Frequency Calculation
      ↓
Min Heap Creation
      ↓
Huffman Tree Generation
      ↓
Huffman Code Assignment
      ↓
Compression
      ↓
Compression Report
```

---

## 📸 Output Screenshots

### Home Page

![Home](images/output1.png)

### Frequency Table & Huffman Codes

![Analysis](images/output2.png)

### Compression Report

![Report](images/output3.png)

![Report](images/output3.png)
---

## 📈 Sample Output

Original Size: 1200 bits

Compressed Size: 670 bits

Compression Ratio: 0.56

---

## 🎯 Learning Outcomes

* Understanding Huffman Coding
* Working with Binary Trees
* Implementing Priority Queues
* Building Interactive Streamlit Applications
* Applying DSA Concepts in Real Projects
* GitHub Project Documentation

---

## 🔮 Future Enhancements

* Huffman Tree Visualization
* Multiple File Support
* File Decompression Feature
* Compression History Tracking
* Dark/Light Theme Toggle

---

## 👨‍💻 Author

P.S.Chaitanya Sree

B.Tech – Computer Science with Artificial Intelligence

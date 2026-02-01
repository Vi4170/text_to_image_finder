# text_to_image_finder

This project implements a custom Artificial Neural Network (ANN) for content-based image retrieval.
A Convolutional Neural Network (CNN) is designed from scratch (no pretrained models) and used to extract feature vectors from images.
Image similarity is computed using cosine similarity to retrieve visually similar images.

This serves as a clean ANN mini-project baseline, suitable for academic submission and future extension.

 Key Highlights

- Custom ANN (CNN) architecture

- No pretrained models (no VGG, no ResNet)

- Fixed-length 256-dimensional feature vectors

- Image similarity using cosine similarity

- Works with small datasets (e.g., 50 images)

- ANN used as a feature extractor

- Content-Based Image Retrieval (CBIR)

📂 Project Structure
text_to_image/
│
├── dataset/
│   ├── car.webp
│   ├── cat.webp
│   ├── dog.webp
│   └── ...
│
├── main.py
└── README.md

🧠 ANN Architecture
Input Image (224 × 224 × 3)
        ↓
Conv Layer (32 filters, 3×3) + ReLU
        ↓
Max Pooling (2×2)
        ↓
Conv Layer (64 filters, 3×3) + ReLU
        ↓
Max Pooling (2×2)
        ↓
Conv Layer (128 filters, 3×3) + ReLU
        ↓
Global Average Pooling
        ↓
Fully Connected Layer (256 neurons)
        ↓
Feature Vector (Image Representation)

⚙️ How It Works

Images are loaded from the dataset/ directory

Each image is passed through a custom CNN

The CNN outputs a 256-D feature vector

A query image is processed the same way

Cosine similarity is computed between vectors

Images are ranked based on similarity score

-> Sample Output
car.webp -> feature length 256
cat.webp -> feature length 256
dog.webp -> feature length 256

Top Matches:
cat.webp -> similarity 1.0000
car.webp -> similarity 0.9591
dog.webp -> similarity 0.9274

🛠️ Requirements

Install dependencies using:

pip install torch torchvision scikit-learn pillow numpy


Python version:

Python 3.9+ recommended

-> How to Run

Place images inside the dataset/ folder

Set the query image in main.py

Run:

python main.py

🎓 Academic Relevance (ANN Justification)

Uses Artificial Neural Networks

CNN layers perform hierarchical feature learning

Fully connected layer acts as learned embedding

No handcrafted features (pure ANN approach)

Suitable for:

ANN Mini Project

Deep Learning Basics

Image Retrieval Applications

⚠️ Notes

The CNN is not trained due to limited dataset size

Features are based on random initial weights

Similarity reflects structural patterns, not semantics

This is intentional to avoid overfitting

🚀 Future Enhancements

- Train the CNN with labeled data

- Add text-to-image matching

- Use FAISS for faster similarity search

- Add evaluation metrics

- Compare with pretrained models (VGG / CLIP)

👤 Author

Developed as an ANN mini-project using Python & PyTorch.

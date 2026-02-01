<<<<<<< HEAD
import os
import torch
import torch.nn as nn
import torch.nn.functional as F
import torchvision.transforms as transforms
from PIL import Image
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt

# -----------------------------
# PATH CONFIG
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")

# -----------------------------
# BASIC CONFIG
# -----------------------------
IMAGE_SIZE = 224
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# -----------------------------
# IMAGE TRANSFORMS
# -----------------------------
transform = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor(),
])

# -----------------------------
# CUSTOM ANN (CNN)
# -----------------------------
class CustomCNN(nn.Module):
    def __init__(self):
        super(CustomCNN, self).__init__()

        self.conv1 = nn.Conv2d(3, 32, 3, padding=1)
        self.conv2 = nn.Conv2d(32, 64, 3, padding=1)
        self.conv3 = nn.Conv2d(64, 128, 3, padding=1)

        self.pool = nn.MaxPool2d(2, 2)
        self.gap = nn.AdaptiveAvgPool2d((1, 1))
        self.fc = nn.Linear(128, 256)

    def forward(self, x):
        x = self.pool(F.relu(self.conv1(x)))
        x = self.pool(F.relu(self.conv2(x)))
        x = self.pool(F.relu(self.conv3(x)))
        x = self.gap(x)
        x = x.view(x.size(0), -1)
        x = self.fc(x)
        return x

# -----------------------------
# LOAD MODEL
# -----------------------------
model = CustomCNN().to(DEVICE)
model.eval()

# -----------------------------
# IMAGE → FEATURE VECTOR
# -----------------------------
def extract_features(image_path):
    image = Image.open(image_path).convert("RGB")
    image = transform(image).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        features = model(image)

    return features.cpu().numpy().flatten()

# -----------------------------
# BUILD FEATURE DATABASE
# -----------------------------
features = []
image_names = []

print("Loading dataset...\n")

for img_name in os.listdir(DATASET_DIR):
    if img_name.lower().endswith((".jpg", ".png", ".jpeg", ".webp")):
        img_path = os.path.join(DATASET_DIR, img_name)
        feat = extract_features(img_path)
        features.append(feat)
        image_names.append(img_name)
        print(f"{img_name} -> feature length {len(feat)}")

features = np.array(features)

# -----------------------------
# TEXT → IMAGE SEARCH + DISPLAY
# -----------------------------
def text_to_image_search(text_query, top_k=5):
    query_words = text_query.lower().split()

    # Step 1: Filter images by filename
    filtered_indices = [
        i for i, name in enumerate(image_names)
        if any(word in name.lower() for word in query_words)
    ]

    if not filtered_indices:
        print("\nNo images matched the text query.")
        return

    # Step 2: ANN similarity
    query_index = filtered_indices[0]
    query_vector = features[query_index].reshape(1, -1)

    filtered_features = features[filtered_indices]
    similarities = cosine_similarity(query_vector, filtered_features)[0]

    sorted_idx = np.argsort(similarities)[::-1][:top_k]

    print("\nTop Matches:\n")

    # -----------------------------
    # DISPLAY IMAGES
    # -----------------------------
    plt.figure(figsize=(15, 5))

    for i, idx in enumerate(sorted_idx):
        img_name = image_names[filtered_indices[idx]]
        sim_score = similarities[idx]
        img_path = os.path.join(DATASET_DIR, img_name)

        print(f"{img_name} -> similarity {sim_score:.4f}")

        img = Image.open(img_path).convert("RGB")

        plt.subplot(1, top_k, i + 1)
        plt.imshow(img)
        plt.axis("off")
        plt.title(f"{img_name}\n{sim_score:.3f}", fontsize=9)

    plt.tight_layout()
    plt.show()

# -----------------------------
# USER INPUT
# -----------------------------
print("\nEnter text query (example: 'cat sleeping'):")
text_query = input(">> ")

text_to_image_search(text_query)
=======
import os
import torch
import torch.nn as nn
import torch.nn.functional as F
import torchvision.transforms as transforms
from PIL import Image
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# -----------------------------
# CONFIG
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
IMAGE_SIZE = 224
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# -----------------------------
# TRANSFORMS
# -----------------------------
transform = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor(),
])

# -----------------------------
# CUSTOM ANN MODEL
# -----------------------------
class CustomCNN(nn.Module):
    def __init__(self):
        super(CustomCNN, self).__init__()

        self.conv1 = nn.Conv2d(3, 32, 3, padding=1)
        self.conv2 = nn.Conv2d(32, 64, 3, padding=1)
        self.conv3 = nn.Conv2d(64, 128, 3, padding=1)

        self.pool = nn.MaxPool2d(2, 2)
        self.gap = nn.AdaptiveAvgPool2d((1, 1))

        self.fc = nn.Linear(128, 256)  # feature vector

    def forward(self, x):
        x = self.pool(F.relu(self.conv1(x)))
        x = self.pool(F.relu(self.conv2(x)))
        x = self.pool(F.relu(self.conv3(x)))

        x = self.gap(x)
        x = x.view(x.size(0), -1)
        x = self.fc(x)

        return x

# -----------------------------
# LOAD MODEL
# -----------------------------
model = CustomCNN().to(DEVICE)
model.eval()

# -----------------------------
# IMAGE → FEATURE VECTOR
# -----------------------------
def extract_features(image_path):
    image = Image.open(image_path).convert("RGB")
    image = transform(image).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        features = model(image)

    return features.cpu().numpy().flatten()

# -----------------------------
# BUILD FEATURE DATABASE
# -----------------------------
features = []
image_names = []

for img_name in os.listdir(DATASET_DIR):
    if img_name.lower().endswith((".jpg", ".png", ".jpeg", ".webp")):
        img_path = os.path.join(DATASET_DIR, img_name)
        feat = extract_features(img_path)
        print(f"{img_name} -> feature length {len(feat)}")
        features.append(feat)
        image_names.append(img_name)

features = np.array(features)

# -----------------------------
# SIMILARITY MATCHING
# -----------------------------
def find_similar_images(query_image, top_k=3):
    query_feat = extract_features(query_image).reshape(1, -1)
    sims = cosine_similarity(query_feat, features)[0]

    top_idx = np.argsort(sims)[::-1][:top_k]

    print("\nTop Matches:")
    for idx in top_idx:
        print(f"{image_names[idx]} -> similarity {sims[idx]:.4f}")

# -----------------------------
# QUERY
# -----------------------------
find_similar_images(os.path.join(DATASET_DIR, "cat.webp"))


>>>>>>> 861e05e3aea1bbdf5f1db23f23ebe2c0c9132d18

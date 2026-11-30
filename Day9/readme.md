# Day 9: Convolutional Neural Networks (CNN) & Image Classification

## Overview

Day 9 focused on understanding Convolutional Neural Networks (CNNs), image classification, and practical implementation using TensorFlow/Keras.

Learned how CNNs process image data, extract important features, and classify images into different categories. Also completed hands-on coding practice and a mini project using the Fashion MNIST dataset.

## 1. Topics Covered

### Convolutional Neural Networks (CNN)

- Understanding CNNs and their applications.
- Why CNNs are better suited than traditional ANNs for image data.
- Understanding Convolution Layers.
- Learning about Filters (Kernels) and Feature Maps.
- Understanding Max Pooling and Average Pooling.
- Learning about Flatten Layers.
- Understanding Fully Connected Layers.

### Image Classification

- Understanding the image classification workflow.
- Training vs Validation data.
- Understanding Epochs and Batch Size.
- Overfitting in Deep Learning.
- Data Augmentation techniques.
- Model Evaluation using different performance metrics.

## 2. Why CNNs Are Better Than ANNs for Images

Traditional Artificial Neural Networks (ANNs) often flatten images into one-dimensional vectors, making it difficult to directly utilize spatial relationships between pixels.

CNNs are specifically designed for image processing. They preserve spatial information and automatically extract important visual features such as edges, shapes, textures, and patterns using filters.

**Key Advantages of CNNs:**
- Automatic feature extraction.
- Preservation of spatial information.
- Parameter sharing through filters.
- Efficient image processing.
- Better suited for visual recognition tasks.

## 3. Purpose of Convolution and Pooling Layers

### Convolution Layer
The convolution layer applies filters (kernels) to image regions to detect important features such as edges, lines, and patterns.

### Filters (Kernels)
Small matrices that scan images and identify specific visual patterns. CNNs learn filter values during training.

### Feature Maps
The output generated after applying filters to an input image through convolution.

### Pooling Layers
Pooling reduces the spatial dimensions of feature maps while retaining useful information.

- **Max Pooling:** Selects the maximum value from a particular region.
- **Average Pooling:** Calculates the average value of a particular region.

### Flatten Layer
Converts multidimensional feature maps into a one-dimensional vector.

### Fully Connected Layer
Processes extracted features to generate the final classification output.

## 4. Coding Practice

Completed hands-on coding exercises using TensorFlow/Keras.

**Practice 1: Fashion MNIST Dataset**
- Loaded the Fashion MNIST dataset.
- Explored training and testing data.
- Visualized 10 sample images with their labels.
- Normalized image pixel values.
- Prepared image dimensions for CNN input.

**Practice 2: CNN Model Building**
- Created a CNN architecture.
- Implemented Convolution Layer.
- Implemented Max Pooling Layer.
- Added Flatten Layer.
- Added Dense Layers and Output Layer.
- Compiled and trained the model.
- Observed training progress.

**Practice 3: Model Evaluation**
- Evaluated training accuracy.
- Evaluated test accuracy and loss.
- Generated predictions on sample images.
- Compared actual and predicted labels.

## 5. Mini Project: Fashion MNIST Image Classifier Using CNN

### Project Description

Developed a simple Convolutional Neural Network (CNN) using TensorFlow/Keras to classify clothing images from the Fashion MNIST dataset.

The dataset contains 70,000 grayscale images across 10 different clothing categories.

### Dataset Classes

1. T-shirt/top
2. Trouser
3. Pullover
4. Dress
5. Coat
6. Sandal
7. Shirt
8. Sneaker
9. Bag
10. Ankle boot

### Project Workflow

1. Loaded the Fashion MNIST dataset.
2. Explored and visualized sample images.
3. Normalized image pixel values between 0 and 1.
4. Prepared image dimensions for CNN.
5. Built a CNN classification model.
6. Compiled and trained the model.
7. Evaluated model performance on test data.
8. Generated predictions on sample images.
9. Created a confusion matrix.
10. Visualized correctly and incorrectly classified images.

### Model Architecture

The CNN model consists of the following layers:

| Layer | Configuration |
|---|---|
| Input Layer | 28 × 28 × 1 |
| Convolution Layer | 32 Filters, 3 × 3, ReLU |
| Max Pooling | 2 × 2 |
| Flatten Layer | Converts features into 1D vector |
| Dense Layer | 128 Neurons, ReLU |
| Output Layer | 10 Neurons, Softmax |

### Model Training Configuration

- Optimizer: Adam
- Loss Function: Sparse Categorical Crossentropy
- Evaluation Metric: Accuracy
- Epochs: 5
- Batch Size: 32
- Validation Split: 10%

## 6. Model Performance

| Metric | Result |
|---|---|
| Training Accuracy | [Add Training Accuracy]% |
| Testing Accuracy | [Add Testing Accuracy]% |
| Test Loss | [Add Test Loss] |

### Training and Validation Accuracy

![Training Accuracy](outputs/training_accuracy.png)

### Training and Validation Loss

![Training Loss](outputs/training_loss.png)

### Confusion Matrix

![Confusion Matrix](outputs/confusion_matrix.png)

## 7. Prediction Results

### Sample Predictions

Displayed actual and predicted labels for sample test images.

![Sample Predictions](outputs/sample_predictions.png)

### Correctly Classified Images

Visualized 10 correctly classified images with their predicted labels.

![Correct Predictions](outputs/correct_predictions.png)

### Incorrectly Classified Images

Visualized 10 incorrectly classified images with both actual and predicted labels to understand model mistakes.

![Incorrect Predictions](outputs/incorrect_predictions.png)

## 8. Challenges Faced and Solutions

**1. Image Dimensions**

- Challenge: CNN layers require image data in an appropriate input shape.
- Solution: Added an extra channel dimension using NumPy's `newaxis`.

**2. Pixel Value Scaling**

- Challenge: Original image pixel values ranged from 0 to 255.
- Solution: Normalized pixel values by dividing them by 255.

**3. Understanding CNN Architecture**

- Challenge: Understanding how convolution, pooling, flattening, and dense layers work together.
- Solution: Implemented each layer step by step and observed the model architecture using `model.summary()`.

**4. Model Evaluation**

- Challenge: Understanding the difference between training performance and performance on unseen data.
- Solution: Evaluated the model using test accuracy, loss, and a confusion matrix.

**5. Prediction Analysis**

- Challenge: Identifying where the model makes incorrect classifications.
- Solution: Compared actual and predicted labels and visualized correctly and incorrectly classified images.

## 9. Training and Testing Video

A short demonstration of the Fashion MNIST CNN model training and testing process.

**Video:** [Add Training and Testing Video Link]

## 10. Tools and Technologies

- Python
- TensorFlow
- Keras
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook
- VS Code

## 11. Project Structure

```text
Project_CNN/
│
├── MNIST_CNN.ipynb
│
└── outputs/
    ├── sample_images.png
    ├── training_accuracy.png
    ├── training_loss.png
    ├── sample_predictions.png
    ├── confusion_matrix.png
    ├── correct_predictions.png
    └── incorrect_predictions.png
```

## 12. Learning Outcomes

- Understood the fundamentals of CNNs.
- Learned how convolution and pooling layers work.
- Understood image classification workflows.
- Practiced image preprocessing and normalization.
- Built and trained a CNN using TensorFlow/Keras.
- Evaluated model performance using accuracy and loss.
- Analyzed predictions using a confusion matrix.
- Identified correct and incorrect classifications.

---

**Day 9 Successfully Completed!**

Gained practical experience with Convolutional Neural Networks and image classification using TensorFlow/Keras.
# Day 8: Introduction to Deep Learning & Artificial Neural Networks

## Overview

Day 8 focused on understanding the fundamentals of Deep Learning, Artificial Neural Networks (ANNs), Perceptrons, and Activation Functions. I also built my first ANN model using TensorFlow/Keras and trained it on the Fashion MNIST dataset.

## 1. What is Deep Learning?

Deep Learning is a subset of Machine Learning that uses artificial neural networks with multiple layers to learn patterns and features from data.

It is commonly used in:
- Image Recognition
- Natural Language Processing (NLP)
- Speech Recognition
- Self-Driving Cars
- Generative AI

## 2. Difference Between Machine Learning and Deep Learning

| Machine Learning | Deep Learning |
|---|---|
| Uses different algorithms to learn from data. | Uses multi-layered neural networks. |
| Often requires manual feature extraction. | Can automatically learn features. |
| Can work with smaller datasets. | Often benefits from large datasets. |
| Usually requires less computational power. | Can require more computational power. |

## 3. What is a Perceptron?

A Perceptron is the simplest type of artificial neural network. It is a single artificial neuron that takes input values, applies weights and bias, and uses an activation function to produce an output.

Basic formula:

`Output = Activation(Weighted Sum + Bias)`

A perceptron is commonly used to understand the basic working of neural networks and simple classification problems.

## 4. Activation Functions Explored

I explored three important activation functions:

### ReLU (Rectified Linear Unit)
- Converts negative values into zero.
- Commonly used in hidden layers of neural networks.
- Helps neural networks learn non-linear patterns.

### Sigmoid
- Converts values into a range between 0 and 1.
- Commonly used in the output layer for binary classification.

### Tanh
- Converts values into a range between -1 and 1.
- Commonly used in hidden layers and some recurrent neural network architectures.

I also learned about Softmax, which is commonly used in the output layer for multi-class classification.

## 5. Mini Project: Fashion MNIST Classification

Built an Artificial Neural Network using TensorFlow/Keras to classify clothing images from the Fashion MNIST dataset.

### Dataset Information
- Training Images: 60,000
- Testing Images: 10,000
- Image Size: 28 × 28 pixels
- Number of Classes: 10

### Model Architecture
- Input Layer: 28 × 28
- Flatten Layer: Converts images into a 1D array.
- Hidden Layer: 128 neurons with ReLU activation.
- Output Layer: 10 neurons with Softmax activation.

### Model Training
- Optimizer: Adam
- Loss Function: Sparse Categorical Crossentropy
- Epochs: 10
- Batch Size: 32
- Validation Split: 20%

### Final Model Performance

| Metric | Accuracy |
|---|---|
| Training Accuracy | [Enter your training accuracy]% |
| Validation Accuracy | [Enter your validation accuracy]% |
| Testing Accuracy | [Enter your testing accuracy]% |

### Visualizations

The project includes:
- Sample Fashion MNIST dataset images.
- Training and validation accuracy graph.
- Sample predictions with actual and predicted labels.

## 6. Tools and Technologies

- Python
- TensorFlow
- Keras
- NumPy
- Matplotlib
- Jupyter Notebook

## 7. Key Learnings

- Understood the fundamentals of Deep Learning.
- Learned the difference between Machine Learning and Deep Learning.
- Understood Perceptrons and Artificial Neural Networks.
- Explored ReLU, Sigmoid, Tanh, and Softmax activation functions.
- Built and trained an ANN using TensorFlow/Keras.
- Learned dataset exploration and normalization.
- Evaluated model performance using training, validation, and testing accuracy.
- Made predictions on unseen Fashion MNIST images.

## Conclusion

Successfully completed my first Artificial Neural Network project using TensorFlow/Keras. This project provided practical experience in building, training, and evaluating a Deep Learning model for image classification.
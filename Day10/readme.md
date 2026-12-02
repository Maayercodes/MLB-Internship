# Day 10: Transfer Learning & MobileNetV2

## 1. What is Transfer Learning?

Transfer Learning is a Deep Learning technique in which we use a pre-trained model's knowledge for a new task instead of training a model from scratch.

It saves training time, requires less data, and often provides better performance.

## 2. Why I Chose MobileNetV2

I chose MobileNetV2 because:

- It is a lightweight and efficient CNN architecture.
- It provides pre-trained ImageNet weights.
- It is suitable for image classification tasks.
- It requires fewer computational resources compared to larger CNN models.
- It supports Transfer Learning and Fine-Tuning.

## 3. Project Implementation

**Project:** Cats vs Dogs Image Classifier

**Dataset:** Cats vs Dogs using TensorFlow Datasets (TFDS)

**Technologies Used:**
- Python
- TensorFlow
- Keras
- TensorFlow Datasets (TFDS)
- MobileNetV2
- NumPy
- Matplotlib

### Implementation Steps

1. Loaded the Cats vs Dogs dataset using TFDS.
2. Preprocessed and resized images to 224 × 224 pixels.
3. Split the dataset into 80% training and 20% validation.
4. Loaded MobileNetV2 with pre-trained ImageNet weights.
5. Froze the base model layers.
6. Added custom classification layers.
7. Compiled and trained the classification model.
8. Evaluated the model using validation data.
9. Generated sample predictions.
10. Visualized training and validation accuracy and loss.

## 4. Experiments to Improve Accuracy

The following experiments were considered for improving model performance:

- Adjusting the number of training epochs.
- Experimenting with different learning rates.
- Testing different batch sizes.
- Applying data augmentation.
- Fine-tuning selected pre-trained MobileNetV2 layers.


## 5. Final Validation Accuracy

- **Minimum Accuracy Target:** 90%
- **Expected Accuracy Target:** 93%

## 6. Key Challenges

- Understanding Transfer Learning and MobileNetV2 architecture.
- Loading and preparing the Cats vs Dogs dataset using TFDS.
- Resolving Windows file path and dataset generation issues.
- Understanding image preprocessing requirements.
- Working with frozen pre-trained model layers and custom classification layers.
- Understanding model training and validation performance.

## 7. Lessons Learned

- Understood the fundamentals of Transfer Learning.
- Learned how to use pre-trained MobileNetV2 models.
- Practiced feature extraction and freezing model layers.
- Learned to build custom classification heads using Keras.
- Gained practical experience with image preprocessing.
- Learned how to train and evaluate image classification models.
- Understood how Fine-Tuning can help improve model performance.

## 8. Conclusion

Day 10 helped me understand Transfer Learning and its practical applications in Computer Vision. By working with MobileNetV2 and the Cats vs Dogs dataset, I gained hands-on experience in building an image classification model using a pre-trained CNN architecture.

This project strengthened my understanding of Deep Learning, image preprocessing, model training, and evaluation.
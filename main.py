import os
import cv2
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf


# mnist = tf.keras.datasets.mnist
# (x_train, y_train), (x_test, y_test) = mnist.load_data()

# x_train = x_train.reshape(-1, 28, 28, 1) / 255.0
# x_test = x_test.reshape(-1, 28, 28, 1) / 255.0

# # Data augmentation as part of the model
# data_augmentation = tf.keras.Sequential([
#     tf.keras.layers.RandomRotation(0.24),  #% rotation
#     tf.keras.layers.RandomTranslation(0.2, 0.2),  #% shift
#     tf.keras.layers.RandomZoom(-0.2, 0.2)  #% zoom
# ])

# # relu n other strings
# model = tf.keras.models.Sequential([
#     data_augmentation,  # Augmentation happens here during training
#     tf.keras.layers.Flatten(input_shape=(28, 28, 1)),
#     tf.keras.layers.Dense(128, activation='sigmoid'),
#     tf.keras.layers.Dense(128, activation='sigmoid'),
#     tf.keras.layers.Dense(10, activation='softmax')
# ])

# # Using LeakyReLU
# # model = tf.keras.models.Sequential([
# #     data_augmentation,
# #     tf.keras.layers.Flatten(input_shape=(28, 28, 1)),
# #     tf.keras.layers.Dense(128),
# #     tf.keras.layers.LeakyReLU(negative_slope=0.01),
# #     tf.keras.layers.Dense(128),
# #     tf.keras.layers.LeakyReLU(negative_slope=0.01),
# #     tf.keras.layers.Dense(10, activation='softmax')
# # ])

# model.compile(optimizer='adam', 
#               loss='sparse_categorical_crossentropy', 
#               metrics=['accuracy'])

# model.fit(x_train, y_train, epochs=30, validation_data=(x_test, y_test))

# model.save('handwritten_num/handwritten.keras')



# model = tf.keras.models.load_model('handwritten_num/handwritten.keras')

# image_number = 1
# while os.path.isfile(f"handwritten_num/pictures/digit{image_number}.png"):
#     try:
#         img = cv2.imread(f"handwritten_num/pictures/digit{image_number}.png")[:,:,0]
#         coords = cv2.findNonZero(img)
#         x, y, w, h = cv2.boundingRect(coords)
#         #crops the digit only
#         digit = img[y:y+h, x:x+w]
#         #centers it
#         img = np.invert(np.array([img]))
#         prediction = model.predict(img)
#         print(f"this digit is probably a {np.argmax(prediction)} with {int(max(prediction[0])*100)}% confidence")
#         idx_second = np.argsort(prediction[0])[-2]
#         print(f"second option is a {idx_second} with {int(prediction[0][idx_second]*100)}% confidence")
#         print(f"its definately not a {np.argmin(prediction)}")
#         plt.imshow(img[0], cmap=plt.cm.binary)
#         plt.show()
#     except:
#         print("Error!")
#     finally:
#         image_number += 1
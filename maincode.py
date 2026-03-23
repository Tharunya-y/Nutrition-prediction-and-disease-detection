import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import numpy as np
import pandas as pd
from tensorflow import keras
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.pipeline import Pipeline
import keras.utils as image
from PIL import Image
import RPi.GPIO as GPIO
from RPLCD import CharLCD
import time

import os
import tensorflow as tf
import numpy as np
from tensorflow import keras
from skimage import io
from tensorflow.keras.preprocessing import image
GPIO.setwarnings(False)
lcd = CharLCD(pin_rs=15, pin_rw=18, pin_e=16, pins_data=[21, 22, 23, 24],
              numbering_mode=GPIO.BOARD,
              cols=16, rows=2)
pm11=37
pm12=35
pm21=33
pm22=31
m1=40
m2=38
m3=36
m4=32
irr=13
irm=12
irl=11
irc=29
GPIO.setup(pm11,GPIO.OUT)
GPIO.setup(pm12,GPIO.OUT)
GPIO.setup(pm21,GPIO.OUT)
GPIO.setup(pm22,GPIO.OUT)
GPIO.setup(m1,GPIO.OUT)
GPIO.setup(m2,GPIO.OUT)
GPIO.setup(m3,GPIO.OUT)
GPIO.setup(m4,GPIO.OUT)
GPIO.setup(irr,GPIO.IN)
GPIO.setup(irl,GPIO.IN)
GPIO.setup(irm,GPIO.IN)
GPIO.setup(irc,GPIO.IN)
GPIO.output(pm11,0)
GPIO.output(pm12,0)
GPIO.output(pm21,0)
GPIO.output(pm22,0)

def p1on():
    GPIO.output(pm11,1)
    GPIO.output(pm12,0)
    time.sleep(1.5)
    GPIO.output(pm11,0)
    GPIO.output(pm12,0)
def p2on():
    GPIO.output(pm21,1)
    GPIO.output(pm22,0)
    time.sleep(1.5)
    GPIO.output(pm21,0)
    GPIO.output(pm22,0)

def capture():
    import cv2
    cam_port = 0
    cam = cv2.VideoCapture(cam_port)
    result, image = cam.read()
    if result:
        cv2.imshow("leaf", image)
        cv2.imwrite("1.JPG", image)
        cv2.waitKey(0)
        cv2.destroyWindow("leaf")

model =tf.keras.models.load_model('Paddy.h5',compile=False)


def model_predict(img_path, model):
    img = image.load_img(img_path, grayscale=False, target_size=(64, 64))
    show_img = image.load_img(img_path, grayscale=False, target_size=(64, 64))
    x = image.img_to_array(img)
    x = np.expand_dims(x, axis=0)
    x = np.array(x, 'float32')
    x /= 255
    preds = model.predict(x)
    return preds

def load_image(image_file):
	img = Image.open(image_file)
	return img
    
def check():

    lr = keras.models.load_model('weights.hdf5')
    #Prediction Pipeline
    class Preprocessor(BaseEstimator, TransformerMixin):
        def fit(self,img_object):
            return self
        
        def transform(self,img_object):
            img_array = image.img_to_array(img_object)
            expanded = (np.expand_dims(img_array,axis=0))
            return expanded

    class Predictor(BaseEstimator, TransformerMixin):
        def fit(self,img_array):
            return self
        
        def predict(self,img_array):
            probabilities = lr.predict(img_array)
            predicted_class = ['P_Deficiency', 'Healthy', 'N_Deficiency', 'K_Deficiency'][probabilities.argmax()]
            return predicted_class

    full_pipeline = Pipeline([('preprocessor',Preprocessor()),
                            ('predictor',Predictor())])
    return full_pipeline

def output(full_pipeline,img):
   a=  img
   #a = img.decode('utf-8', 'ignore') 
   a= a.resize((224,224))
   predic = full_pipeline.predict(a)
   return(predic)


def nutrients():
    full_pipeline = check()
    img = load_image('1.JPG')
    prediction = output(full_pipeline,img)
    print(prediction)
    preds = model_predict('1.JPG', model)
    print(preds[0])
    disease_class = ['Bacterial_blight', 'healthy', 'Leaf_scald','narrow_brown_spot','brown_spot','Leaf_blast']
    a = preds[0]
    ind=np.argmax(a)
    print('Prediction:', disease_class[ind])
    result=disease_class[ind]
    print(result)
    lcd.clear()
    lcd.write_string(prediction)
    lcd.cursor_pos = (1, 0)
    lcd.write_string(result)
    if(prediction!='Healthy'):
        p1on()
    if(result!='healthy'):
        p2on()
    GPIO.output(m1,0)
    GPIO.output(m2,1)
    GPIO.output(m3,0)
    GPIO.output(m4,1)
    time.sleep(0.8)

lcd.clear()
lcd.write_string("Plant Nutrients &")
    
lcd.cursor_pos = (1, 0)
lcd.write_string("Deficiency D Sys")

while 1:
    
    if (GPIO.input(irr)==0 and GPIO.input(irl)==0):
        GPIO.output(m1,0)
        GPIO.output(m2,1)
        GPIO.output(m3,0)
        GPIO.output(m4,1)
    elif (GPIO.input(irr)==1 and GPIO.input(irl)==0):
        GPIO.output(m1,0)
        GPIO.output(m2,1)
        GPIO.output(m3,0)
        GPIO.output(m4,0)
    elif (GPIO.input(irr)==0 and GPIO.input(irl)==1):
        GPIO.output(m1,0)
        GPIO.output(m2,0)
        GPIO.output(m3,0)
        GPIO.output(m4,1)
    
    else:
        GPIO.output(m1,0)
        GPIO.output(m2,0)
        GPIO.output(m3,0)
        GPIO.output(m4,0)
    if(GPIO.input(irc)==0):
        GPIO.output(m1,0)
        GPIO.output(m2,0)
        GPIO.output(m3,0)
        GPIO.output(m4,0)
        capture()
        nutrients()
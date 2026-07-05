import cv2
import numpy as np
import matplotlib.pyplot as plt
import math
import sys
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt

"""
PreProcessing class its a simple way to find a contours of bullet on target
converting function is used for preprocess image, delete a noise,convert color to gray, find edges and return binary image and connect pixels gaps using dilate function, values using in functions were chosen in arbitraly way.

"""
class Finder:
    def converting(self, image):
        blurred = cv2.GaussianBlur(image, (5, 5), 0)
        gray = cv2.cvtColor(blurred, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 70, 150)
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
        edges = cv2.dilate(edges, kernel, iterations=1)
        return edges

    def find_contours(self, image, original_img): 
        contours, _ = cv2.findContours(image, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
        cirlce_contours = []
        centre_of_contours=[]
        total_points = 0 
        
        for cnt in contours:
            #lenght of contour, (in this case it is a circumference, True mean contour is closed)
            perimeter = cv2.arcLength(cnt, True) 
            area = cv2.contourArea(cnt)
            #dont takes a too small or too big areas
            if area < 35 or area > 3000 or perimeter == 0:
                continue
            #this value is -> how the contour is equal to ideal circle
            circularity = (4 * np.pi * area) / (perimeter ** 2)
            if 0.66 <= circularity <= 1.6:
                cirlce_contours.append(cnt)
                moment = cv2.moments(cnt)
                if moment["m00"] !=0:
                    centre_x = int(moment["m10"] / moment["m00"])
                    centre_y = int(moment["m01"] / moment["m00"])
                    centre_of_contours.append((centre_x,centre_y))
                    distance = math.sqrt((307 - centre_x)**2 + (205 - centre_y)**2)
                    print(distance)

                    points = 0
                    
                    #the value of cases have to be change to more aqurative
                    
                    match distance:
                        case x if x < 15:    
                            points = 10
                        case x if x < 32:    
                            points = 9
                        case x if x < 50:    
                            points = 8
                        case x if x < 68:    
                            points = 7
                        case x if x < 86:    
                            points = 6
                        case x if x < 104:   
                            points = 5
                        case x if x < 122:   
                            points = 4
                        case x if x < 140:   
                            points = 3
                        case x if x < 158:   
                            points = 2
                        case x if x < 185:   
                            points = 1
                        case _:              
                            points = 0
                    
                    total_points += points 
                    print(f"centre of contours {centre_x, centre_y}, points: {points}")

                    cv2.circle(original_img,(centre_x,centre_y),1,(0,0,255),2)

        return cirlce_contours, total_points

class GameScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.layout_gry = QVBoxLayout(self)
        self.layout_gry.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_info = QLabel("ANALIZA TARCZY STRZELECKIEJ")
        self.label_info.setStyleSheet("font-size: 24px; font-weight: bold; color: #2C3E50;")
        self.layout_gry.addWidget(self.label_info)
        self.gg = Finder()
        self.img = cv2.imread('./database/photo1.jpg') 
        
        if self.img is None:
            self.label_wynik = QLabel("Błąd: Nie znaleziono pliku tarczy w './database/photo1.jpg'")
            self.label_wynik.setStyleSheet("color: red; font-size: 16px;")
            self.layout_gry.addWidget(self.label_wynik)
        else:
            img_processed = self.gg.converting(self.img)
            contours, zdobyte_punkty = self.gg.find_contours(img_processed, self.img) 
            cv2.drawContours(self.img,contours,-1,(0,255,0),2)
            cv2.imshow("dd", self.img)           
            self.label_wynik = QLabel(f"Wykryte przestrzeliny: {len(contours)}\nSuma punktów: {zdobyte_punkty}")
            self.label_wynik.setStyleSheet("font-size: 18px; color: green; font-weight: bold; margin-top: 20px;")
            self.layout_gry.addWidget(self.label_wynik)
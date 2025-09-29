from tkinter import filedialog
import time
import tkinter
import os
from tkinter import ttk
import numpy as np
from PIL import Image, ImageTk
import tkinter
import math
from tkcalendar import Calendar
import zipfile
import threading
import re
import babel.numbers
from screeninfo import get_monitors
import tkinter as tk
import pygetwindow as gw
from tkinter.scrolledtext import ScrolledText
import sys
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import pygetwindow as gw
from PIL import Image, ImageTk

class RedirectText(object):
    def __init__(self, widget):
        self.widget = widget
        self.widget.config(state='disabled')
        self.widget.bind("<Key>", lambda e: "break")

    def write(self, string):
        self.widget.config(state='normal')
        self.widget.insert(tk.END, string)
        self.widget.see(tk.END)
        self.widget.config(state='disabled')

    def flush(self):
        pass



def DC_resistance_test_code(type_of_winding, number_winding, location_tap, num_tap, temperature,
                            Rm_factory1, Rm_factory2, Rm_factory3, Rm_ph1, Rm_ph2, Rm_ph3,Ts,D1,D2,D3):

    def res(temperature, num_type, num_tap, Rm_ph, Rm_factory,Ts,w,table):
        Rm_answer_ph = np.zeros((int(num_tap), 3))
        print('Winding ',w)
        # resistance value
        for v in range(0, int(num_tap)):
            # Ts = 75
            Tm = temperature
            Rs_ph1 = (Ts + num_type) / (Tm + num_type)
            Rm_answer_ph[v][0] = Rm_ph[v][0] * Rs_ph1

            # Ts = 75
            Tm = temperature
            Rs_ph2 = (Ts + num_type) / (Tm + num_type)
            Rm_answer_ph[v][1] = Rm_ph[v][1] * Rs_ph2

            # Ts = 75
            Tm = temperature
            Rs_ph3 = (Ts + num_type) / (Tm + num_type)
            Rm_answer_ph[v][2] = Rm_ph[v][2] * Rs_ph3

        for v in range(0, int(num_tap)):
            if abs(Rm_answer_ph[v][2] - Rm_answer_ph[v][1]) > (0.05 * Rm_answer_ph[v][2]):
                print('DC resistance test tap ', v + 1, ': phV-phW fault')
                table[1][v].config(bg='red')
            if abs(Rm_answer_ph[v][2] - Rm_answer_ph[v][0]) > (0.05 * Rm_answer_ph[v][0]):
                print('DC resistance test tap ', v + 1, ': phU-phW fault')
                table[2][v].config(bg='red')
            if abs(Rm_answer_ph[v][0] - Rm_answer_ph[v][1]) > (0.05 * Rm_answer_ph[v][1]):
                print('DC resistance test tap ', v + 1, ': phU-phV fault')
                table[0][v].config(bg='red')


            if abs(Rm_factory[v][2] - Rm_answer_ph[v][2]) > (0.05 * Rm_factory[v][2]):
                print('DC resistance test (value factory) tap ', v + 1, ': phW-factory fault')
                table[2][v].config(bg='red')
            if abs(Rm_factory[v][1] - Rm_answer_ph[v][1]) > (0.05 * Rm_factory[v][1]):
                print('DC resistance test (value factory) tap ', v + 1, ': phV-factory fault')
                table[1][v].config(bg='red')
            if abs(Rm_factory[v][0] - Rm_answer_ph[v][0]) > (0.05 * Rm_factory[v][0]):
                print('DC resistance test (value factory) tap ', v + 1, ': phU-factory fault')
                table[0][v].config(bg='red')

        return Rm_answer_ph

    temperature = int (temperature)
    if type_of_winding == '1':
        num_type = 225
    else:
        num_type = 234.5

    #//////////////////////////////////////////// input

    if location_tap == 1: num_tap1 = num_tap
    else: num_tap1 = 1
    if location_tap == 2: num_tap2 = num_tap
    else: num_tap2 = 1
    if location_tap == 3: num_tap3 = num_tap
    else: num_tap3 = 1
    Ts = int(Ts)
    Rm_ph1 = res(temperature, num_type, num_tap1, Rm_ph1, Rm_factory1,Ts,1,D1)
    Rm_ph2 = res(temperature, num_type, num_tap2, Rm_ph2, Rm_factory2,Ts,2,D2)
    if number_winding == 3:
        Rm_ph3 = res(temperature, num_type, num_tap3, Rm_ph3, Rm_factory3,Ts,3,D3)
    print('resistance winding 1= ',Rm_ph1)
    print('resistance winding 2= ',Rm_ph2)
    if location_tap == 1: Rm_answer_ph = Rm_ph1
    if location_tap == 2: Rm_answer_ph = Rm_ph2
    if location_tap == 3: Rm_answer_ph = Rm_ph3
    # check slope & ripple
    print('* Linear curve *')
    try:
        error = 0
        for i in range(0, int(num_tap)):
            slope1 = abs(Rm_answer_ph[0][0] - Rm_answer_ph[1][0])
            slope2 = abs(Rm_answer_ph[0][1] - Rm_answer_ph[1][1])
            slope3 = abs(Rm_answer_ph[0][2] - Rm_answer_ph[1][2])

            if  (Rm_answer_ph[i][0] < Rm_answer_ph[i + 1][0] or \
                    1.05*slope1 < abs(Rm_answer_ph[i][0] - Rm_answer_ph[i + 1][0]) < 0.95 * slope1):
                print('DC resistance curve test phaseA tap ', i+2, ': Check')
                error = 1
            # else:
            #     print('DC resistance test phaseA tap ', i+1, ': Check')
            #     answer_DC_resistance_test = 'error'

            try:
                if (Rm_answer_ph[i][1] < Rm_answer_ph[i + 1][1] or \
                        1.05*slope2 < abs(Rm_answer_ph[i][1] - Rm_answer_ph[i + 1][1]) < 0.95 * slope2):
                    print('DC resistance curve test phaseB tap ', i+2, ': Check')
                    error = 1
                # else:
                #     print('DC resistance test phaseB tap ', i+1, ': Check')
                #     answer_DC_resistance_test = 'error'
            except: pass

            try:
                if (Rm_answer_ph[i][2] < Rm_answer_ph[i + 1][2] or \
                        1.05*slope3 < abs(Rm_answer_ph[i][2] - Rm_answer_ph[i + 1][2]) < 0.95 * slope3):
                    print('DC resistance curve test phaseC tap ', i+2, ': Check')
                    error = 1
                # else:
                #     print('DC resistance test phaseC tap ', i+1, ': Check')
                #     answer_DC_resistance_test = 'error'
            except: pass

        if error == 0: print('result : OK')
    except:
        pass

    if error == 1:
        # V shape
        print('* V shape curve *')
        error = 0
        try:

            for i in range(0, 9):
                slope1 = abs(Rm_answer_ph[0][0] - Rm_answer_ph[1][0])
                slope2 = abs(Rm_answer_ph[0][1] - Rm_answer_ph[1][1])
                slope3 = abs(Rm_answer_ph[0][2] - Rm_answer_ph[1][2])

                if (Rm_answer_ph[i][0] < Rm_answer_ph[i + 1][0] or \
                        1.1*slope1 < abs(Rm_answer_ph[i][0] - Rm_answer_ph[i + 1][0]) < 0.9 * slope1):
                    print('DC resistance curve test phaseA tap ', i+2, ': Check')
                    error = 1
                # else:
                #     print('DC resistance test phaseA tap ', i+1, ': Check')
                #     answer_DC_resistance_test = 'error'

                try:
                    if (Rm_answer_ph[i][1] < Rm_answer_ph[i + 1][1] or \
                            1.1*slope2 < abs(Rm_answer_ph[i][1] - Rm_answer_ph[i + 1][1]) < 0.9 * slope2):
                        print('DC resistance curve test phaseB tap ', i+2, ': Check')
                        error = 1
                    # else:
                    #     print('DC resistance test phaseB tap ', i+1, ': Check')
                    #     answer_DC_resistance_test = 'error'
                except: pass

                try:
                    if (Rm_answer_ph[i][2] < Rm_answer_ph[i + 1][2] or \
                            1.1*slope3 < abs(Rm_answer_ph[i][2] - Rm_answer_ph[i + 1][2]) < 0.9 * slope3):
                        print('DC resistance curve test phaseC tap ', i+2, ': Check')
                        error = 1
                    # else:
                    #     print('DC resistance test phaseC tap ', i+1, ': Check')
                    #     answer_DC_resistance_test = 'error'
                except: pass
        except:
            pass

        try:

            for i in range(9, int(num_tap)):

                slope1 = abs(Rm_answer_ph[9][0] - Rm_answer_ph[10][0])
                slope2 = abs(Rm_answer_ph[9][1] - Rm_answer_ph[10][1])
                slope3 = abs(Rm_answer_ph[9][2] - Rm_answer_ph[10][2])

                if (Rm_answer_ph[i][0] > Rm_answer_ph[i + 1][0] or \
                        1.1*slope1 < abs(Rm_answer_ph[i][0] - Rm_answer_ph[i + 1][0]) < 0.9 * slope1):
                    print('DC resistance curve test phaseA tap ', i+2, ': Check')
                    error = 1
                # else:
                #     print('DC resistance test phaseA tap ', i+1, ': Check')
                #     answer_DC_resistance_test = 'error'

                try:
                    if (Rm_answer_ph[i][1] > Rm_answer_ph[i + 1][1] or \
                            1.1*slope2 < abs(Rm_answer_ph[i][1] - Rm_answer_ph[i + 1][1]) < 0.9 * slope2):
                        print('DC resistance curve test phaseB tap ', i+2, ': Check')
                        error = 1
                    # else:
                    #     print('DC resistance test phaseB tap ', i+1, ': Check')
                    #     answer_DC_resistance_test = 'error'
                except: pass

                try:
                    if (Rm_answer_ph[i][2] > Rm_answer_ph[i + 1][2] or \
                            1.1*slope3 < abs(Rm_answer_ph[i][2] - Rm_answer_ph[i + 1][2]) < 0.9 * slope3):
                        print('DC resistance curve test phaseC tap ', i+2, ': Check')
                        error = 1
                    # else:
                    #     print('DC resistance test phaseC tap ', i+1, ': Check')
                    #     answer_DC_resistance_test = 'error'
                except: pass

        except:
            pass

        if error == 0: print('result : OK')

    # Z shape
    if error == 1:
        error = 0
        print('* Z shape curve *')

        try:

            for i in range(0, 8):
                slope1 = abs(Rm_answer_ph[0][0] - Rm_answer_ph[1][0])
                slope2 = abs(Rm_answer_ph[0][1] - Rm_answer_ph[1][1])
                slope3 = abs(Rm_answer_ph[0][2] - Rm_answer_ph[1][2])

                if (Rm_answer_ph[i][0] < Rm_answer_ph[i + 1][0] or \
                        1.05*slope1 < abs(Rm_answer_ph[i][0] - Rm_answer_ph[i + 1][0]) < 0.95 * slope1):
                    print('DC resistance curve test phaseA tap ', i+2, ': Check')
                    error = 1
                # else:
                #     print('DC resistance test phaseA tap ', i+1, ': Check')
                #     answer_DC_resistance_test = 'error'

                try:
                    if (Rm_answer_ph[i][1] < Rm_answer_ph[i + 1][1] or \
                            1.05*slope2 < abs(Rm_answer_ph[i][1] - Rm_answer_ph[i + 1][1]) < 0.95 * slope2):
                        print('DC resistance curve test phaseB tap ', i+2, ': Check')
                        error = 1
                    # else:
                    #     print('DC resistance test phaseB tap ', i+1, ': Check')
                    #     answer_DC_resistance_test = 'error'
                except:
                    pass

                try:
                    if (Rm_answer_ph[i][2] < Rm_answer_ph[i + 1][2] or \
                            1.05*slope3 < abs(Rm_answer_ph[i][2] - Rm_answer_ph[i + 1][2]) < 0.95 * slope3):
                        print('DC resistance curve test phaseC tap ', i+2, ': Check')
                        error = 1
                    # else:
                    #     print('DC resistance test phaseC tap ', i+1, ': Check')
                    #     answer_DC_resistance_test = 'error'
                except:
                    pass
        except:
            pass

        try:

            for i in range(10, int(num_tap)):

                slope1 = abs(Rm_answer_ph[10][0] - Rm_answer_ph[11][0])
                slope2 = abs(Rm_answer_ph[10][1] - Rm_answer_ph[11][1])
                slope3 = abs(Rm_answer_ph[10][2] - Rm_answer_ph[11][2])

                if (Rm_answer_ph[i][0] < Rm_answer_ph[i + 1][0] or \
                        1.05*slope1 < abs(Rm_answer_ph[i][0] - Rm_answer_ph[i + 1][0]) < 0.95 * slope1):
                    print('DC resistance curve test phaseA tap ', i+2, ': Check')
                    error = 1
                # else:
                #     print('DC resistance test phaseA tap ', i+1, ': Check')
                #     answer_DC_resistance_test = 'error'

                try:
                    if (Rm_answer_ph[i][1] < Rm_answer_ph[i + 1][1] or \
                            1.05*slope2 < abs(Rm_answer_ph[i][1] - Rm_answer_ph[i + 1][1]) < 0.95 * slope2):
                        print('DC resistance curve test phaseB tap ', i+2, ': Check')
                        error = 1
                    # else:
                    #     print('DC resistance test phaseB tap ', i+1, ': Check')
                    #     answer_DC_resistance_test = 'error'
                except:
                    pass

                try:
                    if (Rm_answer_ph[i][2] < Rm_answer_ph[i + 1][2] or \
                            1.05*slope3 < abs(Rm_answer_ph[i][2] - Rm_answer_ph[i + 1][2]) < 0.95 * slope3):
                        print('DC resistance curve test phaseC tap ', i+2, ': Check')
                        error = 1
                    # else:
                    #     print('DC resistance test phaseC tap ', i+1, ': Check')
                    #     answer_DC_resistance_test = 'error'
                except:
                    pass

        except:
            pass

        if error == 0: print('result : OK')


    try:
        os.mkdir(r"C:\Users\Public\data_soldier\DC_resistance_test")
    except: pass


    # np.savetxt(r"C:\Users\Public\data_soldier\DC_resistance_test" + '\\' + Name_trans + ".csv",Rm_answer_ph,fmt='%.4e')

    return Rm_answer_ph

def Impedance_percentage_code(value_factory, type, infor,D):
    # Impedance percentage
    # print('\n*  percentage Impedance test *')
    Z_percentage = np.zeros(3)
    Z_percentage_factor = []
    Z_percentage_past = np.loadtxt(r'C:\data_test\Impedance_test\1.txt')
    tap = ['1', '10', '19']
    for i in range(0,3):
        Z_factory = value_factory[i]
        Z_factory = np.round(float(Z_factory),5)
        Z_percentage_factor.append(Z_factory)

    # U0k_past = np.zeros(1)
    X_percentage_past = np.zeros(1)
    type_of_test = type
    S_3ph = infor[0]
    S_3ph = float(S_3ph)
    if type_of_test == '2':
        for i in range(0, 3):
            print('Tap: ',tap[i])
            V_LL = infor[1 + (i*8)]
            V_LL = float(V_LL)
            E1 = infor[2 + (i*8)]
            E1 = float(E1)
            E2 = infor[3 + (i*8)]
            E2 = float(E2)
            E3 = infor[4 + (i*8)]
            E3 = float(E3)
            I1 = infor[5 + (i*8)]
            I1 = float(I1)
            I2 = infor[6 + (i*8)]
            I2 = float(I2)
            I3 = infor[7 + (i*8)]
            I3 = float(I3)

            Z_percentage[i] = (100 / math.sqrt(3)) * ((E1 + E2 + E3) / (I1 + I2 + I3)) * (S_3ph / (V_LL ** 2))
            D[0][i].delete(0, tk.END)
            D[0][i].insert(0, Z_percentage[i])
            D[1][i].delete(0, tk.END)
            D[1][i].insert(0, round((abs(Z_percentage_factor[i] - Z_percentage[i])/Z_percentage_factor[i]) * 100,3))
            if not abs(Z_percentage[i] - Z_percentage_factor[i]) <= 0.03 * Z_percentage_factor[i]:
                D[0][i].config(bg='red')
                print('percentage Impedance test = fault compare with factory value')
            # if not abs(Z_percentage[i] - Z_percentage_past[i]) <= 0.03 * Z_percentage_past[i]:
            #     print('percentage Impedance test = fault compare with past value')

    if type_of_test == '1':
        V_LL = infor[0]
        V_LL = float(V_LL)
        X1 = infor[1]
        X1 = float(X1)
        X2 = infor[2]
        X2 = float(X2)
        X3 = infor[3]
        X3 = float(X3)
        sum_X = X1 + X2 + X3
        X_percentage = (1 / 60) * sum_X * (S_3ph / (V_LL ** 2))

      #@@  if not abs(X_percentage - X_percentage_past) < 0.02 * X_percentage_past:
            # print('X test = fault compare with past value')

    # print('* Zero percentage Impedance *')
    # Z0 = zero
    # Z0 = float(Z0)
    #
    # U0k = ((Z0 * S_3ph) / (V_LL ** 2)) * 100
    # if abs(U0k - U0k_past) < 0.02 * U0k_past:
    #     ss = 'Noload current test : OK'
    # else:
    #     print('Zero percentage Impedance = Check')
    # if type_of_test == '1' or type_of_test == '3': output_X = X_percentage
    # if type_of_test == '2': output_X = Z_percentage
    # print('Impedance percentage : ', output_X)


def insulation_resistance_code(type_insulation,temp,resis, resis_factory ,root ,num_winding,D):

    temp = int(temp)

    matrix_K_T = np.zeros(80)

    matrix_K_T[0] = 0.25
    matrix_K_T[5] = 0.36
    matrix_K_T[10] = 0.5
    matrix_K_T[15] = 0.75
    matrix_K_T[20] = 1
    matrix_K_T[25] = 1.4
    matrix_K_T[30] = 1.98
    matrix_K_T[35] = 2.8
    matrix_K_T[40] = 3.95
    matrix_K_T[45] = 5.6
    matrix_K_T[50] = 7.85
    matrix_K_T[55] = 11.2
    matrix_K_T[60] = 15.85
    matrix_K_T[65] = 22.4
    matrix_K_T[70] = 31.5
    matrix_K_T[75] = 44.7
    # -10
    matrix_K_T[76] = 0.125
    # -5
    matrix_K_T[77] = 0.180

    # interpolation
    if 0 > temp > -5:
        K_T = matrix_K_T[77] * ((0 - temp) / (5)) + \
              matrix_K_T[0] * ((temp + 5) / (5))

    if -5 > temp > -10:
        K_T = matrix_K_T[76] * ((-5 - temp) / (5)) + \
              matrix_K_T[0] * ((temp + 10) / (5))
    else:
        remaining_5 = temp % 5
        if remaining_5 == 0:
            K_T = matrix_K_T[temp]
        else:
            minimum = temp - remaining_5
            maximum = 5 - remaining_5 + temp

            F_minimum = matrix_K_T[minimum]
            F_maximum = matrix_K_T[maximum]

            K_T = F_minimum * ((maximum - temp) / (maximum - minimum)) + \
                  F_maximum * ((temp - minimum) / (maximum - minimum))

    if type_insulation == '2':
        if num_winding == 2:
            name_test = ['* HV_E *', '* LV_E *', '* HV_LV *']
            num = 3
        if num_winding == 3:
            name_test = ['* HV_E *','* LV_E *','* TV_E *','* HV_LV *','* HV_TW *','* LV_TW *']
            num = 6
        IR_factory = np.zeros((num, 2))
        IR_T_past = np.loadtxt(r'C:\data_test\Isulation_resistance\3.txt')
        IR_T = np.zeros((num,5))
        name_code = []
        for p in range(0,num * 4):
            name_code.append(f'A{p}')
        for i in range(0,num):

            print(name_test[i])
            IR_T_15 = resis[i * 3]
            IR_T_15 = np.round(float(IR_T_15),3)
            IR_T_60 = resis[(i * 3) + 1]
            IR_T_60 = np.round(float(IR_T_60),3)
            IR_T_10 = resis[(i * 3) + 2]
            IR_T_10 = np.round(float(IR_T_10),3)
            # compute resistance
            IR_T[i][2] = IR_T_10 * K_T
            IR_T[i][0] = IR_T_15 * K_T
            IR_T[i][1] = IR_T_60 * K_T
            name_code[0 + (i*4)] = tkinter.Label(root, text= name_test[i])
            canvas.create_window(115 + (100 * i), 670, window=name_code[0 + (i*4)])
            name_code[1 + (i*4)] = tkinter.Label(root, text=f'R 15s : {round(IR_T[i][0],5)}')
            canvas.create_window(115 + (100 * i), 720, window=name_code[1 + (i*4)])
            name_code[2 + (i*4)] = tkinter.Label(root, text=f'R 60s : {round(IR_T[i][1],5)}')
            canvas.create_window(115 + (100 * i), 770, window=name_code[2 + (i*4)])
            name_code[3 + (i*4)] = tkinter.Label(root, text=f'R 10min : {round(IR_T[i][2],5)}')
            canvas.create_window(115 + (100 * i), 820, window=name_code[3 + (i*4)])

            # past resistance
            if (abs(IR_T[i][2] - IR_T_past[i][2]) <= 0.02 * IR_T_past[i][2]) and\
                (abs(IR_T[i][0] - IR_T_past[i][0]) <= 0.02 * IR_T_past[i][0]) and \
                    (abs(IR_T[i][1] - IR_T_past[i][1]) <= 0.02 * IR_T_past[i][1]):
                ss = 'Noload current test : OK'
            #@@ else:
            #     print('winding insulation resistance (comparing with past) = Check')

            # factory resistance
            IR = resis_factory[i * 2]
            IR_factory[i][0] = np.round(float(IR), 3)
            IR = resis_factory[(i * 2) + 1]
            IR_factory[i][1] = np.round(float(IR), 3)
            # IR = resis_factory[(i * 3) + 2]
            # IR_factory[i][2] = np.round(float(IR), 3)

            # if (abs(IR_T[i][2] - IR_factory[i][2]) < 0.02 * IR_factory[i][2]) and\
            #     (abs(IR_T[i][0] - IR_factory[i][0]) < 0.02 * IR_factory[i][0]) and \
            #         (abs(IR_T[i][1] - IR_factory[i][1]) < 0.02 * IR_factory[i][1]):
            #     ss = 'Noload current test : OK'
            # else:
            #     print('winding insulation resistance (comparing with factory) = Check')
            # # polarization

            if (abs(IR_T[i][0] - IR_factory[i][0]) > 0.02 * IR_factory[i][0]):
                print('winding insulation resistance (comparing with factory 15s) = Check')
                D[0][i].config(bg='red')
            if (abs(IR_T[i][1] - IR_factory[i][1]) > 0.02 * IR_factory[i][1]):
                print('winding insulation resistance (comparing with factory 60s) = Check')
                D[1][i].config(bg='red')
            # polarization

            IR_T[i][4] = IR_T[i][2] / IR_T[i][1]
            print('R600/R60 = ', IR_T[i][4])
            IR_T[i][3] = IR_T[i][1] / IR_T[i][0]
            print('R60/R15 = ', IR_T[i][3])

            if IR_T[i][4] < 1: print('winding (600/60) : Dangerous')
            if 1 <= IR_T[i][4] <= 1.1: print('winding (600/60) :Weak')
            if 1.1 < IR_T[i][4] <= 1.25: print('winding (600/60) :Suspicious')
            # if 1.25 < IR_T[i][4] <= 2: print('winding (600/60) :Acceptable')
            # if IR_T[i][4] > 2: print('winding (600/60) :Good')

            # if IR_T[i][3] >= 1.3: print('winding (60/15) :Good')
            if IR_T[i][3] < 1.3: print('winding (60/15) :Check')

    if type_insulation == '1':
        IR_T_core_15 = resis[0]
        IR_T_core_15 = np.round(float(IR_T_core_15), 3)
        IR_T_core_60 = resis[1]
        IR_T_core_60 = np.round(float(IR_T_core_60), 3)
        IR_T_core_15 = IR_T_core_15 * K_T
        IR_T_core_60 = IR_T_core_60 * K_T
        IR_T = IR_T_core_60 / IR_T_core_15
        # IR_20_core = IR_T * K_T
        print('R60/R15 = ', IR_T)
        name_core = tkinter.Label(root, text=f'R 15s : {round(IR_T_core_15, 5)}')
        canvas.create_window(115, 520, window=name_core)
        name_core = tkinter.Label(root, text=f'R 60s : {round(IR_T_core_60, 5)}')
        canvas.create_window(115, 570, window=name_core)

        # factory resistance
        IR_factory = np.zeros(3)

        IR = resis_factory[0]
        IR_factory[0] = np.round(float(IR), 3)
        IR = resis_factory[1]
        IR_factory[1] = np.round(float(IR), 3)

        if (abs(IR_T_core_60 - IR_factory[1]) > 0.02 * IR_factory[1]):
            D[1][0].config(bg='red')
            print('winding insulation resistance (comparing with factory 60s) = Check')
        if (abs(IR_T_core_15 - IR_factory[0]) > 0.02 * IR_factory[0]):
            D[0][0].config(bg='red')
            print('winding insulation resistance (comparing with factory 15s) = Check')
        # core insulation resistance
        # if IR_T_core_15 > 100: print('Core R15s : Good')
        if 10 <= IR_T_core_15 <= 100:
            D[0][0].config(bg='red')
            print('Core R15s : Point of demolition')
        if IR_T_core_15 < 10:
            D[0][0].config(bg='red')
            print('Core R15s : Check')

        # if IR_T_core_60 > 100: print('Core R60s : Good')
        if 10 <= IR_T_core_60 <= 100:
            D[1][0].config(bg='red')
            print('Core R60s : Point of demolition')
        if IR_T_core_60 < 10:
            D[1][0].config(bg='red')
            print('Core R60s : Check')


def noload_current_test_code(type_of_transformer,lower_10mA,Total_tap,current_val,D):
    # noload current test
    print('\n* Noload current test *')

    # type_of_transformer = input(' 1.Three phase Transformer \n 2.Transformer bank \n pick type of Transformer =')

    def max_min(I):

        list_I = [I[0], I[1], I[2]]
        a_min = min(list_I)
        a_max = max(list_I)

        p_a_min = list_I.index(a_min)
        p_a_max = list_I.index(a_max)

        for i in range(0, 3):
            if i != p_a_max and i != p_a_min: a_mid = list_I[i]

        return a_max, a_mid, a_min

    # Three 3ph Transformer

    if type_of_transformer == 'Three phase Transformer':
        # Total_tap = input('number of total tap:')
        # lower_10mA = input('1.Yes 2.No\n Current lower than 10mA:')
        past_I_Three = np.loadtxt(r'C:\data_test\Noload_current\5.txt')
        I_Three = np.zeros((int(Total_tap), 3))
        I_Three = current_val
        for i in range(0, int(Total_tap)):

            if (abs(I_Three[i][0] - past_I_Three[i][0]) <= 0.1 *
                past_I_Three[i][0]) \
                    and (abs(I_Three[i][1] - past_I_Three[i][1]) <= 0.1 *
                         past_I_Three[i][1]) \
                    and (abs(I_Three[i][2] - past_I_Three[i][2]) <= 0.1 *
                         past_I_Three[i][2]):
                ss = 'Noload current test : OK'

            #@@ else:
            #     print(f"compare with past value tap{i+1}: check")

            if lower_10mA == 'No' or lower_10mA == 'Yes':
                if (abs(I_Three[i][0] - I_Three[i][2]) > 0.1 * I_Three[i][2]):
                    D[0][i].config(bg = 'red')
                    print(f'Three columns Transformer tap{i + 1} = ph-ph fault (10% and 30%)')
                if (abs(I_Three[i][0] - I_Three[i][1]) > 0.3 * I_Three[i][0]):
                    D[1][i].config(bg='red')
                    print(f'Three columns Transformer tap{i + 1} = ph-ph fault (10% and 30%)')
                if (abs(I_Three[i][2] - I_Three[i][1]) > 0.3 * I_Three[i][2]):
                    D[2][i].config(bg='red')
                    print(f'Three columns Transformer tap{i+1} = ph-ph fault (10% and 30%)')

            # max mid min
            a_max, a_mid, a_min = max_min(I_Three[i])

            if a_mid != a_max:
                if 0.85 * a_max >= a_min >= 0.75 * a_max and 0.85 * a_mid >= a_min >= 0.75 * a_mid:
                    ss = 'Noload current test : OK'
                else:
                    D[0][i].config(bg='red')
                    D[1][i].config(bg='red')
                    D[2][i].config(bg='red')
                    print(f'Noload current test tap{i+1}: (min-max)Error')

                if a_max < 50:
                    if abs(a_mid - a_max) < (0.1 * a_max):
                        ss = 'Noload current test : OK'
                    else:
                        D[0][i].config(bg='red')
                        D[1][i].config(bg='red')
                        D[2][i].config(bg='red')
                        print(f'Noload current test (< 0.1 max) tap{i+1} : (min-max)Error')

        # Plot
        if lower_10mA == 'Yes' or lower_10mA == 'No':
            try:

                for i in range(0, int(Total_tap)):
                    slope1 = abs(I_Three[0][0] - I_Three[1][0])
                    slope2 = abs(I_Three[0][1] - I_Three[1][1])
                    slope3 = abs(I_Three[0][2] - I_Three[1][2])

                    if I_Three[i][0] < I_Three[i + 1][0] or \
                            1.05 * slope1 >= abs(I_Three[i][0] - I_Three[i + 1][0]) >= 0.95 * slope1:
                        ss = 'Noload current test : OK'
                    else:
                        print('no current test phaseA tap ', i+2, ': curve fault')
                        no_current_test = 'error'

                    try:
                        if I_Three[i][1] < I_Three[i + 1][1] or \
                                1.05 * slope2 >= abs(I_Three[i][1] - I_Three[i + 1][1]) >= 0.95 * slope2:
                            ss = 'Noload current test : OK'
                        else:
                            print('no current test phaseB tap ', i+2, ': curve fault')
                            no_current_test = 'error'
                    except:
                        pass

                    try:
                        if I_Three[i][2] < I_Three[i + 1][2] or \
                                1.05 * slope3 >= abs(I_Three[i][2] - I_Three[i + 1][2]) >= 0.95 * slope3:
                            ss = 'Noload current test : OK'
                        else:
                            print('no current test phaseC tap ', i+2, ': curve fault')
                            no_current_test = 'error'
                    except:
                        pass
            except:
                pass

    # Transformer bank
    if type_of_transformer == 'Transformer bank':
        # type_trans_bank = input('1.3ph 2.1ph \nPick up transformer type:')
        type_trans_bank = '1'
        num_trans = 3
        if type_trans_bank == '1':
            # Total_tap = input('number of total tap:')
            # lower_10mA = input('1.Yes 2.No\n Current lower than 10mA:')
            # num_trans = input('number of transformer:')
            past_I_Three = np.zeros((int(Total_tap), 3 * int(num_trans)))
            I_Three = np.zeros((int(Total_tap), 3 * int(num_trans)))
            I_spare = np.zeros((int(Total_tap), 3))
            # current = np.zeros(3)
            I_Three = current_val
            for i in range(0, int(Total_tap)):

                for k in range(0, int(num_trans)):

                    for p in range(0,3):
                        I_spare[i][p] = I_Three[i][p + (3 * k)]

                    # max mid min
                    a_max, a_mid, a_min = max_min(I_spare[i])

                    if a_mid != a_max:
                        if 0.85 * a_max >= a_min >= 0.75 * a_max and 0.85 * a_mid >= a_min >= 0.75 * a_mid:
                            ss = 'Noload current test : OK'
                        else:
                            print(f'Noload current test transformer{k+1} tap{i+1}: Error')

                        if a_max < 0.05:
                            if abs(a_mid - a_max) < (0.1 * a_max):
                                ss = 'Noload current test : OK'
                            else:
                                print(f'Noload current test transformer{k+1} tap{i+1}: Error')

                # max mid min  / same phases
                a_max, a_mid, a_min = max_min(I_spare[i])

                if a_mid != a_max:

                    if a_max > 50:
                        for r in range(0, int(num_trans)):
                            for o in range(1, int(num_trans)):

                                if (3 * r) != (3 * o):
                                    if abs(I_Three[i][0 + 3 * r] - I_Three[i][0 + 3 * o]) \
                                            < (0.05 * I_Three[i][0 + 3 * r]):
                                        ss = 'Noload current test : OK'
                                    else:
                                        print(f'Noload current test transformer{r+1} tap{i+1}: Error')

                                    if abs(I_Three[i][1 + 3 * r] - I_Three[i][1 + 3 * o]) \
                                            < (0.05 * I_Three[i][1 + 3 * r]):
                                        ss = 'Noload current test : OK'
                                    else:
                                        print(f'Noload current test transformer{r+1} tap{i+1}: Error')

                                    if abs(I_Three[i][2 + 3 * r] - I_Three[i][2 + 3 * o]) \
                                            < (0.05 * I_Three[i][0 + 3 * r]):
                                        ss = 'Noload current test : OK'
                                    else:
                                        print(f'Noload current test transformer{r+1} tap{i+1}: Error')

    return I_Three


def Flux_test_code(out_flue, sum, diff,table):
    # Flux test
    name_tap = ['Tap : 1','Tap : 10','Tap : 19']
    type_winding = ['HV','LV']
    for i in range(0,3):
      print(name_tap[i])
      for s in range(0,1):
        print(type_winding[s])

        # 'Side winding(first)':
        Input_voltage = out_flue[(i * 3)][(s * 3)]
        Input_voltage = float (Input_voltage)
        side_flux2 = out_flue[(i * 3)][2 + (s * 3)]
        side_flux2 = float(side_flux2)
        middle_flux1 = out_flue[(i * 3)][1 + (s * 3)]
        middle_flux1 = float(middle_flux1)
        sum_fluxs = side_flux2 + middle_flux1
        D = round((abs(Input_voltage - sum_fluxs)/Input_voltage)*100,3)
        if s == 0:
            diff[(i * 3)].delete(0,tk.END)
            diff[(i * 3)].insert(0,D)
            sum[(i * 3)].delete(0,tk.END)
            sum[(i*3)].insert(0,round(sum_fluxs,3))
        # print(Input_voltage,side_flux2,middle_flux1)

        # if middle_flux1 > side_flux2 and sum_fluxs == Input_voltage:
        if middle_flux1 > side_flux2:
            ss = 'Noload current test : OK'
        else:
            table[1 + (s * 3)][(i * 3)].config(bg='red')
            table[2 + (s * 3)][(i * 3)].config(bg='red')
            print('Flux test Side winding(first) : Error')

        # 'Middle winding':
        Input_voltage = out_flue[(i * 3) + 1][1 + (s * 3)]
        Input_voltage = float(Input_voltage)
        side_flux1 = out_flue[(i * 3) + 1][0 + (s * 3)]
        side_flux1 = float(side_flux1)
        side_flux2 = out_flue[(i * 3) + 1][2 + (s * 3)]
        side_flux2 = float(side_flux2)
        sum_fluxs = side_flux1 + side_flux2
        D = round((abs(Input_voltage - sum_fluxs)/Input_voltage)*100,3)
        if s == 0:
            diff[(i*3) + 1].delete(0,tk.END)
            diff[(i * 3) + 1].insert(0,D)
            sum[(i*3) + 1].delete(0, tk.END)
            sum[(i*3) + 1].insert(0, round(sum_fluxs,3))
        # print(Input_voltage, side_flux1, side_flux2)
        # if side_flux1 == side_flux2 and sum_fluxs == Input_voltage:
        if abs(side_flux1 - side_flux2) <= 0.05*(Input_voltage/2):
            ss = 'Noload current test : OK'
        else:
            table[0 + (s * 3)][(i * 3) + 1].config(bg='red')
            table[2 + (s * 3)][(i * 3) + 1].config(bg='red')
            print('Flux test Middle winding : Error')

        #'Side winding(second)':
        Input_voltage = out_flue[(i * 3) + 2][2 + (s * 3)]
        Input_voltage = float(Input_voltage)
        side_flux1 = out_flue[(i * 3) + 2][0 + (s * 3)]
        side_flux1 = float(side_flux1)
        middle_flux1 = out_flue[(i * 3) + 2][1 + (s * 3)]
        middle_flux1 = float(middle_flux1)
        sum_fluxs = side_flux1 + middle_flux1
        D = round((abs(Input_voltage - sum_fluxs)/Input_voltage)*100,3)
        if s == 0:
            diff[(i*3) + 2].delete(0,tk.END)
            diff[(i * 3) + 2].insert(0,D)
            sum[(i*3) + 2].delete(0, tk.END)
            sum[(i*3) + 2].insert(0, round(sum_fluxs,3))
        # print(Input_voltage, side_flux1, middle_flux1)
        # if middle_flux1 > side_flux1 and sum_fluxs == Input_voltage:
        if middle_flux1 > side_flux1:
            ss = 'Noload current test Side winding(second) : OK'
        else:
            table[1 + (s * 3)][(i * 3) + 2].config(bg='red')
            table[0 + (s * 3)][(i * 3) + 2].config(bg='red')
            print('Flux test Side winding(second) : Error')


def voltage_rate_test_code(number_winding,num_tap,Rm_factory1, Rm_factory2,Rm_ph1, Rm_ph2, D):

    def check_rate_fun(number_winding, num_tap, Rm_factory1, Rm_factory2, Rm_ph1, Rm_ph2):
        for i in range(0, int(num_tap)):
            name_tap = i + 1
            if abs(Rm_factory1[i][0] - Rm_ph1[i][0]) > (0.005 * Rm_factory1[i][0]):
                print('Rate test tap ', name_tap,' ph U', ': Check')
                D[0][i].config(bg = 'red')

            if abs(Rm_factory1[i][1] - Rm_ph1[i][1]) > (0.005 * Rm_factory1[i][1]):
                print('Rate test tap ', name_tap, ' ph V', ': Check')
                D[1][i].config(bg='red')

            if abs(Rm_factory1[i][2] - Rm_ph1[i][2]) > (0.005 * Rm_factory1[i][2]):
                print('Rate test tap ', name_tap, ' ph W', ': Check')
                D[2][i].config(bg='red')
            if number_winding == 3:
                if abs(Rm_factory2[i][0] - Rm_ph2[i][0]) > (0.005 * Rm_factory2[i][0]):
                    print('Rate test tap ', name_tap, ' ph U',' Table 2' ,': Check')
                    D[3][i].config(bg='red')

                if abs(Rm_factory2[i][1] - Rm_ph2[i][1]) > (0.005 * Rm_factory2[i][1]):
                    print('Rate test tap ', name_tap, ' ph V',' Table 2' ,': Check')
                    D[4][i].config(bg='red')

                if abs(Rm_factory2[i][2] - Rm_ph2[i][2]) > (0.005 * Rm_factory2[i][2]):
                    print('Rate test tap ', name_tap, ' ph W',' Table 2' ,': Check')
                    D[5][i].config(bg='red')

    check_rate_fun(number_winding,num_tap,Rm_factory1, Rm_factory2,Rm_ph1, Rm_ph2)
    #/////////////////////////////////////////////

    # plot
    # for i in range(0, int(num_tap)):
    #
    #     slope1 = abs(rate_matrix[0][0] - rate_factory[0][0])
    #     slope2 = abs(rate_matrix[0][1] - rate_factory[0][1])
    #     slope3 = abs(rate_matrix[0][2] - rate_factory[0][2])
    #
    #     if 1.05 * slope1 >= abs(rate_matrix[i][0] - rate_factory[i][0]) <= 0.95 * slope1:
    #         ss = 'Noload current test : OK'
    #     else:
    #         print('Rate test tap phaseA tap ', i+1, ': Check')
    #         answer_DC_resistance_test = 'error'
    #
    #     if 1.05 * slope1 >= abs(rate_matrix[i][1] - rate_factory[i][1]) <= 0.95 * slope2:
    #         ss = 'Noload current test : OK'
    #     else:
    #         print('Rate test tap phaseB tap ', i+1, ': Check')
    #
    #     if 1.05 * slope1 >= abs(rate_matrix[i][2] - rate_factory[i][2]) <= 0.95 * slope3:
    #         ss = 'Noload current test : OK'
    #     else:
    #         print('Rate test tap phaseC tap ', i+1, ': Check')


def Gas_Chromatography_code(type_gas, gas):
    # Gas Chromatography

    if type_gas == 'Duval triangle method':
        # Duval triangle method
        CH4 = gas[0]
        C2H4 = gas[1]
        C2H2 = gas[2]

        C2H2_per = (100 * C2H2) / (C2H2 + C2H4 + CH4)
        C2H4_per = (100 * C2H4) / (C2H2 + C2H4 + CH4)
        CH4_per = (100 * CH4) / (C2H2 + C2H4 + CH4)

        if 0 <= C2H4_per <= 23 and 13 <= C2H2_per <= 100: print('Duval triangle method : D1')

        if (23 <= C2H4_per <= 71 and 29 <= C2H2_per <= 77) or (23 <= C2H4_per <= 40 and 13 <= C2H2_per <= 29):
            print('Duval triangle method : D2')

        if (40 <= C2H4_per <= 50 and 4 <= C2H2_per <= 29) or (0 <= C2H4_per <= 40 and 4 <= C2H2_per <= 13) or (
                50 <= C2H4_per <= 85 and 15 <= C2H2_per <= 29): print('Duval triangle method : DT')

        if 50 <= C2H4_per <= 100 and 0 <= C2H2_per <= 15: print('Duval triangle method : T3')

        if 20 <= C2H4_per <= 50 and 0 <= C2H2_per <= 4: print('Duval triangle method : T2')

        if (2 <= C2H4_per <= 20 and 0 <= C2H2_per <= 4) or (2 <= CH4_per <= 13 and 0 <= C2H2_per <= 4):
            print('Duval triangle method : T1')

        if 98 <= CH4_per <= 100 and 0 <= C2H4_per <= 2: print('Duval triangle method : PD')

    if type_gas == 'Rogers ratio method':
        #  Rogers ratio method
        CH4 = gas[0]
        C2H4 = gas[1]
        C2H2 = gas[2]
        H2 = gas[3]
        C2H6 = gas[4]

        rate1 = C2H2 / C2H4
        rate2 = CH4 / H2
        rate3 = C2H4 / C2H6

        if rate1 < 0.1 and 0.1 < rate2 < 1 and rate3 < 1: print('Rogers ratio method : Unit normal')

        if rate1 < 0.1 and rate2 < 0.1 and rate3 < 0.1: print('Rogers ratio method : Low-energy density arcing_PD')

        if 0.1 <= rate1 <= 3 and 0.1 <= rate2 <= 1 and rate3 > 3: print(
            'Rogers ratio method : Arcing_ high-energy discharge')

        if rate1 < 0.1 and 0.1 < rate2 < 1 and 1 <= rate3 <= 3: print('Rogers ratio method : Low temperature thermal')

        if rate1 < 0.1 and rate2 > 1 and 1 <= rate3 <= 3: print('Rogers ratio method : Thermina < 700 C')

        if rate1 < 0.1 and rate2 > 1 and rate3 > 3:
            print('Rogers ratio method : Thermina > 700 C')

        else:
            print('Rogers ratio method : no find')

    if type_gas == 'Doernenburg ratio method':
        #  Doernenburg ratio method

        CH4_oil = gas[0]
        C2H4_oil = gas[1]
        C2H2_oil = gas[2]
        H2_oil = gas[3]
        C2H6_oil = gas[4]

        CO_gas = gas[5]
        CH4_gas = gas[6]
        C2H4_gas = gas[7]
        C2H2_gas = gas[8]
        H2_gas = gas[9]
        C2H6_gas = gas[10]

        rate1_Dor_oil = CH4_oil / H2_oil
        rate2_Dor_oil = C2H2_oil / C2H4_oil
        rate3_Dor_oil = C2H2_oil / CH4_oil
        rate4_Dor_oil = C2H6_oil / C2H2_oil

        rate1_Dor_gas = CH4_gas / H2_gas
        rate2_Dor_gas = C2H2_gas / C2H4_gas
        rate3_Dor_gas = C2H2_gas / CH4_gas
        rate4_Dor_gas = C2H6_gas / C2H2_gas

        if (H2_gas > 200 or CH4_gas > 240 or C2H2_gas > 2 or C2H4_gas > 100) and (CO_gas > 350 or C2H6_gas > 65):

            if rate1_Dor_oil > 1 and rate1_Dor_gas > 1 and rate2_Dor_oil < 0.75 \
                    and rate2_Dor_gas < 1 and rate3_Dor_oil < 0.3 and rate3_Dor_gas < 0.1 \
                    and rate4_Dor_oil > 0.4 and rate4_Dor_gas > 0.2: print('Thermal decomposition')

            if rate1_Dor_oil < 0.1 and rate1_Dor_gas < 0.01 and rate3_Dor_oil < 0.3 and rate3_Dor_gas < 0.1 \
                    and rate4_Dor_oil > 0.4 and rate4_Dor_gas > 0.2: print('Thermal decomposition')

            if 0.1 < rate1_Dor_oil < 1 and 0.01 < rate1_Dor_gas < 0.1 and rate2_Dor_oil > 0.75 \
                    and rate2_Dor_gas > 1 and rate3_Dor_oil > 0.3 and rate3_Dor_gas > 0.1 \
                    and rate4_Dor_oil < 0.4 and rate4_Dor_gas < 0.2: print('Thermal decomposition')

        else:
            print('Doernenburg ratio method: No work')


def Bushing_tan_delta_test_code(type, temp_delta_v, C, Year_number_v, tan_delta_v ,var8, D):
    # Bushing tan delta test

    if type == 'RIP':
        type_Bushing = '1'
    if type == 'OIP':
        type_Bushing = '2'
    if type == 'RBP':
        type_Bushing = '3'
    # if type == 'RIS':
    #     type_Bushing = '4'

    def interpolation(temp_delta, type_Bushing):
        if type_Bushing == '1':
            matrix_K_T_delta = np.zeros(100)
            matrix_K_T_delta[0] = 0.912
            matrix_K_T_delta[10] = 0.97
            matrix_K_T_delta[20] = 1
            matrix_K_T_delta[30] = 1.10
            matrix_K_T_delta[40] = 1
            matrix_K_T_delta[50] = 0.97
            matrix_K_T_delta[60] = 0.92
            matrix_K_T_delta[70] = 0.85
            matrix_K_T_delta[80] = 0.76
            matrix_K_T_delta[90] = 0.65

        if type_Bushing == '2':
            matrix_K_T_delta = np.zeros(100)
            matrix_K_T_delta[0] = 0.87
            matrix_K_T_delta[10] = 0.94
            matrix_K_T_delta[20] = 1
            matrix_K_T_delta[30] = 1.04
            matrix_K_T_delta[40] = 1.06
            matrix_K_T_delta[50] = 1.05
            matrix_K_T_delta[60] = 1.02
            matrix_K_T_delta[70] = 0.97
            matrix_K_T_delta[80] = 0.90
            matrix_K_T_delta[90] = 0.83

        if type_Bushing == '3':
            matrix_K_T_delta = np.zeros(100)
            matrix_K_T_delta[0] = 0.62
            matrix_K_T_delta[10] = 0.8
            matrix_K_T_delta[20] = 1
            matrix_K_T_delta[30] = 1.18
            matrix_K_T_delta[40] = 1.25
            matrix_K_T_delta[50] = 1.16
            matrix_K_T_delta[60] = 0.97
            matrix_K_T_delta[70] = 0.76
            matrix_K_T_delta[80] = 0.60
            matrix_K_T_delta[90] = 0.46

        if type_Bushing == '4':
            matrix_K_T_delta = np.zeros(100)
            matrix_K_T_delta[0] = 0.66
            matrix_K_T_delta[10] = 0.83
            matrix_K_T_delta[20] = 1
            matrix_K_T_delta[30] = 1.25
            matrix_K_T_delta[40] = 1.39
            matrix_K_T_delta[50] = 1.47
            matrix_K_T_delta[60] = 1.43
            matrix_K_T_delta[70] = 1.25
            matrix_K_T_delta[80] = 1.04
            matrix_K_T_delta[90] = 0.86

        remaining_5 = temp_delta % 10
        if remaining_5 == 0:
            K_T_delta = matrix_K_T_delta[int(temp_delta)]
        else:
            minimum = temp_delta - remaining_5
            maximum = 10 - remaining_5 + temp_delta

            F_minimum = matrix_K_T_delta[int(minimum)]
            F_maximum = matrix_K_T_delta[int(maximum)]

            K_T_delta = F_minimum * ((maximum - temp_delta) / (maximum - minimum)) + \
                        F_maximum * ((temp_delta - minimum) / (maximum - minimum))
        return K_T_delta

    def threshold_tan_delta(num_year,type_Bushing):

        if type_Bushing =='1' or type_Bushing =='2':
            if num_year == '1':
                threshold = 0.0005

            if num_year == '2':
                threshold = 0.0007

            if num_year == '3':
                threshold = 0.0009

            if num_year == '4':
                threshold = 0.0011

        if type_Bushing == '3':
            if num_year == '1':
                threshold = 0.0009

            if num_year == '2':
                threshold = 0.0015

            if num_year == '3':
                threshold = 0.0021

            if num_year == '4':
                threshold = 0.0027

        return threshold

    def rub_bushing(C, tan_delta_v, temp_delta_v, Year_number_v, type_Bushing, infor, k, var8):
        tan_delta_20_factory = C
        tan_delta = tan_delta_v
        temp_delta = temp_delta_v
        K_T_delta = interpolation(temp_delta, type_Bushing)
        tan_delta_20 = tan_delta * K_T_delta
        var8[k].delete(0, tk.END)
        var8[k].insert(0, tan_delta_20)
        print(infor)
        # compare with past value
        # num_year = Year_number_v
        # thre_tan_delta = threshold_tan_delta(num_year,type_Bushing)
        past_tan_delta_20 = np.zeros(10)


        # if abs(tan_delta_20 - past_tan_delta_20[0]) < thre_tan_delta:
        #     print('compare with past value = Ok')
        #
        # if thre_tan_delta <= abs(tan_delta_20 - past_tan_delta_20[0]) < 1.5 * thre_tan_delta:
        #     print('compare with past value:')
        #     print('در صورت تکرار در دو دوره متوالی، دوره زمانی آزمون'
        #           ' ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد.')
        #
        # if 1.5 * thre_tan_delta <= abs(tan_delta_20 - past_tan_delta_20[0]) < 2 * thre_tan_delta:
        #     print('compare with past value:')
        #     print('دوره زمانی تکرار آزمون ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد')
        #
        # if 2 * thre_tan_delta <= abs(tan_delta_20 - past_tan_delta_20[0]) < 2.5 * thre_tan_delta:
        #     print('compare with past value:')
        #     print('دوره زمانی تکرار آزمون ضریب تلفات عایقی به یک سوم تا نصف دوره زمانی متداول تغییر یابد. ضمنا '
        #           'در صورت نیاز سرویس شود')
        #
        # if 2.5 * thre_tan_delta <= abs(tan_delta_20 - past_tan_delta_20[0]):
        #     print('compare with past value:')
        #     print('نیازمند فوری به اقدام اصلاحی (بررسی تکمیلی و در صورت نیاز تعویض بوشینگ)')

        # RIP OIP
        # if type_Bushing == '1' or type_Bushing == '2':
        #     if 0.5 <= tan_delta_20 < 0.7:
        #         print('در صورت تکرار در دو دوره متوالی، دوره زمانی آزمون'
        #               ' ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد.')
        #
        #     if 0.7 <= tan_delta_20 < 0.85:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد')
        #
        #     if 0.85 <= tan_delta_20 <= 0.1:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی به یک سوم تا نصف دوره زمانی متداول تغییر یابد. ضمنا '
        #               'در صورت نیاز سرویس شود')
        #
        #     if tan_delta_20 > 0.1:
        #         print('نیازمند فوری به اقدام اصلاحی (بررسی تکمیلی و در صورت نیاز تعویض بوشینگ)')
        #
        # # RBP
        # if type_Bushing == '3':
        #     if 0.8 <= tan_delta_20 < 1.4:
        #         print('در صورت تکرار در دو دوره متوالی، دوره زمانی آزمون'
        #               ' ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد.')
        #
        #     if 1.4 <= tan_delta_20 < 1.7:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد')
        #
        #     if 1.7 <= tan_delta_20 <= 2:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی به یک سوم تا نصف دوره زمانی متداول تغییر یابد. ضمنا '
        #               'در صورت نیاز سرویس شود')
        #
        #     if tan_delta_20 > 2:
        #         print('نیازمند فوری به اقدام اصلاحی (بررسی تکمیلی و در صورت نیاز تعویض بوشینگ)')

        # compare with factory
        # if abs(tan_delta_20_factory - tan_delta_20) < 0.05 * tan_delta_20_factory:
        #     print('تغییرات نسبت به مقدار مرجع : شرایط عادی')

        # if tan_delta_20_factory * 0.05 <= abs(
        #         tan_delta_20_factory - tan_delta_20) <= 0.1 * tan_delta_20_factory:
        #     print('تغییرات نسبت به مقدار مرجع :  بررسی علت موضوع')
        #
        # if abs(tan_delta_20_factory - tan_delta_20) > tan_delta_20_factory * 0.1:
        #     print('تغییرات نسبت به مقدار مرجع : عدم برقراری ترانسفورماتور و بررسی دقیق موضوع')

        # good value

        if type_Bushing == '1':
            if tan_delta_20 <= 0.7:
                h = ''
            else:
                print('Bushing tan delta test = value Error')
                D[0][k].config(bg='red')

        if type_Bushing == '2':
            if tan_delta_20 <= 0.7:
                h = ''
            else:
                print('Bushing tan delta test = value Error')
                D[0][k].config(bg='red')

        if type_Bushing == '3':
            if tan_delta_20 <= 1.5:
                h = ''
            else:
                print('Bushing tan delta test = value Error')
                D[0][k].config(bg='red')

    var1 = ['1U', '1U', '1U', '1V', '1V', '1V', '1W', '1W', '1W', '1N', '1N', '1N']
    var3 = ['C1', 'C1', 'C2', 'C1', 'C1', 'C2', 'C1', 'C1', 'C2', 'C1', 'C1', 'C2']
    var4 = ['UST', 'UST', 'GST-g', 'UST', 'UST', 'GST-g', 'UST', 'UST', 'GST-g', 'UST', 'UST', 'GST-g']
    var5 = [2, 10, 0.5, 2, 10, 0.5, 2, 10, 0.5, 2, 10, 0.5]
    for k in range(0,12):
        infor = f'ph={var1[k]}'+ '   ' + f'capacitor={var3[k]}' + '   ' + f'test ID={var4[k]}'+ '   ' + f'voltage(kV)={var5[k]}'
        rub_bushing(float(C[k]), float(tan_delta_v[k]), int(temp_delta_v), Year_number_v, type_Bushing, infor, k, var8)


def tan_delta_test_code(type, temperature, Factor_value_2, Factor_value_10, Year_number, output_value, value_table, var7, D):
    # tan delta test
    if type == 'Two winding':
        type_of_trans = '1'
    if type == 'Three winding':
        type_of_trans = '2'

    def interpolation(temp_delta):
        matrix_K_T_delta = np.zeros(80)
        matrix_K_T_delta[10] = 1.25
        matrix_K_T_delta[15] = 1.11
        matrix_K_T_delta[20] = 1
        matrix_K_T_delta[25] = 0.89
        matrix_K_T_delta[30] = 0.8
        matrix_K_T_delta[35] = 0.71
        matrix_K_T_delta[40] = 0.64
        matrix_K_T_delta[45] = 0.57
        matrix_K_T_delta[50] = 0.51
        matrix_K_T_delta[55] = 0.46
        matrix_K_T_delta[60] = 0.41
        matrix_K_T_delta[65] = 0.37
        matrix_K_T_delta[70] = 0.33

        remaining_5 = temp_delta % 5
        if remaining_5 == 0:
            K_T_delta = matrix_K_T_delta[int(temp_delta)]
        else:
            minimum = temp_delta - remaining_5
            maximum = 5 - remaining_5 + temp_delta

            F_minimum = matrix_K_T_delta[int(minimum)]
            F_maximum = matrix_K_T_delta[int(maximum)]

            K_T_delta = F_minimum * ((maximum - temp_delta) / (maximum - minimum)) + \
                        F_maximum * ((temp_delta - minimum) / (maximum - minimum))
        return K_T_delta

    def voltage_2kv(tan_delta_2kv, K_T_delta, name_type_of_tan_delta, Factor_value_2, i):
        tan_delta_20_2kv_factory = Factor_value_2
        tan_delta_20_2kv_factory = float(tan_delta_20_2kv_factory)

        tan_delta_20_2kv = tan_delta_2kv * K_T_delta

        if tan_delta_20_2kv > 0.5:
            D[0][(i * 2)].config(bg='red')
            print('Error : value over 0.5')

        # if abs(tan_delta_20_2kv_factory - tan_delta_20_2kv) < 0.05 * tan_delta_20_2kv_factory:
        #     print('تغییرات نسبت به مقدار مرجع : شرایط عادی')
        #
        # if tan_delta_20_2kv_factory * 0.05 <= abs(
        #         tan_delta_20_2kv_factory - tan_delta_20_2kv) <= 0.1 * tan_delta_20_2kv_factory:
        #     print('تغییرات نسبت به مقدار مرجع :  بررسی علت موضوع')
        #
        # if abs(tan_delta_20_2kv_factory - tan_delta_20_2kv) > tan_delta_20_2kv_factory * 0.1:
        #     print('تغییرات نسبت به مقدار مرجع : عدم برقراری ترانسفورماتور و بررسی دقیق موضوع')
        #
        # if tan_delta_20_2kv > 0.01:
        #     print('tan delta test (', name_type_of_tan_delta, ')', ' : Unacceptable')
        #
        # if tan_delta_20_2kv <= 5e-3 and tan_delta_20_2kv >= 35e-4:
        #     print('tan delta test (', name_type_of_tan_delta, ')', ' : OK')

        return tan_delta_20_2kv

    def voltage_10kv(tan_delta_10kv, K_T_delta, name_type_of_tan_delta, Factor_value_10, i):

        tan_delta_20_10kv_factory = Factor_value_10
        tan_delta_20_10kv_factory = float(tan_delta_20_10kv_factory)

        tan_delta_20_10kv = tan_delta_10kv * K_T_delta
        if tan_delta_20_10kv > 0.5:
            D[0][(i * 2) + 1].config(bg='red')
            print('Error : value over 0.5')
        # if abs(tan_delta_20_10kv_factory - tan_delta_20_10kv) < 0.05 * tan_delta_20_10kv_factory:
        #     print('تغییرات نسبت به مقدار مرجع : شرایط عادی')
        #
        # if tan_delta_20_10kv_factory * 0.05 <= abs(
        #         tan_delta_20_10kv_factory - tan_delta_20_10kv) <= 0.1 * tan_delta_20_10kv_factory:
        #     print('تغییرات نسبت به مقدار مرجع :  بررسی علت موضوع')
        #
        # if abs(tan_delta_20_10kv_factory - tan_delta_20_10kv) > 0.1 * tan_delta_20_10kv_factory:
        #     print('تغییرات نسبت به مقدار مرجع : عدم برقراری ترانسفورماتور و بررسی دقیق موضوع')
        #
        # if tan_delta_20_10kv > 0.01:
        #     print('tan delta test (', name_type_of_tan_delta, ')', ' : Unacceptable')
        #
        # if tan_delta_20_10kv <= 5e-3 and tan_delta_20_10kv >= 35e-4:
        #     print('tan delta test (', name_type_of_tan_delta, ')', ' : OK')

        return tan_delta_20_10kv

    def threshold_tan_delta(num_year):
        if num_year == '1':
            threshold = 0.0005

        if num_year == '2':
            threshold = 0.0007

        if num_year == '3':
            threshold = 0.0009

        if num_year == '4':
            threshold = 0.0011

        return threshold

    # Two winding
    if type_of_trans == '1':
        total_num = 6
        # print('* Two winding *')
        tan_delta_20_2kv = np.zeros(int(total_num))
        tan_delta_20_10kv = np.zeros(int(total_num))

        for i in range(0, int(total_num)):
            num_test = i + 1
            tan_delta_2kv = output_value[i * 2]
            temp_delta = temperature
            K_T_delta = interpolation(int(temp_delta))
            # print('compare with factory', f'Test{i + 1} , 2kV')
            tan_delta_20_2kv[i] = voltage_2kv(float(tan_delta_2kv), K_T_delta, num_test, Factor_value_2[i],i)
            var7[i * 2].delete(0, tk.END)
            var7[i * 2].insert(0, tan_delta_20_2kv[i])
            tan_delta_10kv = output_value[(i * 2) + 1]
            temp_delta = temperature
            K_T_delta = interpolation(int(temp_delta))
            # print('compare with factory', f'Test{i + 1} , 10kV')
            tan_delta_20_10kv[int(num_test) - 1] = voltage_10kv(float(tan_delta_10kv), K_T_delta, num_test, Factor_value_10[i],int(num_test) - 1)
            var7[(i * 2) + 1].delete(0, tk.END)
            var7[(i * 2) + 1].insert(0, tan_delta_20_10kv[int(num_test) - 1])
            # compare 10kv , 2kv
            # print('* Compare 10kV with 2kV *')
            if abs(tan_delta_20_10kv[int(num_test) - 1] - tan_delta_20_2kv[int(num_test) - 1]) > 0.1 * \
                    tan_delta_20_10kv[int(num_test) - 1]:
                D[0][(i * 2) + 1].config(bg='red')
                D[0][(i * 2)].config(bg='red')
                print('compare 10KV,2KV test(', num_test, ')', ' : check')

        # voltage 2kv
        # Test3-Test2
        # if (tan_delta_20_2kv[2] - tan_delta_20_2kv[1]) >= 0.05 * tan_delta_20_2kv[0]:
        #     print('Test3-Test2(2kV) = Error')
        #
        # # Test6-Test5
        # if (tan_delta_20_2kv[5] - tan_delta_20_2kv[4]) >= 0.05 * tan_delta_20_2kv[3]:
        #     print('Test6-Test5(2kV) = Error')
        #
        # # voltage 10kv
        # # Test3-Test2
        # if (tan_delta_20_10kv[2] - tan_delta_20_10kv[1]) >= 0.05 * tan_delta_20_10kv[0]:
        #     print('Test3-Test2(10kV) = Error')
        #
        # # Test6-Test5
        # if (tan_delta_20_10kv[5] - tan_delta_20_10kv[4]) >= 0.05 * tan_delta_20_10kv[3]:
        #     print('Test6-Test5(10kV) = Error')
        if (0.95 * value_table[0]) > (value_table[2] + value_table[4]) or \
                (value_table[2] + value_table[4]) > (1.05 * value_table[0]):
            D[1][2].config(bg='red')
            D[1][4].config(bg='red')
            print('Sum capacitor1(2KV) = Error')

        # Test6-Test5
        if (0.95 * value_table[1]) > (value_table[3] + value_table[5]) or \
                (value_table[3] + value_table[5]) > (1.05 * value_table[1]):
            D[1][3].config(bg='red')
            D[1][5].config(bg='red')
            print('Sum capacitor1(10KV) = Error')

        # voltage 10kv
        # Test3-Test2
        if (0.95 * value_table[6]) > (value_table[8] + value_table[10]) or \
                (value_table[8] + value_table[10]) > (1.05 * value_table[6]):
            D[1][8].config(bg='red')
            D[1][10].config(bg='red')
            print('Sum capacitor4(2KV) = Error')

        # Test6-Test5
        if (0.95 * value_table[7]) > (value_table[9] + value_table[11]) or \
                (value_table[9] + value_table[11]) > (1.05 * value_table[7]):
            D[1][9].config(bg='red')
            D[1][11].config(bg='red')
            print('Sum capacitor4(10KV) = Error')

        # compare with past value
        # num_year = Year_number
        # thre_tan_delta = threshold_tan_delta(num_year)
        # past_tan_delta_20_2kv = np.zeros(6)
        # past_tan_delta_20_10kv = np.zeros(6)

        # for i in range(0, int(total_num)):
        #     print(f'Test{i+1} , 2kV')
        #     if abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]) < thre_tan_delta:
        #         print('compare with past value = Ok')
        #
        #     if thre_tan_delta <= abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]) < 1.5 * thre_tan_delta:
        #         print('در صورت تکرار در دو دوره متوالی، دوره زمانی آزمون'
        #               ' ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد.')
        #
        #     if 1.5 * thre_tan_delta <= abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]) < 2 * thre_tan_delta:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد')
        #
        #     if 2 * thre_tan_delta <= abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]) < 2.5 * thre_tan_delta:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی به یک سوم تا نصف دوره زمانی متداول تغییر یابد. ضمنا پس '
        #               'از انجام آزمون های تکمیلی (آزمون بوشینگ، رطوبت محلول در روغن و غیره)، در صورت نیاز سرویس شود')
        #
        #     if 2.5 * thre_tan_delta <= abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]):
        #         print('نیازمند فوری به بررسی تکمیلی و سرویس (نظیر خشک کردن عایق)')

            # 10kv
            # print(f'Test{i + 1} , 10kV')
            # if abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]) < thre_tan_delta:
            #     print('compare with past value = Ok')
            #
            # if thre_tan_delta <= abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]) < 1.5 * thre_tan_delta:
            #     print('در صورت تکرار در دو دوره متوالی، دوره زمانی آزمون'
            #           ' ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد.')
            #
            # if 1.5 * thre_tan_delta <= abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]) < 2 * thre_tan_delta:
            #     print('دوره زمانی تکرار آزمون ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد')
            #
            # if 2 * thre_tan_delta <= abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]) < 2.5 * thre_tan_delta:
            #     print('دوره زمانی تکرار آزمون ضریب تلفات عایقی به یک سوم تا نصف دوره زمانی متداول تغییر یابد. ضمنا پس '
            #           'از انجام آزمون های تکمیلی (آزمون بوشینگ، رطوبت محلول در روغن و غیره)، در صورت نیاز سرویس شود')
            #
            # if 2.5 * thre_tan_delta <= abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]):
            #     print('نیازمند فوری به بررسی تکمیلی و سرویس (نظیر خشک کردن عایق)')

    # Three winding
    if type_of_trans == '2':
        total_num = 9
        tan_delta_20_2kv = np.zeros(int(total_num))
        tan_delta_20_10kv = np.zeros(int(total_num))

        for i in range(0, int(total_num)):
            num_test = i + 1
            tan_delta_2kv = output_value[i * 2]
            temp_delta = temperature
            K_T_delta = interpolation(int(temp_delta))
            # print('compare with factory', f'Test{i + 1} , 2kV')
            tan_delta_20_2kv[i] = voltage_2kv(float(tan_delta_2kv), K_T_delta, num_test, Factor_value_2[i],i)
            var7[i * 2].delete(0, tk.END)
            var7[i * 2].insert(0, tan_delta_20_2kv[i])
            tan_delta_10kv = output_value[(i * 2) + 1]
            temp_delta = temperature
            K_T_delta = interpolation(int(temp_delta))
            # print('compare with factory', f'Test{i + 1} , 10kV')
            tan_delta_20_10kv[int(num_test) - 1] = voltage_10kv(float(tan_delta_10kv), K_T_delta, num_test,
                                                                Factor_value_10[i],i)
            var7[(i * 2) + 1].delete(0, tk.END)
            var7[(i * 2) + 1].insert(0, tan_delta_20_10kv[int(num_test) - 1])
            # compare 10kv , 2kv
            # print('* Compare 10kV with 2kV *')
            if abs(tan_delta_20_10kv[int(num_test) - 1] - tan_delta_20_2kv[int(num_test) - 1]) > 0.1 * \
                    tan_delta_20_10kv[int(num_test) - 1]:
                print('compare 10KV,2KV test(', num_test, ')', ' : check')

        if (0.95 * value_table[0]) > (value_table[2] + value_table[4]) or \
                (value_table[2] + value_table[4]) > (1.05 * value_table[0]):
            D[1][2].config(bg='red')
            D[1][4].config(bg='red')
            print('Sum capacitor1(2KV) = Error')

        if (0.95 * value_table[1]) > (value_table[3] + value_table[5]) or \
                (value_table[3] + value_table[5]) > (1.05 * value_table[1]):
            D[1][3].config(bg='red')
            D[1][5].config(bg='red')
            print('Sum capacitor1(10KV) = Error')

        if (0.95 * value_table[6]) > (value_table[8] + value_table[10]) or \
                (value_table[8] + value_table[10]) > (1.05 * value_table[6]):
            D[1][8].config(bg='red')
            D[1][10].config(bg='red')
            print('Sum capacitor4(2KV) = Error')

        if (0.95 * value_table[7]) > (value_table[9] + value_table[11]) or \
                (value_table[9] + value_table[11]) > (1.05 * value_table[7]):
            D[1][9].config(bg='red')
            D[1][11].config(bg='red')
            print('Sum capacitor4(10KV) = Error')

        if (0.95 * value_table[12]) > (value_table[16] + value_table[14]) or \
                (value_table[16] + value_table[14]) > (1.05 * value_table[12]):
            D[1][14].config(bg='red')
            D[1][16].config(bg='red')
            print('Sum capacito7(2KV) = Error')

        if (0.95 * value_table[13]) > (value_table[17] + value_table[15]) or \
                (value_table[17] + value_table[15]) > (1.05 * value_table[13]):
            D[1][15].config(bg='red')
            D[1][17].config(bg='red')
            print('Sum capacitor7(10KV) = Error')


        # compare with past value
        # num_year = Year_number
        # thre_tan_delta = threshold_tan_delta(num_year)
        # past_tan_delta_20_2kv = np.zeros(12)
        # past_tan_delta_20_10kv = np.zeros(12)

        # for i in range(0, int(total_num)):
        #     # 2kv
        #     if abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]) < thre_tan_delta:
        #         print('compare with past value = Ok')
        #
        #     if thre_tan_delta <= abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]) < 1.5 * thre_tan_delta:
        #         print('در صورت تکرار در دو دوره متوالی، دوره زمانی آزمون'
        #               ' ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد.')
        #
        #     if 1.5 * thre_tan_delta <= abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]) < 2 * thre_tan_delta:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد')
        #
        #     if 2 * thre_tan_delta <= abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]) < 2.5 * thre_tan_delta:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی به یک سوم تا نصف دوره زمانی متداول تغییر یابد. ضمنا پس '
        #               'از انجام آزمون های تکمیلی (آزمون بوشینگ، رطوبت محلول در روغن و غیره)، در صورت نیاز سرویس شود')
        #
        #     if 2.5 * thre_tan_delta <= abs(tan_delta_20_2kv[i] - past_tan_delta_20_2kv[i]):
        #         print('نیازمند فوری به بررسی تکمیلی و سرویس (نظیر خشک کردن عایق)')
        #
        #     # 10kv
        #     if abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]) < thre_tan_delta:
        #         print('compare with past value = Ok')
        #
        #     if thre_tan_delta <= abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]) < 1.5 * thre_tan_delta:
        #         print('در صورت تکرار در دو دوره متوالی، دوره زمانی آزمون'
        #               ' ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد.')
        #
        #     if 1.5 * thre_tan_delta <= abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]) < 2 * thre_tan_delta:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی بین نصف تا دو سوم دوره زمانی متداول تغییر یابد')
        #
        #     if 2 * thre_tan_delta <= abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]) < 2.5 * thre_tan_delta:
        #         print('دوره زمانی تکرار آزمون ضریب تلفات عایقی به یک سوم تا نصف دوره زمانی متداول تغییر یابد. ضمنا پس '
        #               'از انجام آزمون های تکمیلی (آزمون بوشینگ، رطوبت محلول در روغن و غیره)، در صورت نیاز سرویس شود')
        #
        #     if 2.5 * thre_tan_delta <= abs(tan_delta_20_10kv[i] - past_tan_delta_20_10kv[i]):
        #         print('نیازمند فوری به بررسی تکمیلی و سرویس (نظیر خشک کردن عایق)')

class Total:

    def __init__(self, root, canvas):
        self.click_count = 1
        self.click_count_1 = 1
        self.click_count_2 = 1
        self.click_count_3 = 1
        self.click_count_4 = 1
        self.click_count_5 = 1
        self.click_count_6 = 1
        self.click_count_7 = 1
        self.click_count_8 = 1
        self.root = root
        self.canvas = canvas
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        canvas.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

    def DC_resistance_test(self):
        self.canvas.delete('all')
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        self.click_count += 1
        self.click_count_1 = 1
        self.click_count_2 = 1
        self.click_count_3 = 1
        self.click_count_4 = 1
        self.click_count_5 = 1
        self.click_count_6 = 1
        self.click_count_7 = 1
        self.click_count_8 = 1
        self.button_re_count = 1

        if self.click_count % 2 == 0:
            image_canvas()
            canvas.create_rectangle(5, 60, 780, 120, outline="black",fill='cadet blue')
            self.label = tkinter.Label(root, text="Type of winding", bg='cadet blue')
            self.canvas.create_window(55, 75, window=self.label)
            self.label = tkinter.Label(root, text="Tap location", bg='cadet blue')
            self.canvas.create_window(205, 75, window=self.label)

            # Type of winding
            TY = ['AL','Copper']
            T = tkinter.StringVar()
            T.set(TY[0])  # default value
            self.ToW = tkinter.OptionMenu(root, T, *TY)
            # Se the background color of Options Menu to green
            self.ToW.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.ToW["menu"].config(bg="white")
            self.canvas.create_window(55, 100, window=self.ToW)

            # Type of tap location
            ll = ['First winding', 'Second winding', 'Third winding']
            lo = tkinter.StringVar()
            lo.set(ll[0])  # default value
            self.lW = tkinter.OptionMenu(root, lo, *ll)
            # Se the background color of Options Menu to green
            self.lW.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.lW["menu"].config(bg="white")
            self.canvas.create_window(205, 100, window=self.lW)

            # number of winding
            self.button_tem = tk.Label(root, text="Number of winding",bg='cadet blue')
            self.canvas.create_window(705, 75, window=self.button_tem)
            a = ['Two windings', 'Three windings']
            ao = tkinter.StringVar()
            ao.set(a[0])  # default value
            self.la = tkinter.OptionMenu(root, ao, *a)
            # Se the background color of Options Menu to green
            self.la.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.la["menu"].config(bg="white")
            self.canvas.create_window(705, 100, window=self.la)

            # Total taps
            self.n_title = tk.Label(root, text="Total taps",bg='cadet blue')
            self.canvas.create_window(437, 75, window=self.n_title)
            self.Tap = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(437, 100, window=self.Tap)
            self.button_tap = tk.Button(root, text="Set", width=10,bg='cadet blue', command=self.Extraction_normal_Tap)
            self.canvas.create_window(830, 92, window=self.button_tap)

            # Set Temperature
            self.button_tem = tk.Label(root, text="Temperature",bg='cadet blue')
            self.canvas.create_window(555, 75, window=self.button_tem)
            self.Tem = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(555, 100, window=self.Tem)

            # Set Ts
            self.button_Ts = tk.Label(root, text="Ts", bg='cadet blue')
            self.canvas.create_window(330, 75, window=self.button_Ts)
            self.Ts = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(330, 100, window=self.Ts)

            # curve
            button_run_curve = tk.Button(root, text="Run", padx=25, command=self.curve)
            canvas.create_window(1380, 940, window=button_run_curve)
            self.check = ['ph1', 'ph2', 'ph3', 'Factory (ph1)', 'Factory (ph2)', 'Factory (ph3)']
            self.check_name = ['name_ph1', 'name_ph2', 'name_ph3','name_Factory (ph1)',
                               'name_Factory (ph2)','name_Factory (ph3)']
            for i in range(0, len(self.check)):
                # Create a variable to store the checkbox state
                self.check[i] = tk.IntVar()
                # Create a Checkbutton widget
                self.check_name[i] = tkinter.Checkbutton(root, text=self.check_name[i][5:], variable=self.check[i])

                if i >= 3:
                    canvas.create_window(1024, 804 + (i * 25), window=self.check_name[i])
                else:
                    canvas.create_window(1000, 804 + (i * 25), window=self.check_name[i])

                # run
                button_run = tk.Button(root, text="Run", padx=25, command=self.run_DC_resistance_test)
                canvas.create_window(1380, 430, window=button_run)

                # show output
                # Create a ScrolledText widget
                text_widget = ScrolledText(root, wrap='word', width=80, height=20)
                canvas.create_window(1380, 250, window=text_widget)

            scroller_widget()
            try:
                self.dcresist1 = np.zeros(self.num1,6)
                for i in range(0, self.num1):
                    self.dcresist1[i][0] = self.var2[i].get()
                    self.dcresist1[i][1] = self.var3[i].get()
                    self.dcresist1[i][2] = self.var4[i].get()

                    self.dcresist1[i][3] = self.var5[i].get()
                    self.dcresist1[i][4] = self.var6[i].get()
                    self.dcresist1[i][5] = self.var7[i].get()
                self.dcresist2 = np.zeros(self.num2, 6)
                for i in range(0, self.num2):
                    self.dcresist2[i][0] = self.var2_1[i].get()
                    self.dcresist2[i][1] = self.var3_1[i].get()
                    self.dcresist2[i][2] = self.var4_1[i].get()

                    self.dcresist2[i][3] = self.var5_1[i].get()
                    self.dcresist2[i][4] = self.var6_1[i].get()
                    self.dcresist2[i][5] = self.var7_1[i].get()
                self.dcresist3 = np.zeros(self.num3, 6)
                for i in range(0, self.num3):
                    self.dcresist3[i][0] = self.var2_2[i].get()
                    self.dcresist3[i][1] = self.var3_2[i].get()
                    self.dcresist3[i][2] = self.var4_2[i].get()

                    self.dcresist3[i][3] = self.var5_2[i].get()
                    self.dcresist3[i][4] = self.var6_2[i].get()
                    self.dcresist3[i][5] = self.var7_2[i].get()
            except:
                pass


        else:

            self.canvas.delete('all')
            image_canvas()
            button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
            canvas.create_window(55, 15, window=button)
            button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
            canvas.create_window(180, 15, window=button1)
            button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
            canvas.create_window(310, 15, window=button2)
            button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
            canvas.create_window(430, 15, window=button3)
            button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
            canvas.create_window(555, 15, window=button4)
            button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
            canvas.create_window(673, 15, window=button5)
            button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
            canvas.create_window(790, 15, window=button6)
            button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
            canvas.create_window(920, 15, window=button7)
            button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
            canvas.create_window(1027, 15, window=button8)

    def browse(self):
        filetype=[("Excel files", "*.xlsx")]
        self.Direction = filedialog.askopenfilename(filetypes=filetype)
        print(self.Direction)
        # Read the Excel file
        df = pd.read_excel(self.Direction, header=None)
        df = np.array(df)
        for i in range(0,self.n):
            if self.lW['text'] == 'First winding':
                self.var2[i].delete(0, tk.END)
                self.var2[i].insert(0, df[i][0])
                self.var3[i].delete(0, tk.END)
                self.var3[i].insert(0, df[i][1])
                self.var4[i].delete(0, tk.END)
                self.var4[i].insert(0, df[i][2])
                self.var5[i].delete(0, tk.END)
                self.var5[i].insert(0, df[i][3])
                self.var6[i].delete(0, tk.END)
                self.var6[i].insert(0, df[i][4])
                self.var7[i].delete(0, tk.END)
                self.var7[i].insert(0, df[i][5])

            if self.lW['text'] == 'Second winding':
                self.var2_1[i].delete(0, tk.END)
                self.var2_1[i].insert(0, df[i][0])
                self.var3_1[i].delete(0, tk.END)
                self.var3_1[i].insert(0, df[i][1])
                self.var4_1[i].delete(0, tk.END)
                self.var4_1[i].insert(0, df[i][2])
                self.var5_1[i].delete(0, tk.END)
                self.var5_1[i].insert(0, df[i][3])
                self.var6_1[i].delete(0, tk.END)
                self.var6_1[i].insert(0, df[i][4])
                self.var7_1[i].delete(0, tk.END)
                self.var7_1[i].insert(0, df[i][5])

            if self.lW['text'] == 'Third winding':
                self.var2_2[i].delete(0, tk.END)
                self.var2_2[i].insert(0, df[i][0])
                self.var3_2[i].delete(0, tk.END)
                self.var3_2[i].insert(0, df[i][1])
                self.var4_2[i].delete(0, tk.END)
                self.var4_2[i].insert(0, df[i][2])
                self.var5_2[i].delete(0, tk.END)
                self.var5_2[i].insert(0, df[i][3])
                self.var6_2[i].delete(0, tk.END)
                self.var6_2[i].insert(0, df[i][4])
                self.var7_2[i].delete(0, tk.END)
                self.var7_2[i].insert(0, df[i][5])

    def CL_1(self):
        self.canvas.delete('all')
        image_canvas()
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        scroller_widget()

        canvas.create_rectangle(5, 60, 780, 120, outline="black", fill='cadet blue')
        self.label = tkinter.Label(root, text="Type of winding",bg="cadet blue")
        self.canvas.create_window(55, 75, window=self.label)
        self.label = tkinter.Label(root, text="Tap location",bg="cadet blue")
        self.canvas.create_window(205, 75, window=self.label)

        self.label = tkinter.Label(root, text="Type of winding",bg="cadet blue")
        self.canvas.create_window(55, 75, window=self.label)
        self.label = tkinter.Label(root, text="Tap location", bg='cadet blue')
        self.canvas.create_window(205, 75, window=self.label)

        # Type of winding
        TY = ['AL', 'Copper']
        T = tkinter.StringVar()
        T.set(self.t_winding)  # default value
        self.ToW = tkinter.OptionMenu(root, T, *TY)
        # Se the background color of Options Menu to green
        self.ToW.config(bg="gray92", fg="black")
        # Set the background color of Displayed Options to Red
        self.ToW["menu"].config(bg="white")
        self.canvas.create_window(55, 100, window=self.ToW)

        # Type of tap location
        ll = ['First winding', 'Second winding', 'Third winding']
        lo = tkinter.StringVar()
        lo.set(self.location)  # default value
        self.lW = tkinter.OptionMenu(root, lo, *ll)
        # Se the background color of Options Menu to green
        self.lW.config(bg="gray92", fg="black")
        # Set the background color of Displayed Options to Red
        self.lW["menu"].config(bg="white")
        self.canvas.create_window(205, 100, window=self.lW)

        # number of winding
        self.button_tem = tk.Label(root, text="Number of winding",bg="cadet blue")
        self.canvas.create_window(705, 75, window=self.button_tem)
        a = ['Two windings', 'Three windings']
        ao = tkinter.StringVar()
        ao.set(self.la['text'])  # default value
        self.la = tkinter.OptionMenu(root, ao, *a)
        # Se the background color of Options Menu to green
        self.la.config(bg="gray92", fg="black")
        # Set the background color of Displayed Options to Red
        self.la["menu"].config(bg="white")
        self.canvas.create_window(705, 100, window=self.la)

        # Total taps
        self.n_title = tk.Label(root, text="Total taps",bg="cadet blue")
        self.canvas.create_window(437, 75, window=self.n_title)
        self.Tap = tkinter.Entry(root, width=10, state='normal')
        self.canvas.create_window(437, 100, window=self.Tap)
        self.button_tap = tk.Button(root, text="Set", width=10, command=self.Extraction_normal_Tap, bg="cadet blue")
        self.canvas.create_window(830, 92, window=self.button_tap)

        # Set Temperature
        self.button_tem = tk.Label(root, text="Temperature",bg="cadet blue")
        self.canvas.create_window(555, 75, window=self.button_tem)
        self.Tem = tkinter.Entry(root, width=10, state='normal')
        self.canvas.create_window(555, 100, window=self.Tem)

        # Set Ts
        self.button_Ts = tk.Label(root, text="Ts", bg='cadet blue')
        self.canvas.create_window(330, 75, window=self.button_Ts)
        self.Ts = tkinter.Entry(root, width=10, state='normal')
        self.canvas.create_window(330, 100, window=self.Ts)

        # curve
        button_run_curve = tk.Button(root, text="Run", padx=25, command=self.curve)
        canvas.create_window(1380, 940, window=button_run_curve)
        self.check = ['ph1', 'ph2', 'ph3', 'Factory (ph1)', 'Factory (ph2)', 'Factory (ph3)']
        self.check_name = ['name_ph1', 'name_ph2', 'name_ph3', 'name_Factory (ph1)',
                           'name_Factory (ph2)', 'name_Factory (ph3)']
        for i in range(0, len(self.check)):
            # Create a variable to store the checkbox state
            self.check[i] = tk.IntVar()
            # Create a Checkbutton widget
            self.check_name[i] = tkinter.Checkbutton(root, text=self.check_name[i][5:], variable=self.check[i])

            if i >= 3:
                canvas.create_window(1024, 804 + (i * 25), window=self.check_name[i])
            else:
                canvas.create_window(1000, 804 + (i * 25), window=self.check_name[i])

        # run
        button_run = tk.Button(root, text="Run", padx=25, command=self.run_DC_resistance_test)
        canvas.create_window(1380, 430, window=button_run)

        # show output
        # Create a ScrolledText widget
        text_widget = ScrolledText(root, wrap='word', width=80, height=20)
        canvas.create_window(1380, 250, window=text_widget)
        # Redirect stdout to the Text widget
        sys.stdout = RedirectText(text_widget)

    def Extraction_normal_Tap(self):
            self.past_Tem = self.Tem.get()
            self.past_Ts = self.Ts.get()
            self.num1 = 1
            self.num2 = 1
            self.num3 = 1
            self.n = int(self.Tap.get())

            if self.lW['text'] == 'First winding':
                self.num1 = self.n

            if self.lW['text'] == 'Second winding':
                self.num2 = self.n

            if self.lW['text'] == 'Third winding':
                self.num3 = self.n

            loop = [self.num1, self.num2, self.num3]
            loop_tree = ["tree1", "tree2", 'tree3']
            loop_style = ["style1", "style2", 'style3']
            loop_name = ['POWER TRANS(HV)\n ohm', 'POWER TRANS(LV)\n ohm', 'NOTRAL TRANS\n ohm']
            self.t_winding = self.ToW['text']
            self.location = self.lW['text']
            self.CL_1()
            self.p = tk.Label(root, text="", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue', command=lambda: self.browse())
            if self.lW['text'] == 'First winding':
                self.canvas.create_window(970, 67, window=self.p)
                self.p.config(text='choose file for upload Table 1')
                self.canvas.create_window(970, 92, window=self.Brows)
            if self.lW['text'] == 'Second winding':
                self.canvas.create_window(970, 67, window=self.p)
                self.p.config(text='choose file for upload Table 2')
                self.canvas.create_window(970, 92, window=self.Brows)
            if self.lW['text'] == 'Third winding':
                self.canvas.create_window(970, 67, window=self.p)
                self.p.config(text='choose file for upload Table 3')
                self.canvas.create_window(970, 92, window=self.Brows)

            self.Tem.insert(0, self.past_Tem)
            self.Ts.insert(0, self.past_Ts)
            self.Tap.insert(0, self.n)
            x = 0
            y = 0
            for G in range(0,3):
                if G == 2:
                    if self.la['text'] == 'Two windings':
                        break
                self.num = loop[G]
                if self.num1 == self.n:
                    if G != 0 :
                        y = (G * 100) + ((self.n - 1)*1)
                if self.num2 == self.n:
                    if G == 1:
                        y = 130
                    if G == 0:
                        y = 30 - ((self.n - 1)*1)
                    if G == 2:
                        y = 230 + ((self.n - 1)*1)
                if self.num3 == self.n:
                    if G == 2:
                        y = 230
                    if G == 0:
                        y = 30 - ((self.n - 1)*15)
                    if G == 1:
                        y = 130 - ((self.n - 1)*15)

                # table
                loop_tree[G] = ttk.Treeview(root, height=self.num, columns=('Tap','1U-N', '1V-N', '1W-N', 'U-N', 'V-N', 'W-N'), show='headings')

                for col in loop_tree[G]["columns"]:
                    loop_tree[G].heading(col, text=col, anchor=tk.CENTER)
                    loop_tree[G].column(col, width=100, anchor=tk.CENTER)

                loop_style[G] = ttk.Style()
                loop_style[G].configure('Treeview', background='gray', foreground='black', rowheight=30, fieldbackground='white')
                loop_style[G].map('Treeview', background=[('selected', '#d9d9d9')])

                loop_tree[G].tag_configure('evenrow', background='#E8E8E8')
                self.canvas.create_window(x + 400, y + 460, window=loop_tree[G])

                self.label = tkinter.Label(self.root, text= loop_name[G], background='gray67')
                self.canvas.create_window(x + 299, y + 414 - ((self.num - 1) * 15), window=self.label)

                self.label = tkinter.Label(self.root, text='Factory\n ohm', background='gray67',width=15)
                self.canvas.create_window(x + 600, y + 414 - ((self.num - 1) * 15), window=self.label)

                if G == 0:
                    self.var2 = []
                    self.var3 = []
                    self.var4 = []
                    self.var5 = []
                    self.var6 = []
                    self.var7 = []
                    for j in range(0, self.num):
                        self.var2.append(f"self.lable{j}")
                        self.var3.append(f"self.var_resis{j}")
                        self.var4.append(f"self.var_re_label{j}")
                        self.var5.append(f"self.fac1{j}")
                        self.var6.append(f"self.fac2{j}")
                        self.var7.append(f"self.fac3{j}")

                    for i in range(0, self.num):
                        # resistance
                        self.var2[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(200 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var2[i])
                        # Set the initial value
                        self.var2[i].insert(0, 0)
                        self.var3[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(300 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var3[i])
                        self.var3[i].insert(0, 0)
                        self.var4[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(400 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var4[i])
                        self.var4[i].insert(0, 0)
                        # factory
                        self.var5[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(500 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var5[i])
                        self.var5[i].insert(0, 0)
                        self.var6[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(600 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var6[i])
                        self.var6[i].insert(0, 0)
                        self.var7[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(700 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var7[i])
                        self.var7[i].insert(0, 0)
                        loop_tree[G].insert("", "end", values=(f'{i + 1}', self.var2[i].get(), self.var3[i].get(),
                                                            self.var4[i].get(), self.var5[i].get(),self.var6[i].get(),
                                                               self.var7[i].get()))
                if G == 1:
                    self.var2_1 = []
                    self.var3_1 = []
                    self.var4_1 = []
                    self.var5_1 = []
                    self.var6_1 = []
                    self.var7_1 = []
                    for j in range(0, self.num):
                        self.var2_1.append(f"self.lable{j}")
                        self.var3_1.append(f"self.var_resis{j}")
                        self.var4_1.append(f"self.var_re_label{j}")
                        self.var5_1.append(f"self.fac1{j}")
                        self.var6_1.append(f"self.fac2{j}")
                        self.var7_1.append(f"self.fac3{j}")

                    for i in range(0, self.num):
                        # resistance
                        self.var2_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(200 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var2_1[i])
                        # Set the initial value
                        self.var2_1[i].insert(0, 0)
                        self.var3_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(300 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var3_1[i])
                        # Set the initial value
                        self.var3_1[i].insert(0, 0)
                        self.var4_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(400 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var4_1[i])
                        # Set the initial value
                        self.var4_1[i].insert(0, 0)
                        # factory
                        self.var5_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(500 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var5_1[i])
                        # Set the initial value
                        self.var5_1[i].insert(0, 0)
                        self.var6_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(600 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var6_1[i])
                        # Set the initial value
                        self.var6_1[i].insert(0, 0)
                        self.var7_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(700 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var7_1[i])
                        # Set the initial value
                        self.var7_1[i].insert(0, 0)
                        loop_tree[G].insert("", "end", values=(f'{i + 1}', self.var2_1[i].get(), self.var3_1[i].get(),
                                                            self.var4_1[i].get(), self.var5_1[i].get(),
                                                               self.var6_1[i].get(),self.var7_1[i].get()))
                if G == 2:
                    self.var2_2 = []
                    self.var3_2 = []
                    self.var4_2 = []
                    self.var5_2 = []
                    self.var6_2 = []
                    self.var7_2 = []
                    for j in range(0,self.num):

                        self.var2_2.append(f"self.lable{j}")
                        self.var3_2.append(f"self.var_resis{j}")
                        self.var4_2.append(f"self.var_re_label{j}")
                        self.var5_2.append(f"self.fac1{j}")
                        self.var6_2.append(f"self.fac2{j}")
                        self.var7_2.append(f"self.fac3{j}")

                    for i in range(0,self.num):

                        # resistance
                        self.var2_2[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(200 + x, y + (30 * i) + 472 - ((self.num - 1) * 15), window=self.var2_2[i])
                        # Set the initial value
                        self.var2_2[i].insert(0, 0)
                        self.var3_2[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(300 + x, y + (30 * i) + 472 - ((self.num - 1) * 15), window=self.var3_2[i])
                        # Set the initial value
                        self.var3_2[i].insert(0, 0)
                        self.var4_2[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(400 + x, y + (30 * i) + 472 - ((self.num - 1) * 15), window=self.var4_2[i])
                        # Set the initial value
                        self.var4_2[i].insert(0, 0)
                        #factory
                        self.var5_2[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(500 + x, y + (30 * i) + 472 - ((self.num - 1) * 15), window=self.var5_2[i])
                        # Set the initial value
                        self.var5_2[i].insert(0, 0)
                        self.var6_2[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(600 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var6_2[i])
                        # Set the initial value
                        self.var6_2[i].insert(0, 0)
                        self.var7_2[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(700 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var7_2[i])
                        # Set the initial value
                        self.var7_2[i].insert(0, 0)
                        loop_tree[G].insert("", "end" ,values=(f'{i+1}',self.var2_2[i].get(),self.var3_2[i].get(),
                                                            self.var4_2[i].get(),self.var5_2[i].get(),
                                                               self.var6_2[i].get(),self.var7_2[i].get()))
            scroller_widget()


    def curve(self):

        res_ph1 = []
        res_ph2 = []
        res_ph3 = []
        res_F1 = []
        res_F2 = []
        res_F3 = []
        t = range(1,int(self.n)+1)
        try:
            if self.lW['text'] == 'First winding':
                for i in range(0,self.n):
                    res_ph1.append(float(self.var2[i].get()))
                    res_ph2.append(float(self.var3[i].get()))
                    res_ph3.append(float(self.var4[i].get()))
                    res_F1.append(float(self.var5[i].get()))
                    res_F2.append(float(self.var6[i].get()))
                    res_F3.append(float(self.var7[i].get()))
        except: pass
        try:
            if self.lW['text'] == 'Second winding':
                for i in range(0, self.n):
                    res_ph1.append(float(self.var2_1[i].get()))
                    res_ph2.append(float(self.var3_1[i].get()))
                    res_ph3.append(float(self.var4_1[i].get()))
                    res_F1.append(float(self.var5_1[i].get()))
                    res_F2.append(float(self.var6_1[i].get()))
                    res_F3.append(float(self.var7_1[i].get()))
        except:pass
        try:
            if self.lW['text'] == 'Third winding':
                for i in range(0, self.n):
                    res_ph1.append(float(self.var2_2[i].get()))
                    res_ph2.append(float(self.var3_2[i].get()))
                    res_ph3.append(float(self.var4_2[i].get()))
                    res_F1.append(float(self.var5_2[i].get()))
                    res_F2.append(float(self.var6_2[i].get()))
                    res_F3.append(float(self.var7_2[i].get()))
        except: pass

        # Plotting the curves
        figure = Figure(figsize=(6, 4), dpi=100)
        axes = figure.add_subplot()
        try:
            if self.check[0].get() == 1:
                axes.plot(t, self.Rm_answer_ph[:,0], label='ph1', marker='o')
            if self.check[1].get() == 1:
                axes.plot(t, self.Rm_answer_ph[:,1], label='ph2', marker='x')
            if self.check[2].get() == 1:
                axes.plot(t,self.Rm_answer_ph[:,2], label='ph3', marker='s')
            if self.check[3].get() == 1:
                axes.plot(t, res_F1, label='Factory (ph1)', marker='s')
            if self.check[4].get() == 1:
                axes.plot(t, res_F2, label='Factory (ph2)', marker='s')
            if self.check[5].get() == 1:
                axes.plot(t, res_F3, label='Factory (ph3)', marker='s')
        except: pass
        # # Adding labels and title
        # plt.xlabel('Tap')
        # plt.ylabel('Resistance')
        # plt.title('Compare curve')
        # plt.legend()
        # # Display the plot
        # plt.show()
        # Create a figure

        # Add legend
        axes.legend(loc='upper right')

        # Create FigureCanvasTkAgg object
        figure_canvas = FigureCanvasTkAgg(figure, root)
        figure_widget = figure_canvas.get_tk_widget()
        self.canvas.create_window(1370,700, window=figure_widget)

        # Create the toolbar
        toolbar = NavigationToolbar2Tk(figure_canvas, root)
        toolbar.update()
        self.canvas.create_window(1370,480, window=toolbar)

    def run_DC_resistance_test(self):

        resistance1 = np.zeros((self.num1,3))
        resistance2 = np.zeros((self.num2,3))
        resistance3 = np.zeros((self.num3,3))
        factor_resistance1 = np.zeros((self.num1,3))
        factor_resistance2 = np.zeros((self.num2,3))
        factor_resistance3 = np.zeros((self.num3,3))
        D3 = []
        if self.la['text'] == 'Two windings': number_winding = 2
        if self.la['text'] == 'Three windings':
            D3 = [self.var2_2, self.var3_2, self.var4_2]
            number_winding = 3
        if self.lW['text'] == 'First winding': location_winding = 1
        if self.lW['text'] == 'Second winding': location_winding = 2
        if self.lW['text'] == 'Third winding': location_winding = 3
        D1 = [self.var2, self.var3, self.var4]
        D2 = [self.var2_1, self.var3_1, self.var4_1]
        try:
            for i in range(0, self.num1):
                D1[0][i].config(bg='white')
                D1[1][i].config(bg='white')
                D1[2][i].config(bg='white')
            for i in range(0, self.num2):
                D2[0][i].config(bg='white')
                D2[1][i].config(bg='white')
                D2[2][i].config(bg='white')
            for i in range(0, self.num3):
                D3[0][i].config(bg='white')
                D3[1][i].config(bg='white')
                D3[2][i].config(bg='white')
        except:
            pass

        try:
            for i in range(0,self.num1):

                resistance1[i][0] = self.var2[i].get()
                resistance1[i][1] = self.var3[i].get()
                resistance1[i][2] = self.var4[i].get()

                factor_resistance1[i][0] = self.var5[i].get()
                factor_resistance1[i][1] = self.var6[i].get()
                factor_resistance1[i][2] = self.var7[i].get()

            for i in range(0,self.num2):
                resistance2[i][0] = self.var2_1[i].get()
                resistance2[i][1] = self.var3_1[i].get()
                resistance2[i][2] = self.var4_1[i].get()

                factor_resistance2[i][0] = self.var5_1[i].get()
                factor_resistance2[i][1] = self.var6_1[i].get()
                factor_resistance2[i][2] = self.var7_1[i].get()
            for i in range(0,self.num3):
                resistance3[i][0] = self.var2_2[i].get()
                resistance3[i][1] = self.var3_2[i].get()
                resistance3[i][2] = self.var4_2[i].get()

                factor_resistance3[i][0] = self.var5_2[i].get()
                factor_resistance3[i][1] = self.var6_2[i].get()
                factor_resistance3[i][2] = self.var7_2[i].get()
        except: pass



        self.Rm_answer_ph = DC_resistance_test_code(self.ToW['text'], number_winding, location_winding ,self.n, self.Tem.get(),
                                factor_resistance1, factor_resistance2, factor_resistance3, resistance1,
                                resistance2, resistance3,self.Ts.get(), D1,D2,D3 )

#/////////////////////////////////////////////////////////////////////////////////////

    def Impedance_percentage(self):
        self.canvas.delete('all')
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        self.click_count_1 += 1
        self.click_count_2 = 1
        self.click_count_3 = 1
        self.click_count_4 = 1
        self.click_count_5 = 1
        self.click_count_6 = 1
        self.click_count_7 = 1
        self.click_count_8 = 1
        self.click_count = 1

        if self.click_count_1 % 2 == 0:  # Even number of clicks
            image_canvas()
            self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue', command=lambda: self.browse_Impedance())
            self.canvas.create_window(940, 100, window=self.p)
            self.canvas.create_window(940, 125, window=self.Brows)

            self.factory = ['tap1:','tap10:','tap19:']
            self.factory_value = ['V1:', 'V10:', 'V19:']
            self.name = tk.Label(root, text='Factory value')
            self.canvas.create_window(330, 100, window=self.name)
            self.name = tk.Label(root, text='Type of test')
            # self.canvas.create_window(105, 100, window=self.name)
            self.namefactory = ['Tap1', 'Tap10', 'Tap19']
            canvas.create_rectangle(250, 116, 375, 205, outline="cadet blue", fill='cadet blue')
            canvas.create_rectangle(365, 116, 825, 175, outline="cadet blue", fill='cadet blue')
            canvas.create_rectangle(374, 175, 825, 375, outline="gray67", fill='gray67')
            for t in range(0,3):
                # factory value
                self.factory[t] = tk.Label(root, text=self.namefactory[t], bg='cadet blue')
                self.canvas.create_window(275, (30 * t) + 130, window=self.factory[t])
                self.factory_value[t] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(330, (30 * t) + 130, window=self.factory_value[t])
                # Set the initial value
                self.factory_value[t].insert(0, "0")


            # Type of test
            Tot = ['Transformer 3ph / Test 3ph', 'Transformer 3ph / Test 1ph']
            self.To = tkinter.StringVar()
            self.To.set(Tot[1])  # default value
            self.ToT = tkinter.OptionMenu(root, self.To, *Tot)
            # Se the background color of Options Menu to green
            self.ToT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.ToT["menu"].config(bg="white")
            # self.canvas.create_window(100, 130, window=self.ToT)
            # Trace the variable to call the callback function on change
            # self.To.trace("w", self.type_test_IP)

            self.test_name = []
            self.test = []
            self.name1 = ['V1(V):', 'V2(V):', 'V3(V):','I1(A):', 'I2(A):', 'I3(A):']
            self.name2 = ['X1:', 'X2:', 'X3:']
            self.name3 = ['c1', 'c2', 'c3']
            for k in range(0, 24):
                self.test_name.append(f"self.name_{k + 1}")
                self.test.append(f'self.Initial_{k + 1}')

            if self.To.get() == 'Transformer 3ph / Test 1ph':
                self.ntest = 24
                for s in range(0, 3):
                    self.name3[s] = tk.Label(root, text=f'Initial value {self.namefactory[s]}')
                    self.canvas.create_window(480 + 150 * s, 100, window=self.name3[s])
                    self.test_name[0 + (s * 8)] = tk.Label(root, text='Power(MVA):', bg='cadet blue')
                    self.canvas.create_window(410 + 150 * s, (30 * 0) + 130, window=self.test_name[0 + (s * 8)])
                    self.test[0 + (s * 8)] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(480 + 150 * s, (30 * 0) + 130, window=self.test[0 + (s * 8)])
                    # Set the initial value
                    self.test[0 + (s * 8)].insert(0, "0")
                    self.test_name[1 + (s * 8)] = tk.Label(root, text='Voltage(KV):', bg='cadet blue')
                    self.canvas.create_window(412 + 150 * s, (30 * 1) + 130, window=self.test_name[1 + (s * 8)])
                    self.test[1 + (s * 8)] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(480 + 150 * s, (30 * 1) + 130, window=self.test[1 + (s * 8)])
                    # Set the initial value
                    self.test[1 + (s * 8)].insert(0, "0")
                    for ii in range(2, 8):
                        self.test_name[ii + (s * 8)] = tk.Label(root, text=self.name1[ii - 2], bg='gray67')
                        self.canvas.create_window(430 + 150 * s, (30 * ii) + 130, window=self.test_name[ii + (s * 8)])
                        self.test[ii + (s * 8)] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(480 + 150 * s, (30 * ii) + 130, window=self.test[ii + (s * 8)])
                        # Set the initial value
                        self.test[ii + (s * 8)].insert(0, "0")

            # # Zero percentage Impedance
            # self.Zero_percentage = tk.Label(root, text='Zero Impedance:')
            # self.canvas.create_window(950, 100, window=self.Zero_percentage)
            # self.Zero = tkinter.Entry(root, width=10, state='normal')
            # self.canvas.create_window(950, 130, window=self.Zero)

            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_Impedance_percentage)
            canvas.create_window(1380, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1380, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)
            scroller_widget()

        else:  # Odd number of clicks
            self.canvas.delete('all')
            image_canvas()
            button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
            canvas.create_window(55, 15, window=button)
            button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
            canvas.create_window(180, 15, window=button1)
            button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
            canvas.create_window(310, 15, window=button2)
            button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
            canvas.create_window(430, 15, window=button3)
            button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
            canvas.create_window(555, 15, window=button4)
            button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
            canvas.create_window(673, 15, window=button5)
            button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
            canvas.create_window(790, 15, window=button6)
            button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
            canvas.create_window(920, 15, window=button7)
            button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
            canvas.create_window(1027, 15, window=button8)

    def browse_Impedance(self):
        filetype=[("Excel files", "*.xlsx")]
        self.Direction = filedialog.askopenfilename(filetypes=filetype)
        print(self.Direction)
        # Read the Excel file
        df = pd.read_excel(self.Direction, header=None)
        df = np.array(df)
        for i in range(0,3):
            self.test[0 + (i * 8)].delete(0, tk.END)
            self.test[0 + (i * 8)].insert(0, df[0][i])
            self.test[1 + (i * 8)].delete(0, tk.END)
            self.test[1 + (i * 8)].insert(0, df[1][i])
            for ii in range(2,8):
                self.test[ii + (i * 8)].delete(0, tk.END)
                self.test[ii + (i * 8)].insert(0, df[ii][i])

    def type_test_IP(self,*args):
        # Initial value
        try:
            for u in range(0, 24):
                self.test_name[u].destroy()
                self.test[u].destroy()
                # self.button_test_IP.destroy()
        except:
            pass

        try:
            for k in range(0,3):
                self.name3[k].destroy()
        except:
            pass

        self.test_name = []
        self.test = []
        self.name1 = ['I1(A):','I2(A):','I3(A):','V1(KV):','V2(KV):','V3(KV):']
        self.name2 = ['X1:','X2:','X3:']
        self.name3 = ['c1', 'c2', 'c3']
        for k in range(0,24):
            self.test_name.append(f"self.name_{k+1}")
            self.test.append(f'self.Initial_{k+1}')

        if self.To.get() == 'Transformer 3ph / Test 1ph':
            self.ntest = 24
            for s in range(0,3):
                self.name3[s] = tk.Label(root, text=f'Initial value {self.namefactory[s]}')
                self.canvas.create_window(480 + 150 * s, 100, window=self.name3[s])
                self.test_name[0 + (s*8)] = tk.Label(root, text='Power(MVA):')
                self.canvas.create_window(425 + 150 * s, (30 * 0) + 130, window=self.test_name[0 + (s*8)])
                self.test[0 + (s*8)] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(480 + 150 * s, (30 * 0) + 130, window=self.test[0 + (s*8)])
                # Set the initial value
                self.test[0 + (s*8)].insert(0, "0")
                self.test_name[1 + (s*8)] = tk.Label(root, text='Voltage(KV):')
                self.canvas.create_window(420 + 150 * s, (30 * 1) + 130, window=self.test_name[1 + (s*8)])
                self.test[1 + (s*8)] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(480 + 150 * s, (30 * 1) + 130, window=self.test[1 + (s*8)])
                # Set the initial value
                self.test[1 + (s*8)].insert(0, "0")
                for ii in range(2,8):

                    self.test_name[ii + (s*8)] = tk.Label(root, text=self.name1[ii-2])
                    self.canvas.create_window(430 + 150 * s, (30 * ii) + 130, window=self.test_name[ii + (s*8)])
                    self.test[ii + (s*8)] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(480 + 150 * s, (30 * ii) + 130, window=self.test[ii + (s*8)])
                    # Set the initial value
                    self.test[ii + (s*8)].insert(0, "0")

        if self.To.get() == 'Transformer 3ph / Test 3ph':
            self.ntest = 4
            self.name3[0] = tk.Label(root, text='Initial value')
            self.canvas.create_window(500, 100, window=self.name3[0])
            self.test_name[0] = tk.Label(root, text='VL_L:')
            self.canvas.create_window(445, (30 * 0) + 130, window=self.test_name[0])
            self.test[0] = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(500, (30 * 0) + 130, window=self.test[0])
            for ii in range(1,4):
                self.test_name[ii] = tk.Label(root, text=self.name2[ii - 1])
                self.canvas.create_window(450, (30 * ii) + 130, window=self.test_name[ii])
                self.test[ii] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(500, (30 * ii) + 130, window=self.test[ii])
                # Set the initial value
                self.test[ii].insert(0, "0")
        scroller_widget()

    def run_Impedance_percentage(self):
        # table
        self.n = 3
        loop_tree = ttk.Treeview(root, height=self.n, columns=('Tap', 'Zf', 'Z', 'diff(%)'), show='headings')

        for col in loop_tree["columns"]:
            loop_tree.heading(col, text=col, anchor=tk.CENTER)
            loop_tree.column(col, width=100, anchor=tk.CENTER)

        loop_style = ttk.Style()
        loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                             fieldbackground='white')
        loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

        loop_tree.tag_configure('evenrow', background='#E8E8E8')
        self.canvas.create_window(1380, 600, window=loop_tree)
        self.var2 = []
        self.var3 = []
        self.var4 = []
        for j in range(0, self.n):
            self.var2.append(f"self.lable{j}")
            self.var3.append(f"self.var_resis{j}")
            self.var4.append(f"self.var_re_label{j}")

        for i in range(0, self.n):
            # resistance
            self.var2[i] = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(1330, (30 * i) + 612 - ((self.n - 1) * 15),
                                      window=self.var2[i])
            # Set the initial value
            self.var2[i].insert(0, self.factory_value[i].get())
            self.var3[i] = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(1430, (30 * i) + 612 - ((self.n - 1) * 15),
                                      window=self.var3[i])
            # Set the initial value
            self.var3[i].insert(0, "0")
            self.var4[i] = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(1530, (30 * i) + 612 - ((self.n - 1) * 15),
                                      window=self.var4[i])
            # Set the initial value
            self.var4[i].insert(0, "0")

            loop_tree.insert("", "end", values=(f'{i + 1}', self.var2[i].get(), self.var3[i].get(),
                                                self.var4[i].get()))
        infor = []
        if self.To.get() == 'Transformer 3ph / Test 3ph':
            type_of = '1'
            for t in range(0,4):
                infor.append(self.test[t].get())
        if self.To.get() == 'Transformer 3ph / Test 1ph':
            type_of = '2'
            for t in range(0,24):
                infor.append(self.test[t].get())

        self.factory_out_IP =[]
        for i in range(0,3):
            self.factory_out_IP.append(self.factory_value[i].get())
        # print(self.factory_out_IP)
        # print(type_of)
        # print(infor)
        # print(self.Zero.get())
        D = [self.var3,self.var4]
        Impedance_percentage_code(self.factory_out_IP, type_of, infor, D)
#////////////////////////////////////////////////////////////////////////////////////

    def insulation_resistance(self):
        self.canvas.delete('all')
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        self.click_count_1 = 1
        self.click_count_2 += 1
        self.click_count_3 = 1
        self.click_count_4 = 1
        self.click_count_5 = 1
        self.click_count_6 = 1
        self.click_count_7 = 1
        self.click_count_8 = 1
        self.click_count = 1

        if self.click_count_2 % 2 == 0:  # Even number of clicks
            image_canvas()
            self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                        command=lambda: self.browse_insulation())
            self.canvas.create_window(920, 100, window=self.p)
            self.canvas.create_window(920, 125, window=self.Brows)

            self.name_IR = tk.Label(root, text='Type of test')
            self.canvas.create_window(100, 100, window=self.name_IR)

            # Type of test
            Tot = ['_', 'Core', 'Winding']
            self.To = tkinter.StringVar()
            self.To.set(Tot[0])  # default value
            self.ToT = tkinter.OptionMenu(root, self.To, *Tot)
            # Se the background color of Options Menu to green
            self.ToT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.ToT["menu"].config(bg="white")
            self.canvas.create_window(100, 130, window=self.ToT)
            # Trace the variable to call the callback function on change
            self.To.trace("w", self.type_test_IR)

            # Temperature
            self.Temperature = tk.Label(root, text='Temperature')
            self.canvas.create_window(700, 100, window=self.Temperature)
            self.tem_IR = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(700, 130, window=self.tem_IR)

            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_insulation_resistance)
            canvas.create_window(1380, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1380, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)
            scroller_widget()


        else:  # Odd number of clicks
            self.canvas.delete('all')
            image_canvas()
            button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
            canvas.create_window(55, 15, window=button)
            button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
            canvas.create_window(180, 15, window=button1)
            button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
            canvas.create_window(310, 15, window=button2)
            button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
            canvas.create_window(430, 15, window=button3)
            button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
            canvas.create_window(555, 15, window=button4)
            button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
            canvas.create_window(673, 15, window=button5)
            button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
            canvas.create_window(790, 15, window=button6)
            button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
            canvas.create_window(920, 15, window=button7)
            button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
            canvas.create_window(1027, 15, window=button8)

    def cl_insulation(self):
        self.canvas.delete('all')
        image_canvas()
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)

        if self.click_count_2 % 2 == 0:  # Even number of clicks
            self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                        command=lambda: self.browse_insulation())
            self.canvas.create_window(920, 100, window=self.p)
            self.canvas.create_window(920, 125, window=self.Brows)

            self.name_IR = tk.Label(root, text='Type of test')
            self.canvas.create_window(100, 100, window=self.name_IR)
            # Type of test
            Tot = ['_', 'Core', 'Winding']
            self.To = tkinter.StringVar()
            self.To.set(self.first_type)  # default value
            self.ToT = tkinter.OptionMenu(root, self.To, *Tot)
            # Se the background color of Options Menu to green
            self.ToT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.ToT["menu"].config(bg="white")
            self.canvas.create_window(100, 130, window=self.ToT)
            # Trace the variable to call the callback function on change
            self.To.trace("w", self.type_test_IR)

            # Temperature
            self.Temperature = tk.Label(root, text='Temperature')
            self.canvas.create_window(700, 100, window=self.Temperature)
            self.tem_IR = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(700, 130, window=self.tem_IR)

            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_insulation_resistance)
            canvas.create_window(1380, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1380, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)
        scroller_widget()


    def cl2_insulation(self):
        self.canvas.delete('all')
        image_canvas()
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)

        if self.click_count_2 % 2 == 0:  # Even number of clicks
            self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                        command=lambda: self.browse_insulation())
            self.canvas.create_window(920, 100, window=self.p)
            self.canvas.create_window(920, 125, window=self.Brows)

            self.name_IR = tk.Label(root, text='Type of test')
            self.canvas.create_window(100, 100, window=self.name_IR)
            # Type of test
            Tot = ['_', 'Core', 'Winding']
            self.To = tkinter.StringVar()
            self.To.set(self.first_type)  # default value
            self.ToT = tkinter.OptionMenu(root, self.To, *Tot)
            # Se the background color of Options Menu to green
            self.ToT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.ToT["menu"].config(bg="white")
            self.canvas.create_window(100, 130, window=self.ToT)
            # Trace the variable to call the callback function on change
            self.To.trace("w", self.type_test_IR)

            # Temperature
            self.Temperature = tk.Label(root, text='Temperature')
            self.canvas.create_window(700, 100, window=self.Temperature)
            self.tem_IR = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(700, 130, window=self.tem_IR)

            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_insulation_resistance)
            canvas.create_window(1380, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1380, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)

            self.la1 = tkinter.Label(self.root, text='Number of Winding')
            self.canvas.create_window(250, 100, window=self.la1)
            # Type of winding
            Si = ['Two windings', 'Three windings']
            self.S = tkinter.StringVar()
            self.S.set(self.SoW['text'])  # default value
            self.SoW = tkinter.OptionMenu(root, self.S, *Si)
            # Se the background color of Options Menu to green
            self.SoW.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.SoW["menu"].config(bg="white")
            self.canvas.create_window(250, 130, window=self.SoW)
            self.S.trace("w", self.S_type)
        scroller_widget()


    def browse_insulation(self):
        filetype=[("Excel files", "*.xlsx")]
        self.Direction = filedialog.askopenfilename(filetypes=filetype)
        print(self.Direction)
        # Read the Excel file
        df = pd.read_excel(self.Direction, header=None)
        df = np.array(df)
        if self.ToT['text'] == 'Core':
            for i in range(0,1):
                self.var2[i].delete(0, tk.END)
                self.var2[i].insert(0, df[i][0])
                self.var3[i].delete(0, tk.END)
                self.var3[i].insert(0, df[i][1])
                self.var4[i].delete(0, tk.END)
                self.var4[i].insert(0, df[i][2])
                self.var5[i].delete(0, tk.END)
                self.var5[i].insert(0, df[i][3])

        if self.ToT['text'] == 'Winding':
            if self.SoW['text'] == 'Three windings': n = 6
            if self.SoW['text'] == 'Two windings': n = 3
            for i in range(0, n):
                self.var2[i].delete(0, tk.END)
                self.var2[i].insert(0, df[i][0])
                self.var3[i].delete(0, tk.END)
                self.var3[i].insert(0, df[i][1])
                self.var4[i].delete(0, tk.END)
                self.var4[i].insert(0, df[i][2])
                self.var5[i].delete(0, tk.END)
                self.var5[i].insert(0, df[i][3])
                self.var6[i].delete(0, tk.END)
                self.var6[i].insert(0, df[i][4])

    def S_type(self,*args):
        if self.SoW['text'] == 'Three windings':
            self.cl2_insulation()
            # table
            self.num = 6
            self.loop_tree = ttk.Treeview(root, height=6, columns=('Position', 'R15 (MΩ)', 'R60 (MΩ)', 'R600 (MΩ)',
                                                                   'R15 (MΩ) ', 'R60 (MΩ) '), show='headings')

            for col in self.loop_tree["columns"]:
                self.loop_tree.heading(col, text=col, anchor=tk.CENTER)
                self.loop_tree.column(col, width=100, anchor=tk.CENTER)

            loop_style = ttk.Style()
            loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                                 fieldbackground='white')
            loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

            self.loop_tree.tag_configure('evenrow', background='#E8E8E8')
            self.canvas.create_window(350, 460, window=self.loop_tree)

            self.label1 = tkinter.Label(self.root, text='Measurements', background='gray67')
            self.canvas.create_window(299, 420 - ((self.num - 1) * 15), window=self.label1)

            self.label2 = tkinter.Label(self.root, text='Factory', background='gray67', width=10)
            self.canvas.create_window(550, 420 - ((self.num - 1) * 15), window=self.label2)

            self.var2 = []
            self.var3 = []
            self.var4 = []
            self.var5 = []
            self.var6 = []
            # self.var7 = []

            for j in range(0, 6):
                self.var2.append(f"self.lable{j}")
                self.var3.append(f"self.var_resis{j}")
                self.var4.append(f"self.var_re_label{j}")
                self.var5.append(f"self.fac1{j}")
                self.var6.append(f"self.fac2{j}")
                # self.var7.append(f"self.fac3{j}")
            row = ['HV_E', 'LV_E', 'TV_E', 'HV_LV', 'HV_TW', 'LV_TW']
            for i in range(0, self.num):
                # resistance
                self.var2[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(200, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var2[i])
                # Set the initial value
                self.var2[i].insert(0, "0")
                self.var3[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(300, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var3[i])
                # Set the initial value
                self.var3[i].insert(0, "0")
                self.var4[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(400, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var4[i])
                # Set the initial value
                self.var4[i].insert(0, "0")
                # factory
                self.var5[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(500, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var5[i])
                # Set the initial value
                self.var5[i].insert(0, "0")
                self.var6[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(600, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var6[i])
                # Set the initial value
                self.var6[i].insert(0, "0")
                # self.var7[i] = tkinter.Entry(root, width=10, state='normal')
                # self.canvas.create_window(700,(30 * i) + 472 - ((self.num - 1) * 15),
                #                           window=self.var7[i])
                self.loop_tree.insert("", "end", values=(row[i], self.var2[i].get(), self.var3[i].get(),
                                                         self.var4[i].get(), self.var5[i].get(), self.var6[i].get()))
        if self.SoW['text'] == 'Two windings':
            self.cl2_insulation()
            # table
            self.num = 3
            self.loop_tree = ttk.Treeview(root, height=3, columns=('Position', 'R15 (MΩ)', 'R60 (MΩ)', 'R600 (MΩ)',
                                                                   'R15 (MΩ) ', 'R60 (MΩ) '), show='headings')

            for col in self.loop_tree["columns"]:
                self.loop_tree.heading(col, text=col, anchor=tk.CENTER)
                self.loop_tree.column(col, width=100, anchor=tk.CENTER)

            loop_style = ttk.Style()
            loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                                 fieldbackground='white')
            loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

            self.loop_tree.tag_configure('evenrow', background='#E8E8E8')
            self.canvas.create_window(350, 460, window=self.loop_tree)

            self.label1 = tkinter.Label(self.root, text='Measurements', background='gray67')
            self.canvas.create_window(299, 420 - ((self.num - 1) * 15), window=self.label1)

            self.label2 = tkinter.Label(self.root, text='Factory', background='gray67', width=10)
            self.canvas.create_window(550, 420 - ((self.num - 1) * 15), window=self.label2)

            self.var2 = []
            self.var3 = []
            self.var4 = []
            self.var5 = []
            self.var6 = []
            # self.var7 = []

            for j in range(0, 3):
                self.var2.append(f"self.lable{j}")
                self.var3.append(f"self.var_resis{j}")
                self.var4.append(f"self.var_re_label{j}")
                self.var5.append(f"self.fac1{j}")
                self.var6.append(f"self.fac2{j}")
                # self.var7.append(f"self.fac3{j}")
            row = ['HV_E', 'LV_E', 'HV_LV']
            for i in range(0, 3):
                # resistance
                self.var2[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(200, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var2[i])
                # Set the initial value
                self.var2[i].insert(0, "0")
                self.var3[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(300, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var3[i])
                # Set the initial value
                self.var3[i].insert(0, "0")
                self.var4[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(400, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var4[i])
                # Set the initial value
                self.var4[i].insert(0, "0")
                # factory
                self.var5[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(500, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var5[i])
                # Set the initial value
                self.var5[i].insert(0, "0")
                self.var6[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(600, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var6[i])
                # Set the initial value
                self.var6[i].insert(0, "0")
                # self.var7[i] = tkinter.Entry(root, width=10, state='normal')
                # self.canvas.create_window(700,(30 * i) + 472 - ((self.num - 1) * 15),
                #                           window=self.var7[i])
                self.loop_tree.insert("", "end", values=(row[i], self.var2[i].get(), self.var3[i].get(),
                                                         self.var4[i].get(), self.var5[i].get(), self.var6[i].get()))
        scroller_widget()

    def type_test_IR(self, *args):
        # Initial value
        try:
            self.label1.destroy()
            self.label2.destroy()
            self.loop_tree.destroy()
            for u in range(0, 6):
                self.var2[u].destroy()
                self.var3[u].destroy()
                self.var4[u].destroy()
                self.var5[u].destroy()
                self.var6[u].destroy()
                self.var7[u].destroy()
        except:
            pass

        if self.To.get() == 'Winding':
            self.first_type = self.To.get()
            self.cl_insulation()
            self.la1 = tkinter.Label(self.root, text='Number of Winding')
            self.canvas.create_window(250, 100, window=self.la1)
            # Type of winding
            Si = ['Two windings', 'Three windings']
            self.S = tkinter.StringVar()
            self.S.set('-')  # default value
            self.SoW = tkinter.OptionMenu(root, self.S, *Si)
            # Se the background color of Options Menu to green
            self.SoW.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.SoW["menu"].config(bg="white")
            self.canvas.create_window(250, 130, window=self.SoW)
            self.S.trace("w", self.S_type)

        if self.To.get() == 'Core':
            self.first_type = self.To.get()
            self.cl_insulation()
            # table
            self.num = 1
            self.loop_tree = ttk.Treeview(root, height=1, columns=('R15 (MΩ)', 'R60 (MΩ)','R15 (MΩ) ', 'R60 (MΩ) '), show='headings')

            for col in self.loop_tree["columns"]:
                self.loop_tree.heading(col, text=col, anchor=tk.CENTER)
                self.loop_tree.column(col, width=100, anchor=tk.CENTER)

            loop_style = ttk.Style()
            loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                                 fieldbackground='white')
            loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

            self.loop_tree.tag_configure('evenrow', background='#E8E8E8')
            self.canvas.create_window(300, 460, window=self.loop_tree)

            self.label1 = tkinter.Label(self.root, text='Measurements', background='gray67')
            self.canvas.create_window(199, 420 - ((self.num - 1) * 15), window=self.label1)

            self.label2 = tkinter.Label(self.root, text='Factory', background='gray67', width=10)
            self.canvas.create_window(400, 420 - ((self.num - 1) * 15), window=self.label2)

            self.var2 = []
            self.var3 = []
            self.var4 = []
            self.var5 = []
            # self.var6 = []
            # self.var7 = []

            for j in range(0, 1):
                self.var2.append(f"self.lable{j}")
                self.var3.append(f"self.var_resis{j}")
                self.var4.append(f"self.var_re_label{j}")
                self.var5.append(f"self.fac1{j}")
                # self.var6.append(f"self.fac2{j}")
                # self.var7.append(f"self.fac3{j}")
            for i in range(0, self.num):
                # resistance
                self.var2[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(150, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var2[i])
                # Set the initial value
                self.var2[i].insert(0, "0")
                self.var3[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(250, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var3[i])
                # Set the initial value
                self.var3[i].insert(0, "0")
                # self.var4[i] = tkinter.Entry(root, width=10, state='normal')
                # self.canvas.create_window(350, (30 * i) + 472 - ((self.num - 1) * 15),
                #                           window=self.var4[i])
                # factory
                self.var4[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(350, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var4[i])
                # Set the initial value
                self.var4[i].insert(0, "0")
                self.var5[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(450, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var5[i])
                # Set the initial value
                self.var5[i].insert(0, "0")
                # self.var7[i] = tkinter.Entry(root, width=10, state='normal')
                # self.canvas.create_window(650, (30 * i) + 472 - ((self.num - 1) * 15),
                #                           window=self.var7[i])
                self.loop_tree.insert("", "end", values=(self.var2[i].get(), self.var3[i].get(),
                                                    self.var4[i].get(), self.var5[i].get()))
        scroller_widget()

    def run_insulation_resistance(self):
        measurement = []
        factory = []
        if self.To.get() == 'Core':
            num_winding = 1
            D = [self.var2, self.var3]
            type_of = '1'
            measurement.append(self.var2[0].get())
            self.var2[0].config(bg='white')
            measurement.append(self.var3[0].get())
            self.var3[0].config(bg='white')
            # measurement.append(self.var4[0].get())

            factory.append(self.var4[0].get())
            factory.append(self.var5[0].get())
            # factory.append(self.var7[0].get())

        if self.To.get() == 'Winding':
            D = [self.var2, self.var3, self.var4]
            type_of = '2'
            if self.SoW['text'] == 'Three windings':
                num_winding = 3
                n = 6
            if self.SoW['text'] == 'Two windings':
                num_winding = 2
                n = 3
            for t in range(0, n):
                measurement.append(self.var2[t].get())
                self.var2[0].config(bg='white')
                measurement.append(self.var3[t].get())
                self.var3[0].config(bg='white')
                measurement.append(self.var4[t].get())
                self.var4[0].config(bg='white')

                factory.append(self.var5[t].get())
                factory.append(self.var6[t].get())



        # print(type_of)
        # print(self.tem_IR.get())
        # print(infor)

        insulation_resistance_code(type_of, self.tem_IR.get(), measurement, factory,root, num_winding, D)

#//////////////////////////////////////////////////////////////////////////////////
    def noload_current_test(self):
        self.canvas.delete('all')

        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        self.click_count_1 = 1
        self.click_count = 1
        self.click_count_2 = 1
        self.click_count_3 += 1
        self.click_count_4 = 1
        self.click_count_5 = 1
        self.click_count_6 = 1
        self.click_count_7 = 1
        self.click_count_8 = 1
        self.button_type1_noload = 1
        self.button_tapNL_count = 1
        self.button_Tap_trans_NL_count = 1
        self.button_re_NL_count = 1

        if self.click_count_3 % 2 == 0:  # Even number of clicks
            image_canvas()
            self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                        command=lambda: self.browse_noload())
            self.canvas.create_window(940, 100, window=self.p)
            self.canvas.create_window(940, 125, window=self.Brows)

            canvas.create_rectangle(160, 80, 550, 150, outline="black", fill='cadet blue')
            # Type of test
            # self.name_IR = tk.Label(root, text='Type of transformer')
            # self.canvas.create_window(100, 100, window=self.name_IR)
            TNt = ['Three phase Transformer', 'Transformer bank']
            self.TN = tkinter.StringVar()
            self.TN.set(TNt[0])  # default value
            self.TNT = tkinter.OptionMenu(root, self.TN, *TNt)
            # Se the background color of Options Menu to green
            self.TNT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.TNT["menu"].config(bg="white")
            # self.canvas.create_window(100, 130, window=self.TNT)
            # Trace the variable to call the callback function on change
            self.TN.trace("w", self.type1_noload)

            # Total taps
            self.n_title = tk.Label(root, text="Total taps", bg='cadet blue')
            self.canvas.create_window(477, 105, window=self.n_title)
            self.Tap = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(477, 130, window=self.Tap)
            self.button_tap = tk.Button(root, text="Set",width=10, command=self.Extraction_Tap_NL, bg='cadet blue')
            self.canvas.create_window(600, 115, window=self.button_tap)

            # Current lower than 10mA
            self.name_IR = tk.Label(root, text='I < 10mA', bg='cadet blue')
            self.canvas.create_window(250, 100, window=self.name_IR)
            TCt = ['Yes', 'No']
            self.TC = tkinter.StringVar()
            self.TC.set(TCt[0])  # default value
            self.TCT = tkinter.OptionMenu(root, self.TC, *TCt)
            # Se the background color of Options Menu to green
            self.TCT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.TCT["menu"].config(bg="white")
            self.canvas.create_window(250, 130, window=self.TCT)

            # curve
            button_run_curve = tk.Button(root, text="Run", padx=25, command=self.curve_nocurrent)
            canvas.create_window(1380, 940, window=button_run_curve)
            self.check = ['ph1', 'ph2', 'ph3']
            self.check_name = ['name_ph1', 'name_ph2', 'name_ph3']
            for i in range(0, len(self.check)):
                # Create a variable to store the checkbox state
                self.check[i] = tk.IntVar()
                # Create a Checkbutton widget
                self.check_name[i] = tkinter.Checkbutton(root, text=self.check_name[i][5:], variable=self.check[i])
                canvas.create_window(1000, 804 + (i * 25), window=self.check_name[i])

            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_noload_current_test)
            canvas.create_window(1430, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1430, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)
            scroller_widget()

        else:  # Odd number of clicks
            self.canvas.delete('all')
            image_canvas()
            button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
            canvas.create_window(55, 15, window=button)
            button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
            canvas.create_window(180, 15, window=button1)
            button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
            canvas.create_window(310, 15, window=button2)
            button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
            canvas.create_window(430, 15, window=button3)
            button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
            canvas.create_window(555, 15, window=button4)
            button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
            canvas.create_window(673, 15, window=button5)
            button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
            canvas.create_window(790, 15, window=button6)
            button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
            canvas.create_window(920, 15, window=button7)
            button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
            canvas.create_window(1027, 15, window=button8)

    def clean_noload(self):
        self.canvas.delete('all')
        image_canvas()
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)

        self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
        self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                    command=lambda: self.browse_noload())
        self.canvas.create_window(940, 100, window=self.p)
        self.canvas.create_window(940, 125, window=self.Brows)
        canvas.create_rectangle(160, 80, 550, 150, outline="black", fill='cadet blue')
        # Type of test
        # self.name_IR = tk.Label(root, text='Type of transformer')
        # self.canvas.create_window(100, 100, window=self.name_IR)
        TNt = ['Three phase Transformer', 'Transformer bank']
        self.TN = tkinter.StringVar()
        self.TN.set(self.TNT["text"])  # default value
        self.TNT = tkinter.OptionMenu(root, self.TN, *TNt)
        # Se the background color of Options Menu to green
        self.TNT.config(bg="gray92", fg="black")
        # Set the background color of Displayed Options to Red
        self.TNT["menu"].config(bg="white")
        # self.canvas.create_window(100, 130, window=self.TNT)
        # Trace the variable to call the callback function on change
        self.TN.trace("w", self.type1_noload)

        # Total taps
        self.n_title = tk.Label(root, text="Total taps", bg='cadet blue')
        self.canvas.create_window(477, 105, window=self.n_title)
        self.Tap = tkinter.Entry(root, width=10, state='normal')
        self.canvas.create_window(477, 130, window=self.Tap)
        self.button_tap = tk.Button(root, text="Set", width=10, command=self.Extraction_Tap_NL, bg='cadet blue')
        self.canvas.create_window(600, 115, window=self.button_tap)

        # Current lower than 10mA
        self.name_IR = tk.Label(root, text='I < 10mA', bg='cadet blue')
        self.canvas.create_window(250, 100, window=self.name_IR)
        TCt = ['Yes', 'No']
        self.TC = tkinter.StringVar()
        self.TC.set(self.TCT['text'])  # default value
        self.TCT = tkinter.OptionMenu(root, self.TC, *TCt)
        # Se the background color of Options Menu to green
        self.TCT.config(bg="gray92", fg="black")
        # Set the background color of Displayed Options to Red
        self.TCT["menu"].config(bg="white")
        self.canvas.create_window(250, 130, window=self.TCT)

        # curve
        button_run_curve = tk.Button(root, text="Run", padx=25, command=self.curve_nocurrent)
        canvas.create_window(1380, 940, window=button_run_curve)
        self.check = ['ph1', 'ph2', 'ph3']
        self.check_name = ['name_ph1', 'name_ph2', 'name_ph3']
        for i in range(0, len(self.check)):
            # Create a variable to store the checkbox state
            self.check[i] = tk.IntVar()
            # Create a Checkbutton widget
            self.check_name[i] = tkinter.Checkbutton(root, text=self.check_name[i][5:], variable=self.check[i])
            canvas.create_window(1000, 804 + (i * 25), window=self.check_name[i])

        # run
        button_run = tk.Button(root, text="Run", padx=25, command=self.run_noload_current_test)
        canvas.create_window(1430, 430, window=button_run)

        # show output
        # Create a ScrolledText widget
        text_widget = ScrolledText(root, wrap='word', width=80, height=20)
        canvas.create_window(1430, 250, window=text_widget)
        # Redirect stdout to the Text widget
        sys.stdout = RedirectText(text_widget)
        scroller_widget()

    def browse_noload(self):
        filetype=[("Excel files", "*.xlsx")]
        self.Direction = filedialog.askopenfilename(filetypes=filetype)
        print(self.Direction)
        # Read the Excel file
        df = pd.read_excel(self.Direction, header=None)
        df = np.array(df)
        for i in range(0,self.n):
            self.var2[i].delete(0, tk.END)
            self.var2[i].insert(0, df[i][0])
            self.var3[i].delete(0, tk.END)
            self.var3[i].insert(0, df[i][1])
            self.var4[i].delete(0, tk.END)
            self.var4[i].insert(0, df[i][2])

    def Extraction_Tap_NL(self):

            if self.TN.get() == 'Three phase Transformer':
                self.n = int(self.Tap.get())
                self.clean_noload()
                self.Tap.insert(0, self.n)
                # table
                loop_tree = ttk.Treeview(root, height=self.n,columns=('Tap', 'U', 'V', 'W'),
                                            show='headings')

                for col in loop_tree["columns"]:
                    loop_tree.heading(col, text=col, anchor=tk.CENTER)
                    loop_tree.column(col, width=100, anchor=tk.CENTER)

                loop_style = ttk.Style()
                loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                                        fieldbackground='white')
                loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

                loop_tree.tag_configure('evenrow', background='#E8E8E8')
                self.canvas.create_window(350, 560, window=loop_tree)

                self.label = tkinter.Label(self.root, text='Current', background='gray67', width=15)
                self.canvas.create_window(350, 520 - ((self.n - 1) * 15), window=self.label)

                self.var2 = []
                self.var3 = []
                self.var4 = []
                for j in range(0, self.n):
                    self.var2.append(f"self.lable{j}")
                    self.var3.append(f"self.var_resis{j}")
                    self.var4.append(f"self.var_re_label{j}")

                for i in range(0, self.n):
                    # resistance
                    self.var2[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(300, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var2[i])
                    # Set the initial value
                    self.var2[i].insert(0, "0")
                    self.var3[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(400, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var3[i])
                    # Set the initial value
                    self.var3[i].insert(0, "0")
                    self.var4[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(500, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var4[i])
                    # Set the initial value
                    self.var4[i].insert(0, "0")

                    loop_tree.insert("", "end", values=(f'{i + 1}', self.var2[i].get(), self.var3[i].get(),
                                                           self.var4[i].get()))


            if self.TN.get() == 'Transformer bank':
                self.n = int(self.Tap.get())
                self.clean_noload()
                # table
                loop_tree = ttk.Treeview(root, height=self.n, columns=('Tap', 'U', 'V', 'W',
                                                                       'U ', 'V ', 'W ',' U', ' V', ' W'), show='headings')

                for col in loop_tree["columns"]:
                    loop_tree.heading(col, text=col, anchor=tk.CENTER)
                    loop_tree.column(col, width=100, anchor=tk.CENTER)

                loop_style = ttk.Style()
                loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                                     fieldbackground='white')
                loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

                loop_tree.tag_configure('evenrow', background='#E8E8E8')
                self.canvas.create_window(550, 560, window=loop_tree)

                self.label = tkinter.Label(self.root, text='Current\n Tranformer1', background='gray67', width=15)
                self.canvas.create_window(300, 515 - ((self.n - 1) * 15), window=self.label)
                self.label = tkinter.Label(self.root, text='Current\n Tranformer2', background='gray67', width=15)
                self.canvas.create_window(600, 515 - ((self.n - 1) * 15), window=self.label)
                self.label = tkinter.Label(self.root, text='Current\n Tranformer3', background='gray67', width=15)
                self.canvas.create_window(900, 515 - ((self.n - 1) * 15), window=self.label)

                self.var2 = []
                self.var3 = []
                self.var4 = []
                self.var2_1 = []
                self.var3_1 = []
                self.var4_1 = []
                self.var2_2 = []
                self.var3_2 = []
                self.var4_2 = []
                for j in range(0, self.n):
                    self.var2.append(f"self.lable{j}")
                    self.var3.append(f"self.var_resis{j}")
                    self.var4.append(f"self.var_re_label{j}")
                    self.var2_1.append(f"self1.lable{j}")
                    self.var3_1.append(f"self1.var_resis{j}")
                    self.var4_1.append(f"self1.var_re_label{j}")
                    self.var2_2.append(f"self2.lable{j}")
                    self.var3_2.append(f"self2.var_resis{j}")
                    self.var4_2.append(f"self2.var_re_label{j}")

                for i in range(0, self.n):
                    # resistance
                    self.var2[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(200, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var2[i])
                    # Set the initial value
                    self.var2[i].insert(0, "0")
                    self.var3[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(300, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var3[i])
                    # Set the initial value
                    self.var3[i].insert(0, "0")
                    self.var4[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(400, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var4[i])
                    # Set the initial value
                    self.var4[i].insert(0, "0")
                    self.var2_1[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(500, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var2_1[i])
                    # Set the initial value
                    self.var2_1[i].insert(0, "0")
                    self.var3_1[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(600, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var3_1[i])
                    # Set the initial value
                    self.var3_1[i].insert(0, "0")
                    self.var4_1[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(700, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var4_1[i])
                    # Set the initial value
                    self.var4_1[i].insert(0, "0")
                    self.var2_2[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(800, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var2_2[i])
                    # Set the initial value
                    self.var2_2[i].insert(0, "0")
                    self.var3_2[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(900, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var3_2[i])
                    # Set the initial value
                    self.var3_2[i].insert(0, "0")
                    self.var4_2[i] = tkinter.Entry(root, width=10, state='normal')
                    self.canvas.create_window(1000, (30 * i) + 572 - ((self.n - 1) * 15),
                                              window=self.var4_2[i])
                    # Set the initial value
                    self.var4_2[i].insert(0, "0")
                    loop_tree.insert("", "end", values=(f'{i + 1}', self.var2[i].get(), self.var3[i].get(),
                                                        self.var4[i].get(), self.var2_1[i].get(), self.var3_1[i].get(),
                                                        self.var4_1[i].get(), self.var2_2[i].get(), self.var3_2[i].get(),
                                                        self.var4_2[i].get()))
            scroller_widget()

    def type1_noload(self,*args):

        try:
            for u in range(0, self.n):
                self.var_resis[u].destroy()
                self.var_re_label[u].destroy()
            self.button_ree.destroy()
            self.label_2.destroy()

        except:
            pass
        try:
            for u in range(self.n, self.n * self.numbertrans):
                self.var_resis[u].destroy()
                self.var_re_label[u].destroy()
        except:
            pass
        try:
            self.button_re.destroy()
            for i in range(0, self.numbertrans):
                self.lable_cu[i].destroy()

        except:
            pass
        try:
            self.Tap_trans.destroy()
            self.button_tap_trans.destroy()
        except:  pass
        scroller_widget()

    def Extraction_Tap_trans_NL(self):

        self.button_Tap_trans_NL_count += 1
        if self.button_Tap_trans_NL_count % 2 == 0:
            self.Tap_trans.config(state="normal")
        else:
            self.Tap_trans.config(state="readonly")
        scroller_widget()

    def tarns_noload(self,*args):

        self.var_resis = tkinter.Entry(root, width=30, state='normal')
        self.canvas.create_window(460, (30 * i) + 200, window=self.var_resis[i])
        scroller_widget()

    def curve_nocurrent(self):

        res_ph1 = []
        res_ph2 = []
        res_ph3 = []
        # res_F1 = []
        # res_F2 = []
        # res_F3 = []
        t = range(1,int(self.n)+1)

        # if self.lW['text'] == 'First winding':
        for i in range(0,self.n):
            res_ph1.append(float(self.var2[i].get()))
            res_ph2.append(float(self.var3[i].get()))
            res_ph3.append(float(self.var4[i].get()))
            # res_F1.append(float(self.var5[i].get()))
            # res_F2.append(float(self.var6[i].get()))
            # res_F3.append(float(self.var7[i].get()))

        # Plotting the curves
        figure = Figure(figsize=(6, 4), dpi=100)
        axes = figure.add_subplot()
        if self.check[0].get() == 1:
            axes.plot(t, self.I_Three[:,0], label='ph1', marker='o')
        if self.check[1].get() == 1:
            axes.plot(t, self.I_Three[:,1], label='ph2', marker='x')
        if self.check[2].get() == 1:
            axes.plot(t,self.I_Three[:,2], label='ph3', marker='s')
        #     if self.check[3].get() == 1:
        #         axes.plot(t, res_F1, label='Factory (ph1)', marker='s')
        #     if self.check[4].get() == 1:
        #         axes.plot(t, res_F2, label='Factory (ph2)', marker='s')
        #     if self.check[5].get() == 1:
        #         axes.plot(t, res_F3, label='Factory (ph3)', marker='s')
        # except: pass
        # # Adding labels and title
        # plt.xlabel('Tap')
        # plt.ylabel('Resistance')
        # plt.title('Compare curve')
        # plt.legend()
        # # Display the plot
        # plt.show()
        # Create a figure

        # Add legend
        axes.legend(loc='upper right')

        # Create FigureCanvasTkAgg object
        figure_canvas = FigureCanvasTkAgg(figure, root)
        figure_widget = figure_canvas.get_tk_widget()
        self.canvas.create_window(1370,700, window=figure_widget)

        # Create the toolbar
        toolbar = NavigationToolbar2Tk(figure_canvas, root)
        toolbar.update()
        self.canvas.create_window(1370,480, window=toolbar)

    def run_noload_current_test(self):

        if self.TN.get() == 'Transformer bank':
            value_current = np.zeros((self.n,9))
            for j in range(0,self.n):
                value_current[j][0] = float(self.var2[j].get())
                value_current[j][1] = float(self.var3[j].get())
                value_current[j][2] = float(self.var4[j].get())
                value_current[j][3] = float(self.var2_1[j].get())
                value_current[j][4] = float(self.var3_1[j].get())
                value_current[j][5] = float(self.var4_1[j].get())
                value_current[j][6] = float(self.var2_2[j].get())
                value_current[j][7] = float(self.var3_2[j].get())
                value_current[j][8] = float(self.var4_2[j].get())
        else:
            D = [self.var2, self.var3, self.var4]
            value_current = np.zeros((self.n, 3))
            for j in range(0, self.n):
                value_current[j][0] = float(self.var2[j].get())
                self.var2[j].config(bg='white')
                value_current[j][1] = float(self.var3[j].get())
                self.var3[j].config(bg='white')
                value_current[j][2] = float(self.var4[j].get())
                self.var4[j].config(bg='white')

        self.I_Three = noload_current_test_code(self.TN.get(),self.TC.get(),self.n,value_current,D)

#//////////////////////////////////////////////////////////////////////////////////

    def Flux_test(self):
        self.canvas.delete('all')
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        self.click_count_1 = 1
        self.click_count = 1
        self.click_count_2 = 1
        self.click_count_3 = 1
        self.click_count_4 += 1
        self.click_count_5 = 1
        self.click_count_6 = 1
        self.click_count_7 = 1
        self.click_count_8 = 1

        if self.click_count_4 % 2 == 0:  # Even number of clicks
            image_canvas()
            self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                        command=lambda: self.browse_Flux())
            self.canvas.create_window(940, 100, window=self.p)
            self.canvas.create_window(940, 125, window=self.Brows)
            # table
            self.num = 9
            self.loop_tree = ttk.Treeview(root, height=9, columns=('Tap', '1U-N', '1V-N', '1W-N',
                                                                   '2U-N', '2V-N', '2W-N', 'sum(HV)' , 'diff(%)'), show='headings')
            for col in self.loop_tree["columns"]:
                self.loop_tree.heading(col, text=col, anchor=tk.CENTER)
                self.loop_tree.column(col, width=100, anchor=tk.CENTER)

            loop_style = ttk.Style()
            loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                                 fieldbackground='white')
            loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

            self.loop_tree.tag_configure('evenrow', background='#E8E8E8')
            self.canvas.create_window(500, 460, window=self.loop_tree)

            # self.label1 = tkinter.Label(self.root, text='Measurements', background='gray67')
            # self.canvas.create_window(299, 420 - ((self.num - 1) * 15), window=self.label1)
            #
            # self.label2 = tkinter.Label(self.root, text='Factory', background='gray67', width=10)
            # self.canvas.create_window(600, 420 - ((self.num - 1) * 15), window=self.label2)

            self.var2 = []
            self.var3 = []
            self.var4 = []
            self.var5 = []
            self.var6 = []
            self.var7 = []
            self.var8 = []
            self.var9 = []

            for j in range(0, 9):
                self.var2.append(f"self.lable{j}")
                self.var3.append(f"self.var_resis{j}")
                self.var4.append(f"self.var_re_label{j}")
                self.var5.append(f"self.fac1{j}")
                self.var6.append(f"self.fac2{j}")
                self.var7.append(f"self.fac3{j}")
                self.var8.append(f"self.fac3{j}")
                self.var9.append(f"self.fac3{j}")
            row = ['1', '1', '1','10', '10', '10', '19', '19', '19']
            for i in range(0, self.num):
                # resistance
                self.var2[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(200, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var2[i])
                # Set the initial value
                self.var2[i].insert(0, "0")
                self.var3[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(300, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var3[i])
                # Set the initial value
                self.var3[i].insert(0, "0")
                self.var4[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(400, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var4[i])
                # Set the initial value
                self.var4[i].insert(0, "0")
                # factory
                self.var5[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(500, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var5[i])
                # Set the initial value
                self.var5[i].insert(0, "0")
                self.var6[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(600, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var6[i])
                # Set the initial value
                self.var6[i].insert(0, "0")
                self.var7[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(700, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var7[i])
                # Set the initial value
                self.var7[i].insert(0, "0")
                self.var8[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(800, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var8[i])
                # Set the initial value
                # self.var8[i].insert(0, "0")
                self.var9[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(900, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var9[i])
                # Set the initial value
                # self.var9[i].insert(0, "0")
                self.loop_tree.insert("", "end", values=(row[i], self.var2[i].get(), self.var3[i].get(),
                                                         self.var4[i].get(), self.var5[i].get(), self.var6[i].get(),
                                                         self.var7[i].get()))
            for k in range(0,9):
                if k % 3 ==0:
                    self.var2[k].config(background='cadet blue')
                    self.var3[k+1].config(background='cadet blue')
                    self.var4[k+2].config(background='cadet blue')
            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_Flux_test)
            canvas.create_window(1430, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1430, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)
            scroller_widget()

        else:  # Odd number of clicks
            self.canvas.delete('all')
            image_canvas()
            button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
            canvas.create_window(55, 15, window=button)
            button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
            canvas.create_window(180, 15, window=button1)
            button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
            canvas.create_window(310, 15, window=button2)
            button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
            canvas.create_window(430, 15, window=button3)
            button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
            canvas.create_window(555, 15, window=button4)
            button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
            canvas.create_window(673, 15, window=button5)
            button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
            canvas.create_window(790, 15, window=button6)
            button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
            canvas.create_window(920, 15, window=button7)
            button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
            canvas.create_window(1027, 15, window=button8)

    def browse_Flux(self):
        filetype = [("Excel files", "*.xlsx")]
        self.Direction = filedialog.askopenfilename(filetypes=filetype)
        print(self.Direction)
        # Read the Excel file
        df = pd.read_excel(self.Direction, header=None)
        df = np.array(df)
        for i in range(0, 9):
            self.var2[i].delete(0, tk.END)
            self.var2[i].insert(0, df[i][0])
            self.var3[i].delete(0, tk.END)
            self.var3[i].insert(0, df[i][1])
            self.var4[i].delete(0, tk.END)
            self.var4[i].insert(0, df[i][2])
            self.var5[i].delete(0, tk.END)
            self.var5[i].insert(0, df[i][3])
            self.var6[i].delete(0, tk.END)
            self.var6[i].insert(0, df[i][4])
            self.var7[i].delete(0, tk.END)
            self.var7[i].insert(0, df[i][5])

    def run_Flux_test(self):
        value_voltage = np.zeros((self.num, 6))
        D = [self.var2, self.var3, self.var4,self.var5, self.var6, self.var7]

        for j in range(0, self.num):
            value_voltage[j][0] = float(self.var2[j].get())
            self.var2[j].config(bg = 'white')
            value_voltage[j][1] = float(self.var3[j].get())
            self.var3[j].config(bg='white')
            value_voltage[j][2] = float(self.var4[j].get())
            self.var4[j].config(bg='white')
            value_voltage[j][3] = float(self.var5[j].get())
            self.var5[j].config(bg='white')
            value_voltage[j][4] = float(self.var6[j].get())
            self.var6[j].config(bg='white')
            value_voltage[j][5] = float(self.var7[j].get())
            self.var7[j].config(bg='white')
        for k in range(0, 9):
            if k % 3 == 0:
                self.var2[k].config(background='cadet blue')
                self.var3[k + 1].config(background='cadet blue')
                self.var4[k + 2].config(background='cadet blue')
        # print(value_voltage)
        Flux_test_code(value_voltage,self.var8,self.var9,D)

#//////////////////////////////////////////////////////////////////////////////////

    def Rate_test(self):
        self.canvas.delete('all')

        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        self.click_count_1 = 1
        self.click_count = 1
        self.click_count_2 = 1
        self.click_count_3 = 1
        self.click_count_4 = 1
        self.click_count_5 += 1
        self.click_count_6 = 1
        self.click_count_7 = 1
        self.click_count_8 = 1

        if self.click_count_5 % 2 == 0:  # Even number of clicks
            self.bg_img = image_canvas()
            canvas.create_rectangle(170, 60, 820, 120, outline="black", fill='cadet blue')
            self.p = tk.Label(root, text="", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue', command=lambda: self.browse())
            # number of winding
            self.button_tem = tk.Label(root, text="Number of winding", bg='cadet blue')
            self.canvas.create_window(725, 75, window=self.button_tem)
            a = ['Two windings', 'Three windings']
            self.ao = tkinter.StringVar()
            self.ao.set(a[0])  # default value
            self.la = tkinter.OptionMenu(root, self.ao, *a)
            # Se the background color of Options Menu to green
            self.la.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.la["menu"].config(bg="white")
            self.canvas.create_window(725, 100, window=self.la)
            self.ao.trace("w", self.type_rate)

            # Total taps
            self.n_title = tk.Label(root, text="Total taps", bg='cadet blue')
            self.canvas.create_window(517, 75, window=self.n_title)
            self.Tap = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(517, 100, window=self.Tap)
            self.button_tap = tk.Button(root, text="Set", width=10, bg='cadet blue', command=self.Extraction_rate_Tap)
            self.canvas.create_window(880, 92, window=self.button_tap)

            # curve
            button_run_curve = tk.Button(root, text="Run", padx=25, command=self.curve_rate)
            canvas.create_window(1380, 940, window=button_run_curve)
            self.check = ['ph1', 'ph2', 'ph3', 'Factory (ph1)', 'Factory (ph2)', 'Factory (ph3)']
            self.check_name = ['name_  1U/2U', 'name_  1V/2V', 'name_1W/2W', 'name_  Factory (1U/2U)',
                               'name_  Factory (1V/2V)', 'name_Factory (1W/2W)']
            for i in range(0, len(self.check)):
                # Create a variable to store the checkbox state
                self.check[i] = tk.IntVar()
                # Create a Checkbutton widget
                self.check_name[i] = tkinter.Checkbutton(root, text=self.check_name[i][5:], variable=self.check[i])

                if i >= 3:
                    canvas.create_window(1024, 804 + (i * 25), window=self.check_name[i])
                else:
                    canvas.create_window(1000, 804 + (i * 25), window=self.check_name[i])

            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_voltage_rate_test)
            canvas.create_window(1380, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1380, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)
            scroller_widget()

        else:  # Odd number of clicks
            self.canvas.delete('all')
            image_canvas()
            button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
            canvas.create_window(55, 15, window=button)
            button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
            canvas.create_window(180, 15, window=button1)
            button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
            canvas.create_window(310, 15, window=button2)
            button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
            canvas.create_window(430, 15, window=button3)
            button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
            canvas.create_window(555, 15, window=button4)
            button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
            canvas.create_window(673, 15, window=button5)
            button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
            canvas.create_window(790, 15, window=button6)
            button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
            canvas.create_window(920, 15, window=button7)
            button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
            canvas.create_window(1027, 15, window=button8)

    def clean2_rate(self):
        self.canvas.delete('all')
        image_canvas()
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        canvas.create_rectangle(170, 60, 820, 120, outline="black", fill='cadet blue')
        scroller_widget()

        # number of winding
        self.button_tem = tk.Label(root, text="Number of winding", bg='cadet blue')
        self.canvas.create_window(725, 75, window=self.button_tem)
        a = ['Two windings', 'Three windings']
        self.ao = tkinter.StringVar()
        self.ao.set(self.la['text'])  # default value
        self.la = tkinter.OptionMenu(root, self.ao, *a)
        # Se the background color of Options Menu to green
        self.la.config(bg="gray92", fg="black")
        # Set the background color of Displayed Options to Red
        self.la["menu"].config(bg="white")
        self.canvas.create_window(725, 100, window=self.la)
        self.ao.trace("w", self.type_rate)

        # Total taps
        self.n_title = tk.Label(root, text="Total taps", bg='cadet blue')
        self.canvas.create_window(517, 75, window=self.n_title)
        self.Tap = tkinter.Entry(root, width=10, state='normal')
        self.canvas.create_window(517, 100, window=self.Tap)
        self.button_tap = tk.Button(root, text="Set", width=10, bg='cadet blue', command=self.Extraction_rate_Tap)
        self.canvas.create_window(880, 92, window=self.button_tap)

        # curve
        button_run_curve = tk.Button(root, text="Run", padx=25, command=self.curve_rate)
        canvas.create_window(1380, 940, window=button_run_curve)
        self.check = ['ph1', 'ph2', 'ph3', 'Factory (ph1)', 'Factory (ph2)', 'Factory (ph3)']
        self.check_name = ['name_  1U/2U', 'name_  1V/2V', 'name_1W/2W', 'name_  Factory (1U/2U)',
                           'name_  Factory (1V/2V)', 'name_Factory (1W/2W)']
        for i in range(0, len(self.check)):
            # Create a variable to store the checkbox state
            self.check[i] = tk.IntVar()
            # Create a Checkbutton widget
            self.check_name[i] = tkinter.Checkbutton(root, text=self.check_name[i][5:], variable=self.check[i])

            if i >= 3:
                canvas.create_window(1024, 804 + (i * 25), window=self.check_name[i])
            else:
                canvas.create_window(1000, 804 + (i * 25), window=self.check_name[i])

        # run
        button_run = tk.Button(root, text="Run", padx=25, command=self.run_voltage_rate_test)
        canvas.create_window(1380, 430, window=button_run)

        # show output
        # Create a ScrolledText widget
        text_widget = ScrolledText(root, wrap='word', width=80, height=20)
        canvas.create_window(1380, 250, window=text_widget)
        # Redirect stdout to the Text widget
        sys.stdout = RedirectText(text_widget)
        if self.la['text'] == 'Three windings':
            # HV
            self.button_tem = tk.Label(root, text="HV State", bg='cadet blue')
            self.canvas.create_window(245, 75, window=self.button_tem)
            self.HVt = ['-', 'On load', 'Off load']
            self.HV = tkinter.StringVar()
            self.HV.set(self.HVt[0])  # default value
            self.HVa = tkinter.OptionMenu(root, self.HV, *self.HVt)
            # Se the background color of Options Menu to green
            self.HVa.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.HVa["menu"].config(bg="white")
            self.canvas.create_window(245, 100, window=self.HVa)
            self.HV.trace("w", self.v_rate)
            # LV
            self.button_tem = tk.Label(root, text="MV State", bg='cadet blue')
            self.canvas.create_window(370, 75, window=self.button_tem)
            self.LVt = ['-', 'On load', 'Off load']
            self.LV = tkinter.StringVar()
            self.LV.set(self.LVt[0])  # default value
            self.LVa = tkinter.OptionMenu(root, self.LV, *self.LVt)
            # Se the background color of Options Menu to green
            self.LVa.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.LVa["menu"].config(bg="white")
            self.canvas.create_window(370, 100, window=self.LVa)
            self.LV.trace("w", self.v_rate)
            self.v_rate()

    def clean_rate(self):
        self.canvas.delete('all')
        if self.la['text'] == 'Three windings' and self.n > 7:
            self.bg_img = self.bg_img.resize((1920,1000+(self.n*40)))
            bg = ImageTk.PhotoImage(self.bg_img)
            canvas.create_image(0, 0, image=bg, anchor=tkinter.NW)
            # Keep a reference to the image
            root.image = bg
            root.update()
        else: image_canvas()
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        canvas.create_rectangle(170, 60, 820, 120, outline="black", fill='cadet blue')
        scroller_widget()

        # number of winding
        self.button_tem = tk.Label(root, text="Number of winding", bg='cadet blue')
        self.canvas.create_window(725, 75, window=self.button_tem)
        a = ['Two windings', 'Three windings']
        self.ao = tkinter.StringVar()
        self.ao.set(self.la['text'])  # default value
        self.la = tkinter.OptionMenu(root, self.ao, *a)
        # Se the background color of Options Menu to green
        self.la.config(bg="gray92", fg="black")
        # Set the background color of Displayed Options to Red
        self.la["menu"].config(bg="white")
        self.canvas.create_window(725, 100, window=self.la)
        self.ao.trace("w", self.type_rate)

        # Total taps
        self.n_title = tk.Label(root, text="Total taps", bg='cadet blue')
        self.canvas.create_window(517, 75, window=self.n_title)
        self.Tap = tkinter.Entry(root, width=10, state='normal')
        self.canvas.create_window(517, 100, window=self.Tap)
        self.button_tap = tk.Button(root, text="Set", width=10, bg='cadet blue', command=self.Extraction_rate_Tap)
        self.canvas.create_window(880, 92, window=self.button_tap)

        # curve
        button_run_curve = tk.Button(root, text="Run", padx=25, command=self.curve_rate)
        canvas.create_window(1380, 940, window=button_run_curve)
        self.check = ['ph1', 'ph2', 'ph3', 'Factory (ph1)', 'Factory (ph2)', 'Factory (ph3)']
        self.check_name = ['name_  1U/2U', 'name_  1V/2V', 'name_1W/2W', 'name_  Factory (1U/2U)',
                           'name_  Factory (1V/2V)', 'name_Factory (1W/2W)']
        for i in range(0, len(self.check)):
            # Create a variable to store the checkbox state
            self.check[i] = tk.IntVar()
            # Create a Checkbutton widget
            self.check_name[i] = tkinter.Checkbutton(root, text=self.check_name[i][5:], variable=self.check[i])

            if i >= 3:
                canvas.create_window(1024, 804 + (i * 25), window=self.check_name[i])
            else:
                canvas.create_window(1000, 804 + (i * 25), window=self.check_name[i])

        # run
        button_run = tk.Button(root, text="Run", padx=25, command=self.run_voltage_rate_test)
        canvas.create_window(1380, 430, window=button_run)

        # show output
        # Create a ScrolledText widget
        text_widget = ScrolledText(root, wrap='word', width=80, height=20)
        canvas.create_window(1380, 250, window=text_widget)
        # Redirect stdout to the Text widget
        sys.stdout = RedirectText(text_widget)
        if self.la['text'] == 'Three windings':
            # HV
            self.button_tem = tk.Label(root, text="HV State", bg='cadet blue')
            self.canvas.create_window(245, 75, window=self.button_tem)
            self.HVt = ['-', 'On load', 'Off load']
            self.HV = tkinter.StringVar()
            self.HV.set(self.HVt[0])  # default value
            try:
                self.HV.set(self.HVa['text'])
            except:pass
            self.HVa = tkinter.OptionMenu(root, self.HV, *self.HVt)
            # Se the background color of Options Menu to green
            self.HVa.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.HVa["menu"].config(bg="white")
            self.canvas.create_window(245, 100, window=self.HVa)
            self.HV.trace("w", self.v_rate)
            # LV
            self.button_tem = tk.Label(root, text="MV State", bg='cadet blue')
            self.canvas.create_window(370, 75, window=self.button_tem)
            self.LVt = ['-', 'On load', 'Off load']
            self.LV = tkinter.StringVar()
            self.LV.set(self.LVt[0])  # default value
            try:
                self.LV.set(self.LVa['text'])
            except:pass
            self.LVa = tkinter.OptionMenu(root, self.LV, *self.LVt)
            # Se the background color of Options Menu to green
            self.LVa.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.LVa["menu"].config(bg="white")
            self.canvas.create_window(370, 100, window=self.LVa)
            self.LV.trace("w", self.v_rate)
            self.v_rate()

    def type_rate(self,*args):
        if self.la['text'] == 'Three windings':
            self.clean2_rate()
            self.canvas.create_window(1400, 290, window=self.n_title)
            self.canvas.create_window(1400, 290, window=self.Tap)
        if self.la['text'] == 'Two windings':
            self.clean_rate()
        scroller_widget()

    def v_rate(self,*args):
        try:
            self.V_tem.destroy()
            self.V_Tap.destroy()
        except: pass
        self.name_t = []
        self.canvas.create_window(880, 130, window=self.button_tap)
        canvas.create_rectangle(170, 60, 820, 200, outline="black", fill='cadet blue')
        self.V_tem = tk.Label(root, text="", bg='cadet blue')
        self.V_Tap = tkinter.Entry(root, width=10, state='normal')
        try:
            self.V_Tap.insert(0, self.Fix_v)
        except:
            pass

        if self.HVa['text'] == 'On load' and self.LVa['text'] != 'On load' :
            self.canvas.create_window(245, 145, window=self.n_title)
            self.canvas.create_window(245, 170, window=self.Tap)
            self.name_t.append('HV-MV')
            self.name_t.append('HV-LV')

        if self.HVa['text'] == 'Off load' and self.LVa['text'] != 'Off load':
            self.V_tem.config(text="Fix Tap", bg='cadet blue')
            self.canvas.create_window(245, 145, window=self.V_tem)
            self.canvas.create_window(245, 170, window=self.V_Tap)

        if self.LVa['text'] == 'On load'and self.HVa['text'] != 'On load':
            self.canvas.create_window(370, 145, window=self.n_title)
            self.canvas.create_window(370, 170, window=self.Tap)
            self.name_t.append('MV-HV')
            self.name_t.append('MV-LV')

        if self.LVa['text'] == 'Off load' and self.HVa['text'] != 'Off load':
            self.V_tem.config(text="Fix Tap", bg='cadet blue')
            self.canvas.create_window(370, 145, window=self.V_tem)
            self.canvas.create_window(370, 170, window=self.V_Tap)
        scroller_widget()

    def browse_rate(self,*args):
        if self.lb['text'] == 'Table1':
            filetype = [("Excel files", "*.xlsx")]
            self.Direction = filedialog.askopenfilename(filetypes=filetype)
            print(self.Direction)
            # Read the Excel file
            df = pd.read_excel(self.Direction, header=None)
            df = np.array(df)
            for i in range(0, self.n):
                self.var2[i].delete(0, tk.END)
                self.var2[i].insert(0, df[i][0])
                self.var3[i].delete(0, tk.END)
                self.var3[i].insert(0, df[i][1])
                self.var4[i].delete(0, tk.END)
                self.var4[i].insert(0, df[i][2])
                self.var5[i].delete(0, tk.END)
                self.var5[i].insert(0, df[i][3])
                self.var6[i].delete(0, tk.END)
                self.var6[i].insert(0, df[i][4])
                self.var7[i].delete(0, tk.END)
                self.var7[i].insert(0, df[i][5])

        if self.lb['text'] == 'Table2':
            filetype = [("Excel files", "*.xlsx")]
            self.Direction = filedialog.askopenfilename(filetypes=filetype)
            print(self.Direction)
            # Read the Excel file
            df = pd.read_excel(self.Direction, header=None)
            df = np.array(df)
            for i in range(0, self.n):
                self.var2_1[i].delete(0, tk.END)
                self.var2_1[i].insert(0, df[i][0])
                self.var3_1[i].delete(0, tk.END)
                self.var3_1[i].insert(0, df[i][1])
                self.var4_1[i].delete(0, tk.END)
                self.var4_1[i].insert(0, df[i][2])
                self.var5_1[i].delete(0, tk.END)
                self.var5_1[i].insert(0, df[i][3])
                self.var6_1[i].delete(0, tk.END)
                self.var6_1[i].insert(0, df[i][4])
                self.var7_1[i].delete(0, tk.END)
                self.var7_1[i].insert(0, df[i][5])

    def Extraction_rate_Tap(self):
            if self.la['text'] == 'Three windings':
                self.Fix_v = self.V_Tap.get()
                b = ['Table1', 'Table2']
            else:
                b = ['Table1']

            self.n = int(self.Tap.get())
            self.num = self.n
            loop_tree = ["tree1", "tree2"]
            N = ['1','2']
            loop_style = ["style1", "style2"]
            loop_name = ['POWER TRANS(HV)', 'POWER TRANS(LV)', 'NOTRAL TRANS']
            self.clean_rate()

            if self.la['text'] == 'Three windings':
                ta = ['Table1', 'Table2']
                self.p = tk.Label(root, text="choose Table", bg='gray')
                self.canvas.create_window(1011, 955, window=self.p)
                self.tao = tkinter.StringVar()
                self.tao.set('Curve')  # default value
                self.lta = tkinter.OptionMenu(root, self.tao, *ta)
                # Se the background color of Options Menu to green
                self.lta.config(bg='gray', fg="black", activebackground='gray')
                # Set the background color of Displayed Options to Red
                self.lta["menu"].config(bg='white')
                self.canvas.create_window(1011, 980, window=self.lta)

            self.p = tk.Label(root, text="choose file for upload", bg='cadet blue')
            self.canvas.create_window(990, 65, window=self.p)
            self.bo = tkinter.StringVar()
            self.bo.set('Browser')  # default value
            self.lb = tkinter.OptionMenu(root, self.bo, *b)
            # Se the background color of Options Menu to green
            self.lb.config(bg='cadet blue', fg="black",activebackground='cadet blue')
            # Set the background color of Displayed Options to Red
            self.lb["menu"].config(bg='white')
            self.canvas.create_window(990, 92, window=self.lb)
            self.bo.trace("w", self.browse_rate)

            self.Tap.insert(0, self.n)
            x = 0
            y = 100
            for G in range(0,2):
                if G == 1:
                    if self.la['text'] == 'Two windings':
                        break
                if G != 0:
                    y = (G * (200 + (self.n*15))) + ((self.n - 1)*15)
                if self.la['text'] == 'Three windings':
                    N[G] = tk.Label(root, text=self.name_t[G], bg='cadet blue', padx=30)
                    self.canvas.create_window(x + 100, y + 420 - ((self.num - 1) * 15), window=N[G])

                # table
                loop_tree[G] = ttk.Treeview(root, height=self.num, columns=('Tap','1U/2U', '1V/2V', '1W/2W', '1U/2U ',
                                                                            '1V/2V ', '1W/2W '), show='headings')

                for col in loop_tree[G]["columns"]:
                    loop_tree[G].heading(col, text=col, anchor=tk.CENTER)
                    loop_tree[G].column(col, width=100, anchor=tk.CENTER)

                loop_style[G] = ttk.Style()
                loop_style[G].configure('Treeview', background='gray', foreground='black', rowheight=30, fieldbackground='white')
                loop_style[G].map('Treeview', background=[('selected', '#d9d9d9')])

                loop_tree[G].tag_configure('evenrow', background='#E8E8E8')
                self.canvas.create_window(x + 400, y + 460, window=loop_tree[G])

                self.label = tkinter.Label(self.root, text= loop_name[G], background='gray67')
                self.canvas.create_window(x + 299, y + 420 - ((self.num - 1) * 15), window=self.label)

                self.label = tkinter.Label(self.root, text='Factory', background='gray67',width=15)
                self.canvas.create_window(x + 600, y + 420 - ((self.num - 1) * 15), window=self.label)

                if G == 0:
                    self.var2 = []
                    self.var3 = []
                    self.var4 = []
                    self.var5 = []
                    self.var6 = []
                    self.var7 = []
                    for j in range(0, self.num):
                        self.var2.append(f"self.lable{j}")
                        self.var3.append(f"self.var_resis{j}")
                        self.var4.append(f"self.var_re_label{j}")
                        self.var5.append(f"self.fac1{j}")
                        self.var6.append(f"self.fac2{j}")
                        self.var7.append(f"self.fac3{j}")

                    for i in range(0, self.num):
                        # resistance
                        self.var2[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(200 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var2[i])
                        # Set the initial value
                        self.var2[i].insert(0, "0")
                        self.var3[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(300 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var3[i])
                        # Set the initial value
                        self.var3[i].insert(0, "0")
                        self.var4[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(400 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var4[i])
                        # Set the initial value
                        self.var4[i].insert(0, "0")
                        # factory
                        self.var5[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(500 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var5[i])
                        # Set the initial value
                        self.var5[i].insert(0, "0")
                        self.var6[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(600 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var6[i])
                        # Set the initial value
                        self.var6[i].insert(0, "0")
                        self.var7[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(700 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var7[i])
                        # Set the initial value
                        self.var7[i].insert(0, "0")
                        loop_tree[G].insert("", "end", values=(f'{i + 1}', self.var2[i].get(), self.var3[i].get(),
                                                            self.var4[i].get(), self.var5[i].get(),self.var6[i].get(),
                                                               self.var7[i].get()))
                if G == 1:
                    self.var2_1 = []
                    self.var3_1 = []
                    self.var4_1 = []
                    self.var5_1 = []
                    self.var6_1 = []
                    self.var7_1 = []
                    for j in range(0, self.num):
                        self.var2_1.append(f"self.lable{j}")
                        self.var3_1.append(f"self.var_resis{j}")
                        self.var4_1.append(f"self.var_re_label{j}")
                        self.var5_1.append(f"self.fac1{j}")
                        self.var6_1.append(f"self.fac2{j}")
                        self.var7_1.append(f"self.fac3{j}")

                    for i in range(0, self.num):
                        # resistance
                        self.var2_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(200 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var2_1[i])
                        # Set the initial value
                        self.var2_1[i].insert(0, "0")
                        self.var3_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(300 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var3_1[i])
                        # Set the initial value
                        self.var3_1[i].insert(0, "0")
                        self.var4_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(400 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var4_1[i])
                        # Set the initial value
                        self.var4_1[i].insert(0, "0")
                        # factory
                        self.var5_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(500 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var5_1[i])
                        # Set the initial value
                        self.var5_1[i].insert(0, "0")
                        self.var6_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(600 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var6_1[i])
                        # Set the initial value
                        self.var6_1[i].insert(0, "0")
                        self.var7_1[i] = tkinter.Entry(root, width=10, state='normal')
                        self.canvas.create_window(700 + x, y + (30 * i) + 472 - ((self.num - 1) * 15),
                                                  window=self.var7_1[i])
                        # Set the initial value
                        self.var7_1[i].insert(0, "0")
                        loop_tree[G].insert("", "end", values=(f'{i + 1}', self.var2_1[i].get(), self.var3_1[i].get(),
                                                            self.var4_1[i].get(), self.var5_1[i].get(),
                                                               self.var6_1[i].get(),self.var7_1[i].get()))
            scroller_widget()

    def curve_rate(self):

        res_ph1 = []
        res_ph2 = []
        res_ph3 = []
        res_F1 = []
        res_F2 = []
        res_F3 = []
        t = range(1,int(self.n)+1)
        try:
            if self.la['text'] == 'Two windings':
                for i in range(0,self.n):
                    res_ph1.append(float(self.var2[i].get()))
                    res_ph2.append(float(self.var3[i].get()))
                    res_ph3.append(float(self.var4[i].get()))
                    res_F1.append(float(self.var5[i].get()))
                    res_F2.append(float(self.var6[i].get()))
                    res_F3.append(float(self.var7[i].get()))
        except: pass
        try:
            if self.la['text'] == 'Three windings':
                if self.lta['text'] == 'Table2':
                    for i in range(0, self.n):
                        res_ph1.append(float(self.var2_1[i].get()))
                        res_ph2.append(float(self.var3_1[i].get()))
                        res_ph3.append(float(self.var4_1[i].get()))
                        res_F1.append(float(self.var5_1[i].get()))
                        res_F2.append(float(self.var6_1[i].get()))
                        res_F3.append(float(self.var7_1[i].get()))
                if self.lta['text'] == 'Table1':
                    for i in range(0, self.n):
                        res_ph1.append(float(self.var2[i].get()))
                        res_ph2.append(float(self.var3[i].get()))
                        res_ph3.append(float(self.var4[i].get()))
                        res_F1.append(float(self.var5[i].get()))
                        res_F2.append(float(self.var6[i].get()))
                        res_F3.append(float(self.var7[i].get()))
        except:pass

        # Plotting the curves
        figure = Figure(figsize=(6, 4), dpi=100)
        axes = figure.add_subplot()
        try:
            if self.check[0].get() == 1:
                axes.plot(t, res_ph1, label='1U/2U', marker='o')
            if self.check[1].get() == 1:
                axes.plot(t, res_ph2, label='1V/2V', marker='x')
            if self.check[2].get() == 1:
                axes.plot(t,res_ph3, label='1W/2W', marker='s')
            if self.check[3].get() == 1:
                axes.plot(t, res_F1, label='Factory (1U/2U)', marker='s')
            if self.check[4].get() == 1:
                axes.plot(t, res_F2, label='Factory (1V/2V)', marker='s')
            if self.check[5].get() == 1:
                axes.plot(t, res_F3, label='Factory (1W/2W)', marker='s')
        except: pass
        # # Adding labels and title
        # plt.xlabel('Tap')
        # plt.ylabel('Resistance')
        # plt.title('Compare curve')
        # plt.legend()
        # # Display the plot
        # plt.show()
        # Create a figure

        # Add legend
        axes.legend(loc='upper right')

        # Create FigureCanvasTkAgg object
        figure_canvas = FigureCanvasTkAgg(figure, root)
        figure_widget = figure_canvas.get_tk_widget()
        self.canvas.create_window(1390,700, window=figure_widget)

        # Create the toolbar
        toolbar = NavigationToolbar2Tk(figure_canvas, root)
        toolbar.update()
        self.canvas.create_window(1390,480, window=toolbar)

    # def run_voltage_rate_test(self):
    #     out_rate_f = []
    #     out_rate = []
    #     for i in range(0,self.n):
    #         out_rate_f.append(self.var[i].get())
    #         out_rate.append(self.var_resis[i].get())
    #
    #     print(self.TR.get())
    #     print(self.n)
    #     print(out_rate_f)
    #     print(out_rate)
    #     voltage_rate_test_code(self.TR.get(),self.n,out_rate_f,out_rate)

    def run_voltage_rate_test(self):

        resistance1 = np.zeros((self.num,3))
        resistance2 = np.zeros((self.num,3))
        factor_resistance1 = np.zeros((self.num,3))
        factor_resistance2 = np.zeros((self.num,3))
        D = [self.var2,self.var3,self.var4]
        for i in range(0,self.num):
            resistance1[i][0] = self.var2[i].get()
            self.var2[i].config(bg = 'white')
            resistance1[i][1] = self.var3[i].get()
            self.var3[i].config(bg='white')
            resistance1[i][2] = self.var4[i].get()
            self.var4[i].config(bg='white')
            factor_resistance1[i][0] = self.var5[i].get()
            factor_resistance1[i][1] = self.var6[i].get()
            factor_resistance1[i][2] = self.var7[i].get()
        if self.la['text'] == 'Three windings':
            D = [self.var2, self.var3, self.var4, self.var2_1, self.var3_1, self.var4_1]
            for i in range(0,self.num):
                resistance2[i][0] = self.var2_1[i].get()
                self.var2_1[i].config(bg='white')
                resistance2[i][1] = self.var3_1[i].get()
                self.var3_1[i].config(bg='white')
                resistance2[i][2] = self.var4_1[i].get()
                self.var4_1[i].config(bg='white')
                factor_resistance2[i][0] = self.var5_1[i].get()
                factor_resistance2[i][1] = self.var6_1[i].get()
                factor_resistance2[i][2] = self.var7_1[i].get()

        if self.la['text'] == 'Two windings': number_winding = 2
        if self.la['text'] == 'Three windings': number_winding = 3

        voltage_rate_test_code(number_winding, self.num ,factor_resistance1, factor_resistance2, resistance1, resistance2, D)

#//////////////////////////////////////////////////////////////////////////////////

    def Gas_Chromatography(self):
        self.canvas.delete('all')
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        self.click_count_1 = 1
        self.click_count = 1
        self.click_count_2 = 1
        self.click_count_3 = 1
        self.click_count_4 = 1
        self.click_count_5 = 1
        self.click_count_6 += 1
        self.click_count_7 = 1
        self.click_count_8 = 1
        self.button_gas_count = 1
        self.button_gas_2_count = 1
        self.button_gas_3_count = 1

        if self.click_count_6 % 2 == 0:  # Even number of clicks
            image_canvas()
            self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                        command=lambda: self.browse_Gas())
            self.canvas.create_window(940, 100, window=self.p)
            self.canvas.create_window(940, 125, window=self.Brows)
            # Type of test
            self.name_IR = tk.Label(root, text='Type of test')
            self.canvas.create_window(100, 100, window=self.name_IR)
            TGt = ['_','Duval triangle method', 'Rogers ratio method', 'Doernenburg ratio method']
            self.TG = tkinter.StringVar()
            self.TG.set(TGt[0])  # default value
            self.TGT = tkinter.OptionMenu(root, self.TG, *TGt)
            # Se the background color of Options Menu to green
            self.TGT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.TGT["menu"].config(bg="white")
            self.canvas.create_window(100, 130, window=self.TGT)
            # Trace the variable to call the callback function on change
            self.TG.trace("w", self.type_Gas)

            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_gas_test)
            canvas.create_window(1380, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1380, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)
            scroller_widget()
        else:  # Odd number of clicks
            self.canvas.delete('all')
            image_canvas()
            button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
            canvas.create_window(55, 15, window=button)
            button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
            canvas.create_window(180, 15, window=button1)
            button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
            canvas.create_window(310, 15, window=button2)
            button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
            canvas.create_window(430, 15, window=button3)
            button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
            canvas.create_window(555, 15, window=button4)
            button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
            canvas.create_window(673, 15, window=button5)
            button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
            canvas.create_window(790, 15, window=button6)
            button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
            canvas.create_window(920, 15, window=button7)
            button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
            canvas.create_window(1027, 15, window=button8)

    def browse_Gas(self):
        filetype = [("Excel files", "*.xlsx")]
        self.Direction = filedialog.askopenfilename(filetypes=filetype)
        print(self.Direction)
        # Read the Excel file
        df = pd.read_excel(self.Direction, header=None)
        df = np.array(df)
        if self.TG.get() == 'Duval triangle method':
            for i in range(0, 3):
                self.button_gas[i].delete(0, tk.END)
                self.button_gas[i].insert(0, df[i][0])
        if self.TG.get() == 'Rogers ratio method':
            for i in range(0, 5):
                self.button_gas[i].delete(0, tk.END)
                self.button_gas[i].insert(0, df[i][0])
        if self.TG.get() == 'Doernenburg ratio method':
            for i in range(0, 11):
                self.button_gas[i].delete(0, tk.END)
                self.button_gas[i].insert(0, df[i][0])

    def type_Gas(self, *args):

        if self.TG.get() == 'Duval triangle method':
            self.n = 3
            try:
                for i in range(0, 11):
                    self.var_gas[i].destroy()
                    self.button_gas[i].destroy()
            except:
                pass

            try:
                self.button_gas_set.destroy()
                self.title_gas.destroy()
            except:
                pass

            self.var_gas = []
            self.button_gas = []

            for i in range(0, 3):
                self.var_gas.append(f'gas{i}')
                self.button_gas.append(f'button_gas{i}')

            self.var_name = ['CH4', 'C2H4','C2H2']
            self.title_gas = tk.Label(root, text='Values')
            self.canvas.create_window(410, 100, window=self.title_gas)

            for j in range(0,3):
                # initial value
                self.var_gas[j] = tkinter.Label(self.root, text=self.var_name[j], bg='grey94')
                self.canvas.create_window(350, (30 * j) + 130, window=self.var_gas[j])
                self.button_gas[j] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(410, (30 * j) + 130, window=self.button_gas[j])
                # Set the initial value
                self.button_gas[j].insert(0, "0")
            self.button_gas_set = tk.Button(root, text="Set values", command=self.button_gas_1_set_fun)
            self.canvas.create_window(410, (30 * (j+1)) + 130, window=self.button_gas_set)

        if self.TG.get() == 'Rogers ratio method':
            self.n = 5
            try:
                for i in range(0, 11):
                    self.var_gas[i].destroy()
                    self.button_gas[i].destroy()
            except: pass

            try:
                self.button_gas_set.destroy()
                self.title_gas.destroy()
            except:
                pass

            self.var_gas = []
            self.button_gas = []

            for i in range(0, 5):
                self.var_gas.append(f'gas{i}')
                self.button_gas.append(f'button_gas{i}')

            self.var_name = ['CH4', 'C2H4','C2H2','H2','C2H6']
            self.title_gas = tk.Label(root, text='Values')
            self.canvas.create_window(410, 100, window=self.title_gas)

            for j in range(0,5):
                # initial value
                self.var_gas[j] = tkinter.Label(self.root, text=self.var_name[j], bg='grey94')
                self.canvas.create_window(350, (30 * j) + 130, window=self.var_gas[j])
                self.button_gas[j] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(410, (30 * j) + 130, window=self.button_gas[j])
                # Set the initial value
                self.button_gas[j].insert(0, "0")
            self.button_gas_set = tk.Button(root, text="Set values", command=self.button_gas_2_set_fun)
            self.canvas.create_window(410, (30 * (j+1)) + 130, window=self.button_gas_set)

        if self.TG.get() == 'Doernenburg ratio method':
            self.n = 11
            try:
                for i in range(0, 11):
                    self.var_gas[i].destroy()
                    self.button_gas[i].destroy()
            except:
                pass

            try:
                self.button_gas_set.destroy()
                self.title_gas.destroy()
            except:
                pass

            self.var_gas = []
            self.button_gas = []

            for i in range(0, 11):
                self.var_gas.append(f'gas{i}')
                self.button_gas.append(f'button_gas{i}')

            self.var_name = ['CH4 oil', 'C2H4 oil','C2H2 oil','H2 oil','C2H6 oil','CO gas','CH4 gas',
                             'C2H4 gas','C2H2 gas','H2 gas','C2H6 gas']
            self.title_gas = tk.Label(root, text='Values')
            self.canvas.create_window(410, 100, window=self.title_gas)

            for j in range(0,11):
                # initial value
                self.var_gas[j] = tkinter.Label(self.root, text=self.var_name[j], bg='grey94')
                self.canvas.create_window(350, (30 * j) + 130, window=self.var_gas[j])
                self.button_gas[j] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(410, (30 * j) + 130, window=self.button_gas[j])
                # Set the initial value
                self.button_gas[j].insert(0, "0")
            self.button_gas_set = tk.Button(root, text="Set values", command=self.button_gas_3_set_fun)
            self.canvas.create_window(410, (30 * (j+1)) + 130, window=self.button_gas_set)

        if self.TG.get() == '_':
            self.n = 11
            try:
                for i in range(0, 11):
                    self.var_gas[i].destroy()
                    self.button_gas[i].destroy()
            except:
                pass

            try:
                self.button_gas_set.destroy()
                self.title_gas.destroy()
            except:
                pass
        scroller_widget()

    def button_gas_1_set_fun(self):
        self.button_gas_count += 1
        if self.button_gas_count % 2 == 0:
            for o in range(0, 3):
                self.button_gas[o].config(state="readonly")
        else:
            for o in range(0, 3):
                self.button_gas[o].config(state="normal")
        scroller_widget()

    def button_gas_2_set_fun(self):
        self.button_gas_2_count += 1
        if self.button_gas_2_count % 2 == 0:
            for o in range(0, 5):
                self.button_gas[o].config(state="readonly")
        else:
            for o in range(0, 5):
                self.button_gas[o].config(state="normal")
        scroller_widget()

    def button_gas_3_set_fun(self):
        self.button_gas_3_count += 1
        if self.button_gas_3_count % 2 == 0:
            for o in range(0, 11):
                self.button_gas[o].config(state="readonly")
        else:
            for o in range(0, 11):
                self.button_gas[o].config(state="normal")
        scroller_widget()

    def run_gas_test(self):
        out_rate_f = []

        for i in range(0,self.n):
            out_rate_f.append(int(self.button_gas[i].get()))

        # print(self.TG.get())
        # print(self.n)
        # print(out_rate_f)
        Gas_Chromatography_code(self.TG.get(),out_rate_f)

#////////////////////////////////////////////////////////////////////////////////

    def Bushing_tan_delta_test(self):
        self.canvas.delete('all')
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        self.click_count_1 = 1
        self.click_count = 1
        self.click_count_2 = 1
        self.click_count_3 = 1
        self.click_count_4 = 1
        self.click_count_5 = 1
        self.click_count_6 = 1
        self.click_count_7 += 1
        self.click_count_8 = 1
        self.button_Factor_value_n = 1
        self.button_tan_delta_n = 1
        self.button_temp_delta_n = 1
        self.button_Year_number_n = 1

        if self.click_count_7 % 2 == 0:  # Even number of clicks
            image_canvas()
            self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                        command=lambda: self.browse_Bushing())
            self.canvas.create_window(940, 100, window=self.p)
            self.canvas.create_window(940, 125, window=self.Brows)
            # Type of test
            self.name_R = tk.Label(root, text='Type of Test')
            self.canvas.create_window(550, 100, window=self.name_R)
            TNt = ['-','First Bushing', 'Second Bushing']
            self.TN = tkinter.StringVar()
            self.TN.set(TNt[0])  # default value
            self.TNT = tkinter.OptionMenu(root, self.TN, *TNt)
            # Se the background color of Options Menu to green
            self.TNT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.TNT["menu"].config(bg="white")
            self.canvas.create_window(550, 130, window=self.TNT)
            self.TN.trace("w", self.Bushing_rate)

            # table
            # self.num = 12
            # self.loop_tree = ttk.Treeview(root, height=12,
            #                               columns=('Number test', 'Bushing phase', 'Capacitor', 'Test ID', 'Test voltage',
            #                                        'Tanδ%','C' ,'Tanδ% in 20'), show='headings')
            # for col in self.loop_tree["columns"]:
            #     self.loop_tree.heading(col, text=col, anchor=tk.CENTER)
            #     self.loop_tree.column(col, width=100, anchor=tk.CENTER)
            #
            # loop_style = ttk.Style()
            # loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
            #                      fieldbackground='white')
            # loop_style.map('Treeview', background=[('selected', '#d9d9d9')])
            #
            # self.loop_tree.tag_configure('evenrow', background='#E8E8E8')
            # self.canvas.create_window(450, 460, window=self.loop_tree)
            #
            # self.var2 = ['1U', '1U', '1U', '1V', '1V', '1V', '1W', '1W', '1W', '1N', '1N', '1N']
            # self.var3 = ['C1', 'C1', 'C2', 'C1', 'C1', 'C2', 'C1', 'C1', 'C2', 'C1', 'C1', 'C2']
            # self.var4 = ['UST', 'UST', 'GST-g', 'UST', 'UST', 'GST-g', 'UST', 'UST', 'GST-g', 'UST', 'UST', 'GST-g' ]
            # self.var5 = [2, 10, 0.5, 2, 10, 0.5, 2, 10, 0.5, 2, 10, 0.5]
            # self.var6 = []
            # self.var7 = []
            # self.var8 = []
            # row = [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4]
            # for j in range(0, 12):
            #     # self.var2.append(f"self.lable{j}")
            #     # self.var3.append(f"self.var_resis{j}")
            #     # self.var4.append(f"self.var_re_label{j}")
            #     # self.var5.append(f"self.fac1{j}")
            #     self.var6.append(f"self.fac2{j}")
            #     self.var7.append(f"self.fac3{j}")
            #     self.var8.append(f"self.fac4{j}")
            # for i in range(0, self.num):
            #     self.var6[i] = tkinter.Entry(root, width=10, state='normal')
            #     self.canvas.create_window(600, (30 * i) + 472 - ((self.num - 1) * 15),
            #                               window=self.var6[i])
            #     # Set the initial value
            #     self.var6[i].insert(0, "0")
            #     self.var7[i] = tkinter.Entry(root, width=10, state='normal')
            #     self.canvas.create_window(700, (30 * i) + 472 - ((self.num - 1) * 15),
            #                               window=self.var7[i])
            #     # Set the initial value
            #     self.var7[i].insert(0, "0")
            #     self.var8[i] = tkinter.Entry(root, width=10, state='normal')
            #     self.canvas.create_window(800, (30 * i) + 472 - ((self.num - 1) * 15),
            #                               window=self.var8[i])
            #     # Set the initial value
            #     self.var8[i].insert(0, "0")
            #     self.loop_tree.insert("", "end", values=(row[i], self.var2[i], self.var3[i],
            #                                              self.var4[i], self.var5[i],
            #                                              self.var6[i].get(), self.var7[i].get(),self.var8[i].get()))

            # Type of test
            self.name_IR = tk.Label(root, text='Type of bushing')
            self.canvas.create_window(100, 100, window=self.name_IR)
            TBt = ['RIP',  'OIP',  'RBP']
            self.TB = tkinter.StringVar()
            self.TB.set(TBt[0])  # default value
            self.TBT = tkinter.OptionMenu(root, self.TB, *TBt)
            # Se the background color of Options Menu to green
            self.TBT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.TBT["menu"].config(bg="white")
            self.canvas.create_window(100, 130, window=self.TBT)

            # temp delta
            self.temp_delta = tkinter.Label(self.root, text='Temperature', bg='grey94')
            self.canvas.create_window(350, 100, window=self.temp_delta)
            self.temp_delta_v = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(350, 130, window=self.temp_delta_v)

            # Year number
            self.Year_number = tkinter.Label(self.root, text='Year number', bg='grey94')
            # self.canvas.create_window(600, 100, window=self.Year_number)
            self.Year_number_v = tkinter.Entry(root, width=10, state='normal')
            # self.canvas.create_window(600, 130, window=self.Year_number_v)
            self.Year_number_v.insert(0, "0")

            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_Bushing_test)
            canvas.create_window(1380, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1380, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)
            scroller_widget()
        else:  # Odd number of clicks
            self.canvas.delete('all')
            image_canvas()
            button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
            canvas.create_window(55, 15, window=button)
            button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
            canvas.create_window(180, 15, window=button1)
            button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
            canvas.create_window(310, 15, window=button2)
            button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
            canvas.create_window(430, 15, window=button3)
            button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
            canvas.create_window(555, 15, window=button4)
            button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
            canvas.create_window(673, 15, window=button5)
            button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
            canvas.create_window(790, 15, window=button6)
            button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
            canvas.create_window(920, 15, window=button7)
            button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
            canvas.create_window(1027, 15, window=button8)

    def browse_Bushing(self):
        filetype = [("Excel files", "*.xlsx")]
        self.Direction = filedialog.askopenfilename(filetypes=filetype)
        print(self.Direction)
        # Read the Excel file
        df = pd.read_excel(self.Direction, header=None)
        df = np.array(df)
        for i in range(0, self.num):
            self.var6[i].delete(0, tk.END)
            self.var6[i].insert(0, df[i][0])
            self.var7[i].delete(0, tk.END)
            self.var7[i].insert(0, df[i][1])

    def Bushing_rate(self,*args):
        # table
        self.num = 12
        self.loop_tree = ttk.Treeview(root, height=12,
                                      columns=('Number test', 'Bushing phase', 'Capacitor', 'Test ID', 'Test voltage',
                                               'Tanδ%', 'C', 'Tanδ% in 20'), show='headings')
        for col in self.loop_tree["columns"]:
            self.loop_tree.heading(col, text=col, anchor=tk.CENTER)
            self.loop_tree.column(col, width=100, anchor=tk.CENTER)

        loop_style = ttk.Style()
        loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                             fieldbackground='white')
        loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

        self.loop_tree.tag_configure('evenrow', background='#E8E8E8')
        self.canvas.create_window(450, 460, window=self.loop_tree)
        if self.TN.get() == 'First Bushing':
            self.var2 = ['1U', '1U', '1U', '1V', '1V', '1V', '1W', '1W', '1W', '1N', '1N', '1N']
        else:
            self.var2 = ['2U', '2U', '2U', '2V', '2V', '2V', '2W', '2W', '2W', '2N', '2N', '2N']
        self.var3 = ['C1', 'C1', 'C2', 'C1', 'C1', 'C2', 'C1', 'C1', 'C2', 'C1', 'C1', 'C2']
        self.var4 = ['UST', 'UST', 'GST-g', 'UST', 'UST', 'GST-g', 'UST', 'UST', 'GST-g', 'UST', 'UST', 'GST-g']
        self.var5 = [2, 10, 0.5, 2, 10, 0.5, 2, 10, 0.5, 2, 10, 0.5]
        self.var6 = []
        self.var7 = []
        self.var8 = []
        row = [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4]
        for j in range(0, 12):
            # self.var2.append(f"self.lable{j}")
            # self.var3.append(f"self.var_resis{j}")
            # self.var4.append(f"self.var_re_label{j}")
            # self.var5.append(f"self.fac1{j}")
            self.var6.append(f"self.fac2{j}")
            self.var7.append(f"self.fac3{j}")
            self.var8.append(f"self.fac4{j}")
        for i in range(0, self.num):
            self.var6[i] = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(600, (30 * i) + 472 - ((self.num - 1) * 15),
                                      window=self.var6[i])
            # Set the initial value
            self.var6[i].insert(0, "0")
            self.var7[i] = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(700, (30 * i) + 472 - ((self.num - 1) * 15),
                                      window=self.var7[i])
            # Set the initial value
            self.var7[i].insert(0, "0")
            self.var8[i] = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(800, (30 * i) + 472 - ((self.num - 1) * 15),
                                      window=self.var8[i])
            # Set the initial value
            self.var8[i].insert(0, "0")
            self.loop_tree.insert("", "end", values=(row[i], self.var2[i], self.var3[i],
                                                     self.var4[i], self.var5[i],
                                                     self.var6[i].get(), self.var7[i].get(), self.var8[i].get()))
        scroller_widget()

    def run_Bushing_test(self):
        output_value = np.zeros(12)
        factory_value_2 = np.zeros(12)
        # factory_value_10 = np.zeros(4)
        # factory_value_05 = np.zeros(4)
        D = [self.var6, self.var7]
        for i in range(0, 12):
            output_value[i] = self.var6[i].get()
            self.var6[i].config(bg='white')
        for i in range(0, 12):
            factory_value_2[i] = self.var7[i].get()
            self.var7[i].config(bg='white')
            # factory_value_10[i] = self.var6[(i * 3) + 1].get()
            # factory_value_05[i] = self.var6[(i * 3) + 2].get()

        Bushing_tan_delta_test_code(self.TBT["text"], self.temp_delta_v.get(), factory_value_2,
                            self.Year_number_v.get(), output_value, self.var8,D)

#///////////////////////////////////////////////////////////////////////////////

    def tan_delta_test(self):

        self.canvas.delete('all')
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)
        self.click_count_1 = 1
        self.click_count = 1
        self.click_count_2 = 1
        self.click_count_3 = 1
        self.click_count_4 = 1
        self.click_count_5 = 1
        self.click_count_6 = 1
        self.click_count_7 = 1
        self.click_count_8 += 1
        self.button_Total_number_test_n = 1
        self.button_Factor_value_2kV_n = 1
        self.button_Factor_value_10kV_n = 1
        self.button_Year_number_n = 1
        self.button_tan_set_n = 1

        if self.click_count_8 % 2 == 0:  # Even number of clicks
            image_canvas()
            self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
            self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                        command=lambda: self.browse_tan())
            self.canvas.create_window(940, 100, window=self.p)
            self.canvas.create_window(940, 125, window=self.Brows)
            # Type of winding
            self.name_R = tk.Label(root, text='Number of Winding')
            self.canvas.create_window(550, 100, window=self.name_R)
            TNt = ['-', 'Two Winding', 'Three Winding']
            self.TN = tkinter.StringVar()
            self.TN.set(TNt[0])  # default value
            self.TNT = tkinter.OptionMenu(root, self.TN, *TNt)
            # Se the background color of Options Menu to green
            self.TNT.config(bg="gray92", fg="black")
            # Set the background color of Displayed Options to Red
            self.TNT["menu"].config(bg="white")
            self.canvas.create_window(550, 130, window=self.TNT)
            self.TN.trace("w", self.tan_rate)

            # Type of test
            # self.name_IR = tk.Label(root, text='Type of bushing')
            # self.canvas.create_window(100, 100, window=self.name_IR)
            # TTDt = ['Two winding', 'Three winding']
            # self.TTD = tkinter.StringVar()
            # self.TTD.set(TTDt[0])  # default value
            # self.TTDT = tkinter.OptionMenu(root, self.TTD, *TTDt)
            # # Se the background color of Options Menu to green
            # self.TTDT.config(bg="gray92", fg="black")
            # # Set the background color of Displayed Options to Red
            # self.TTDT["menu"].config(bg="white")
            # self.canvas.create_window(100, 130, window=self.TTDT)

            # Year number
            self.Year_number = tkinter.Label(self.root, text='Year number', bg='grey94')
            # self.canvas.create_window(650, 100, window=self.Year_number)
            self.Year_number_v = tkinter.Entry(root, width=10, state='normal')
            # self.canvas.create_window(650, 130, window=self.Year_number_v)
            self.Year_number_v.insert(0, "0")

            # temperature
            self.temperature = tkinter.Label(self.root, text='Temperature', bg='grey94')
            self.canvas.create_window(400, 100, window=self.temperature)
            self.temperature_v = tkinter.Entry(root, width=10, state='normal')
            self.canvas.create_window(400, 130, window=self.temperature_v)

            # run
            button_run = tk.Button(root, text="Run", padx=25, command=self.run_tan_delta_test)
            canvas.create_window(1380, 430, window=button_run)

            # show output
            # Create a ScrolledText widget
            text_widget = ScrolledText(root, wrap='word', width=80, height=20)
            canvas.create_window(1380, 250, window=text_widget)
            # Redirect stdout to the Text widget
            sys.stdout = RedirectText(text_widget)
            scroller_widget()

        else:  # Odd number of clicks
            self.canvas.delete('all')
            image_canvas()
            button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
            canvas.create_window(55, 15, window=button)
            button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
            canvas.create_window(180, 15, window=button1)
            button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
            canvas.create_window(310, 15, window=button2)
            button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
            canvas.create_window(430, 15, window=button3)
            button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
            canvas.create_window(555, 15, window=button4)
            button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
            canvas.create_window(673, 15, window=button5)
            button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
            canvas.create_window(790, 15, window=button6)
            button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
            canvas.create_window(920, 15, window=button7)
            button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
            canvas.create_window(1027, 15, window=button8)

    def clean_tan(self):
        self.canvas.delete('all')
        image_canvas()
        button = tk.Button(root, text="DC resistance test", command=self.DC_resistance_test)
        canvas.create_window(55, 15, window=button)
        button1 = tk.Button(root, text="Impedance percentage", command=self.Impedance_percentage)
        canvas.create_window(180, 15, window=button1)
        button2 = tk.Button(root, text="Insulation resistance", command=self.insulation_resistance)
        canvas.create_window(310, 15, window=button2)
        button3 = tk.Button(root, text="Noload current test", command=self.noload_current_test)
        canvas.create_window(430, 15, window=button3)
        button4 = tk.Button(root, text="Magnetic balance test", command=self.Flux_test)
        canvas.create_window(555, 15, window=button4)
        button5 = tk.Button(root, text="Voltage rate test", command=self.Rate_test)
        canvas.create_window(673, 15, window=button5)
        button6 = tk.Button(root, text="Gas Chromatography", command=self.Gas_Chromatography)
        canvas.create_window(790, 15, window=button6)
        button7 = tk.Button(root, text="Bushing tan delta test", command=self.Bushing_tan_delta_test)
        canvas.create_window(920, 15, window=button7)
        button8 = tk.Button(root, text="tan delta test", command=self.tan_delta_test)
        canvas.create_window(1027, 15, window=button8)

        self.p = tk.Label(root, text="choose file for upload initial value", bg='cadet blue')
        self.Brows = tkinter.Button(root, text='Browse', padx=20, bg='cadet blue',
                                    command=lambda: self.browse_tan())
        self.canvas.create_window(940, 100, window=self.p)
        self.canvas.create_window(940, 125, window=self.Brows)

        # Type of winding
        self.name_R = tk.Label(root, text='Number of Winding')
        self.canvas.create_window(550, 100, window=self.name_R)
        TNt = ['-', 'Two Winding', 'Three Winding']
        self.TN = tkinter.StringVar()
        self.TN.set(self.first_val)  # default value
        self.TNT = tkinter.OptionMenu(root, self.TN, *TNt)
        # Se the background color of Options Menu to green
        self.TNT.config(bg="gray92", fg="black")
        # Set the background color of Displayed Options to Red
        self.TNT["menu"].config(bg="white")
        self.canvas.create_window(550, 130, window=self.TNT)
        self.TN.trace("w", self.tan_rate)

        # Year number
        self.Year_number = tkinter.Label(self.root, text='Year number', bg='grey94')
        # self.canvas.create_window(650, 100, window=self.Year_number)
        self.Year_number_v = tkinter.Entry(root, width=10, state='normal')
        # self.canvas.create_window(650, 130, window=self.Year_number_v)
        self.Year_number_v.insert(0, "0")

        # temperature
        self.temperature = tkinter.Label(self.root, text='Temperature', bg='grey94')
        self.canvas.create_window(400, 100, window=self.temperature)
        self.temperature_v = tkinter.Entry(root, width=10, state='normal')
        self.canvas.create_window(400, 130, window=self.temperature_v)
        self.temperature_v.insert(0, self.first_tem)

        # run
        button_run = tk.Button(root, text="Run", padx=25, command=self.run_tan_delta_test)
        canvas.create_window(1380, 430, window=button_run)

        # show output
        # Create a ScrolledText widget
        text_widget = ScrolledText(root, wrap='word', width=80, height=20)
        canvas.create_window(1380, 250, window=text_widget)
        # Redirect stdout to the Text widget
        sys.stdout = RedirectText(text_widget)
        scroller_widget()

    def browse_tan(self):
        filetype = [("Excel files", "*.xlsx")]
        self.Direction = filedialog.askopenfilename(filetypes=filetype)
        print(self.Direction)
        # Read the Excel file
        df = pd.read_excel(self.Direction, header=None)
        df = np.array(df)
        for i in range(0, self.num):
            self.var5[i].delete(0, tk.END)
            self.var5[i].insert(0, df[i][0])
            self.var6[i].delete(0, tk.END)
            self.var6[i].insert(0, df[i][1])

    def tan_rate(self,*args):

        if self.TN.get() == 'Two Winding':
            self.first_val = self.TN.get()
            self.first_tem = self.temperature_v.get()
            self.clean_tan()
            # table
            self.num = 12
            self.loop_tree = ttk.Treeview(root, height=12,
                                          columns=('Number test', 'Capacitor', 'Test ID', 'Test voltage',
                                                   'Tanδ%', 'C', 'Tanδ% in 20'), show='headings')
            for col in self.loop_tree["columns"]:
                self.loop_tree.heading(col, text=col, anchor=tk.CENTER)
                self.loop_tree.column(col, width=100, anchor=tk.CENTER)

            loop_style = ttk.Style()
            loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                                 fieldbackground='white')
            loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

            self.loop_tree.tag_configure('evenrow', background='#E8E8E8')
            self.canvas.create_window(450, 460, window=self.loop_tree)

            self.var2 = ['CH+CHL', 'CH+CHL', 'CH', 'CH', 'CHL', 'CHL', 'CL+CHL', 'CL+CHL', 'CL', 'CL', 'CHL', 'CHL']
            self.var3 = ['GST', 'GST', 'GST-g', 'GST-g', 'UST', 'UST', 'GST', 'GST', 'GST-g', 'GST-g', 'UST', 'UST']
            self.var4 = [2, 10, 2, 10, 2, 10, 2, 10, 2, 10, 2, 10]
            self.var5 = []
            self.var6 = []
            self.var7 = []
            row = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
            for j in range(0, 12):
                # self.var2.append(f"self.lable{j}")
                # self.var3.append(f"self.var_resis{j}")
                # self.var4.append(f"self.var_re_label{j}")
                self.var5.append(f"self.fac1{j}")
                self.var6.append(f"self.fac2{j}")
                self.var7.append(f"self.fac3{j}")
            for i in range(0, self.num):
                self.var5[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(550, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var5[i])
                # Set the initial value
                self.var5[i].insert(0, "0")
                self.var6[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(650, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var6[i])
                # Set the initial value
                self.var6[i].insert(0, "0")
                self.var7[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(750, (30 * i) + 472 - ((self.num - 1) * 15),
                                          window=self.var7[i])
                # Set the initial value
                self.var7[i].insert(0, "0")
                self.loop_tree.insert("", "end", values=(row[i], self.var2[i], self.var3[i],
                                                         self.var4[i], self.var5[i].get(), self.var6[i].get(),
                                                         self.var7[i].get()))

        if self.TN.get() == 'Three Winding':
            self.first_val = self.TN.get()
            self.first_tem = self.temperature_v.get()
            self.clean_tan()
            # table
            self.num = 18
            self.loop_tree = ttk.Treeview(root, height=18,
                                          columns=('Number test', 'Capacitor', 'Test ID','Voltage value' ,'Test voltage',
                                                   'Tanδ%', 'C', 'Tanδ% in 20'), show='headings')
            for col in self.loop_tree["columns"]:
                self.loop_tree.heading(col, text=col, anchor=tk.CENTER)
                self.loop_tree.column(col, width=100, anchor=tk.CENTER)

            loop_style = ttk.Style()
            loop_style.configure('Treeview', background='gray', foreground='black', rowheight=30,
                                 fieldbackground='white')
            loop_style.map('Treeview', background=[('selected', '#d9d9d9')])

            self.loop_tree.tag_configure('evenrow', background='#E8E8E8')
            self.canvas.create_window(450, 530, window=self.loop_tree)
            vol = ['HV','HV','HV','HV','HV','HV','LV','LV','LV','LV','LV','LV','TV','TV','TV','TV','TV','TV']
            self.var2 = ['CH+CHL', 'CH+CHL', 'CH', 'CH', 'CHL', 'CHL', 'CL+CLT', 'CL+CLT', 'CL', 'CL', 'CLT', 'CLT',
                         'CT+CHT', 'CT+CHT', 'CT', 'CT', 'CHT', 'CHT']
            self.var3 = ['GST-g', 'GST-g', 'GST-g', 'GST-g', 'UST', 'UST', 'GST-g', 'GST-g', 'GST-g', 'GST-g', 'UST',
                         'UST','GST-g', 'GST-g', 'GST-g', 'GST-g', 'UST', 'UST']
            self.var4 = [2, 10, 2, 10, 2, 10, 2, 10, 2, 10, 2, 10, 2, 10, 2, 10, 2, 10]
            self.var5 = []
            self.var6 = []
            self.var7 = []
            row = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9]
            for j in range(0, 18):
                # self.var2.append(f"self.lable{j}")
                # self.var3.append(f"self.var_resis{j}")
                # self.var4.append(f"self.var_re_label{j}")
                self.var5.append(f"self.fac1{j}")
                self.var6.append(f"self.fac2{j}")
                self.var7.append(f"self.fac3{j}")
                # self.var8.append(f"self.fac4{j}")
            for i in range(0, self.num):
                self.var5[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(600, (30 * i) + 542 - ((self.num - 1) * 15),
                                          window=self.var5[i])
                # Set the initial value
                self.var5[i].insert(0, "0")
                self.var6[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(700, (30 * i) + 542 - ((self.num - 1) * 15),
                                          window=self.var6[i])
                # Set the initial value
                self.var6[i].insert(0, "0")
                self.var7[i] = tkinter.Entry(root, width=10, state='normal')
                self.canvas.create_window(800, (30 * i) + 542 - ((self.num - 1) * 15),
                                          window=self.var7[i])
                # Set the initial value
                self.var7[i].insert(0, "0")
                self.loop_tree.insert("", "end", values=(row[i], self.var2[i] ,self.var3[i],
                                                         self.var4[i], vol[i] ,self.var5[i].get(), self.var6[i].get(),
                                                         self.var7[i].get()))

        scroller_widget()

    def run_tan_delta_test(self):
        output_value = np.zeros(18)
        factory_value_2 = np.zeros(12)
        factory_value_10 = np.zeros(12)
        value_table = np.zeros(18)
        D = [self.var5, self.var6]
        if self.TN.get() == 'Two Winding':
            type = 'Two winding'
            for i in range(0, 12):
                output_value[i] = self.var5[i].get()
                self.var5[i].config(bg='white')
                self.var6[i].config(bg='white')
            for i in range(0, 6):
                factory_value_2[i] = self.var6[(i * 2)].get()
                factory_value_10[i] = self.var6[(i * 2) + 1].get()
            for i in range(0,12):
                value_table[i] = self.var6[i].get()

        if self.TN.get() == 'Three Winding':
            type = 'Three winding'
            for i in range(0, 18):
                output_value[i] = self.var5[i].get()
                self.var5[i].config(bg='white')
                self.var6[i].config(bg='white')
            for i in range(0, 9):
                factory_value_2[i] = self.var6[(i * 2)].get()
                factory_value_10[i] = self.var6[(i * 2) + 1].get()
            for i in range(0, 18):
                value_table[i] = self.var6[i].get()

        tan_delta_test_code(type, self.temperature_v.get(), factory_value_2,
                            factory_value_10, self.Year_number_v.get(), output_value,value_table, self.var7, D)

#//////////////////////////////////////////////////////////////////////////////

root = tk.Tk()
get_monitors()
# screen_size = pyautogui.size()
# print(screen_size.width)

root.title('Fault diagnosis')
# Adjust size
root.geometry("1920x1000")

canvas = tkinter.Canvas(root,width=1920,height=1000)
canvas.pack()

def image_canvas():
    image=Image.open("path your image background")
    img = image.resize((1920,1000))
    bg = ImageTk.PhotoImage(img)
    canvas.create_image(0, 0, image=bg, anchor=tkinter.NW)
    # Keep a reference to the image
    root.image = bg
    root.update()
    return img
image_canvas()
#////////////////////////////////
def scroller_widget():

    # Add a Scrollbar widget (vertical)
    scrollbar = tk.Scrollbar(root, orient=tk.VERTICAL, command=canvas.yview, relief='solid',bg="lightblue")
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=1, pady=1)
    # canvas.create_window(100, 15,window=scrollbar)
    # Configure the canvas to work with the scrollbar
    canvas.configure(yscrollcommand=scrollbar.set)
    # canvas.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.config(scrollregion=canvas.bbox("all"))
    # Add mouse wheel scrolling
    def custom_scroll(delta):
        """Scroll within limits."""

        canvas.yview_scroll(delta, "units")
        canvas.yview_moveto(max(0, min(canvas.yview()[0], 1)))  # Limit between 0 and 1
    canvas.bind_all("<MouseWheel>", lambda e: custom_scroll(-1 * int(e.delta / 120)))
#////////////////////////////////
Total(root, canvas)
# scroller_widget()

root.mainloop()

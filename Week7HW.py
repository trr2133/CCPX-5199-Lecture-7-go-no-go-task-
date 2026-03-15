##go no go

import pandas as pd
from psychopy.gui import DlgFromDict
from psychopy.visual import Window, TextStim, ImageStim, Rect, TextBox, DotStim
from psychopy.core import Clock, quit, wait
from psychopy.event import Mouse
from psychopy.hardware.keyboard import Keyboard
from psychopy import event, data
import random

exp_info = {'participant_nr': '', 'age': '21'}
dlg = DlgFromDict(exp_info)

p_name= exp_info['participant_nr']

win = Window(size=(1200, 800), fullscr=False)
mouse = Mouse(visible=False)

clock = Clock()
f_list = f"/Users/tanishareddy/Desktop/CCPX 5199/Week 7/HF_LF_60.csv"
foods = pd.read_csv(f_list) 
hf = foods[foods['fat']==1] 
lf = foods[foods['fat']==0]
lf = lf.sample(frac=0.4) 
hf = hf.sample(frac=0.4)
trial_foods=pd.concat([lf,lf,lf,lf,hf])  
trial_foods = trial_foods.sample(frac=1)  
cue_1 = "Go"
cue_2 = "No-Go"
kb=Keyboard()

task_instruct_txt = """ 
In this experiment, you will see a collection of food items.

Each image will be labeled as either "Go" and "No-Go". 

You should press press the 'space' bar as fast as you can whenever you see "Go".
You should NOT press any keys whenever you see "No-Go".

Images will be shown for a very short period of time and before continuing on to the next image, so please pay attention! 

If you miss any, do not worry, just carry on. 
If at any point you want to quit the experiment, please press the 'esc' key and it will quit automatically.

Press the 'enter' key when you have finished reading.
    
 """

task_instruct_txt = TextStim(win, task_instruct_txt, alignText='left', height=0.085)
task_instruct_txt.draw()
win.flip()

while True:
    keys = kb.getKeys()
    if 'return' in keys:
        break 

for i in range(0,len(trial_foods)):  
    trial=trial_foods.iloc[i] 
    print(trial)
    t=TextStim(win,"+")
    t.draw()
    win.flip()
    wait(0.5)
    path = "/Users/tanishareddy/Desktop/CCPX 5199/Week 7/stimuli/" + trial.food
    print(trial.fat)
    if trial.fat==1:
        stim_txt_cue = TextStim(win, cue_2, pos=(0.0, 0.5))
        correct = "nogo"
    else: 
        stim_txt_cue = TextStim(win, cue_1, pos=(0.0, 0.5))
        correct = "go"
    im=ImageStim(win, path)
    
    
    t_clock=Clock()
    response = "nongo"
    rt="NA"
    while t_clock.getTime() < .75: 
        im.draw()
        stim_txt_cue.draw()
        win.flip()
        keys = kb.getKeys(['space','escape'], waitRelease=False)  
        if keys:
            resp = keys[0].name 
            rt = keys[0].rt
            if resp == 'escape':
                win.close()
                quit()
            else:
                response = "go"

    win.flip()
    wait(.5)
    trial_foods['response']=response
    trial_foods['rt']= rt
    trial_foods['correct response'] = correct

trials.save(f"{p_name}_gonogo.csv")
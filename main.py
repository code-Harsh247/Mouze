import pygame
import time
import pyautogui

pygame.init()
pygame.joystick.init()
pyautogui.PAUSE = 0

if(pygame.joystick.get_count() == 0):
    print("No joystick detected")
    exit()

joystick = pygame.joystick.Joystick(0)
joystick.init()
print(f"Using: {joystick.get_name()}")

deadzone_radius = 0.02
base_senstivity = 2
max_senstivity = 12
acceleration = 2.5
smooth_factor = 0.3
prev_dx, prev_dy = 0, 0


while True:
    pygame.event.pump()

    raw_x = joystick.get_axis(0)
    raw_y = joystick.get_axis(1)
    
    x,y = 0,0
    
    if abs(raw_x) > deadzone_radius:
        if raw_x > 0 :
            x = (raw_x - deadzone_radius)/(1-deadzone_radius)
        else :
            x = -1*(abs(raw_x) - deadzone_radius)/(1-deadzone_radius)
    
    if abs(raw_y) > deadzone_radius:
        if raw_y > 0 :
            y = (raw_y - deadzone_radius)/(1-deadzone_radius)
        else :
            y = -1*(abs(raw_y) - deadzone_radius)/(1-deadzone_radius)  
    
    magnitude = (x*x + y*y)**0.5
    senstivity = base_senstivity + (max_senstivity -  base_senstivity)*magnitude
    
    dx,dy =0,0
    
    if x > 0 :
        dx = x ** acceleration*senstivity
    else :
        dx = -(abs(x)**acceleration)*senstivity
    
    if y > 0 :
        dy = y ** acceleration*senstivity
    else :
        dy = -(abs(y)**acceleration)*senstivity
        
    dx = prev_dx*smooth_factor + dx*(1-smooth_factor)
    dy = prev_dy*smooth_factor + dy*(1-smooth_factor)
    
    if abs(dx) > 0.1 or abs(dy) > 0.1:
        pyautogui.moveRel(dx, dy, duration=0, _pause=False)
        
    button_0 = joystick.get_button(0)
    if button_0 and not left_click_pressed:
        pyautogui.click(button='left')
        left_click_pressed = True
    elif not button_0:
        left_click_pressed = False
    
    button_1 = joystick.get_button(1)
    if button_1 and not right_click_pressed:
        pyautogui.click(button='right')
        right_click_pressed = True
    elif not button_1:
        right_click_pressed = False    
    
    prev_dx, prev_dy = dx, dy
    
    time.sleep(0.008)
    
    
    
    
    
    
    
import pygame 
import math
pygame.init()

window = pygame.display.set_mode((1280,720))

car_image = pygame.image.load('car.png')
scaled_car_image = pygame.transform.scale(car_image,(60,41))

track = pygame.image.load('cutomtrack.png')
track = pygame.transform.scale(track,(1280,720))
display_tract = pygame.transform.smoothscale(track,(900,506))

car_x , car_y = 577,629

rotate = 90

speed = 2
clock = pygame.time.Clock()

def lap_completion(current_car_x ,current_car_y , car_x,car_y,target_Cords_1,target_cords_1_1,target_Cords_1_2,type,direction) :
    if type == 'vertical' : 
       
        if direction == 'left' :
            if car_x <  target_Cords_1 and current_car_x >= target_Cords_1 and current_car_y >= target_cords_1_1 and current_car_y <= target_Cords_1_2 :
                return True
            else :
                return False
        elif direction == 'right' :
            if car_x > target_Cords_1 and current_car_x <= target_Cords_1 and current_car_y >= target_cords_1_1 and  current_car_y <= target_Cords_1_2 :
                return True
                                                                                                                                    
            else :
                return False

    elif type == 'horizontal' :

        if car_y > target_Cords_1  and current_car_y <= target_Cords_1  and current_car_x >= target_cords_1_1 and  current_car_x <= target_Cords_1_2 :
            return True

        else :
            return False
                              

running = True
while running :

    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            running = False

        elif event.type == pygame.KEYDOWN :
            if  event.key == pygame.K_q :
                running = False  
    
    current_car_x = car_x 
    current_car_y = car_y
    

    keys = pygame.key.get_pressed()

    if keys[pygame.K_a] :
        rotate += 1
    if keys[pygame.K_d] :
        rotate -= 1
    if keys[pygame.K_w] :
        car_x -= speed* math.sin(math.radians(rotate))
        car_y -= speed* math.cos(math.radians(rotate))
    if keys[pygame.K_s] :
        car_x += speed* math.sin(math.radians(rotate))
        car_y += speed* math.cos(math.radians(rotate))
        
    
    x,y = pygame.mouse.get_pos()
    checkpoint_1 = lap_completion(current_car_x,current_car_y,car_x,car_y,219,593,701,'vertical','left')
    checkpoint_2 = lap_completion(current_car_x,current_car_y,car_x,car_y,181,309,415,'vertical','left')
    checkpoint_3 = lap_completion(current_car_x,current_car_y,car_x,car_y,732,71,175,'vertical','right')
    checkpoint_4 = lap_completion(current_car_x,current_car_y,car_x,car_y,1062,623,700,'vertical','left')
    checkpoint_5 = lap_completion(current_car_x,current_car_y,car_x,car_y,558,612,761,'horizontal','none')
    lap_checker = lap_completion(current_car_x,current_car_y,car_x,car_y,593,592,704,'vertical','left')
    
    if car_x  > 593  and current_car_x <= 593 and current_car_y >=  592 and current_car_y <= 704 :
        break 

    
    if checkpoint_1 :
        print('Check 1 completed')
   
    if checkpoint_2 :
        print('Check 2 completed')
   
    if checkpoint_3 :
        print('Check 3 completed')
   
    if checkpoint_4 :
        print('Check 4 completed')
   
    if checkpoint_5 :
        print('Check 5 completed')
   
    if lap_checker :
        print('lap completed')

    window.blit(display_tract,(0,107))
    rotated_image = pygame.transform.rotate(scaled_car_image,rotate)
    
    rotated_rect = rotated_image.get_rect()

    rotated_rect.center =  (car_x* 0.703125 , car_y * 0.703125 + 107)
   

    window.blit(rotated_image ,rotated_rect)

    pygame.display.flip()
    clock.tick(60)

# Checkpoints 

'''
1. x : 154 , y : 524-600
2. x : 127 , y : 324- 399
3. x : 515 , y : 157-230 
4. x : 747 , y : 545-599
5. x : 430 - 535 , y : 499
6. lap
x - 417 , y = 523 , 602


'''


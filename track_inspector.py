import pygame 
import math
pygame.init()

window = pygame.display.set_mode((1280,720))

car_image = pygame.image.load('car.png')
scaled_car_image = pygame.transform.scale(car_image,(60,41))

track = pygame.image.load('testing_track2.png')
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
        if direction == 'downward' :
            if car_y > target_Cords_1  and current_car_y <= target_Cords_1  and current_car_x >= target_cords_1_1 and  current_car_x <= target_Cords_1_2 :
                return True

            else :
                return False
        elif direction == 'upward' :
            if car_y < target_Cords_1  and current_car_y >= target_Cords_1  and current_car_x >= target_cords_1_1 and  current_car_x <= target_Cords_1_2 :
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
    



    
    # current_car_x = car_x 
    # current_car_y = car_y
    

    # keys = pygame.key.get_pressed()

    # if keys[pygame.K_a] :
    #     rotate += 1
    # if keys[pygame.K_d] :
    #     rotate -= 1
    # if keys[pygame.K_w] :
    #     car_x -= speed* math.sin(math.radians(rotate))
    #     car_y -= speed* math.cos(math.radians(rotate))
    # if keys[pygame.K_s] :
    #     car_x += speed* math.sin(math.radians(rotate))
        car_y += speed* math.cos(math.radians(rotate))
        
    x,y = pygame.mouse.get_pos()

    print(f'x : {x}, y : {y}')


    # # Track - 2                                                                                                       
    # # checkpoint_1 = lap_completion(current_car_x,current_car_y,car_x,car_y,645,439,541,'vertical','right')
    # # checkpoint_2 = lap_completion(current_car_x,current_car_y,car_x,car_y,398,204,307,'vertical','left')
    # # checkpoint_3 = lap_completion(current_car_x,current_car_y,car_x,car_y,217,12,156,'horizontal','upward')
    # # checkpoint_4 = lap_completion(current_car_x,current_car_y,car_x,car_y,1029,9,102,'vertical','right')
    # # checkpoint_5 = lap_completion(current_car_x,current_car_y,car_x,car_y,293,898,1001,'horizontal','downward')
    # # lap_checker = lap_completion(current_car_x,current_car_y,car_x,car_y,701,588,702,'vertical','left')

    # #track -3
    # # checkpoint_1 = lap_completion(current_car_x,current_car_y,car_x,car_y,497,150,263,'horizontal','upward')
    # # checkpoint_2 = lap_completion(current_car_x,current_car_y,car_x,car_y,275,8,123,'vertical','right')
    # # checkpoint_3 = lap_completion(current_car_x,current_car_y,car_x,car_y,975,9,103,'vertical','right')
    # # checkpoint_4 = lap_completion(current_car_x,current_car_y,car_x,car_y,1018,145,236,'vertical','left')
    # # checkpoint_5 = lap_completion(current_car_x,current_car_y,car_x,car_y,530,1116,1249,'horizontal','downward')
    # # lap_checker = lap_completion(current_car_x,current_car_y,car_x,car_y,702,590,701,'vertical','left')
                                                                                                                      

    # #Track - 4
    # # checkpoint_1 = lap_completion(current_car_x,current_car_y,car_x,car_y,166,571,661,'vertical','left')
    # # checkpoint_2 = lap_completion(current_car_x,current_car_y,car_x,car_y,315,179,287,'horizontal','upward')
    # # checkpoint_3 = lap_completion(current_car_x,current_car_y,car_x,car_y,658,135,217,'vertical','right')
    # # checkpoint_4 = lap_completion(current_car_x,current_car_y,car_x,car_y,275,1024,1110,'horizontal','downward')
    # # checkpoint_5 = lap_completion(current_car_x,current_car_y,car_x,car_y,1118,426,516,'vertical','right')
    # # lap_checker = lap_completion(current_car_x,current_car_y,car_x,car_y,640,577,664,'vertical','left')
                                                                                                             

    # #Testing Track

    # lap_checker = lap_completion(current_car_x,current_car_y,car_x,car_y,642,20,120,'vertical','left')
    
    

    # if lap_checker :
    #     print('lap completed')

    window.blit(display_tract,(0,107))
    # rotated_image = pygame.transform.rotate(scaled_car_image,rotate)
    
    # rotated_rect = rotated_image.get_rect()

    # rotated_rect.center =  (car_x* 0.703125 , car_y * 0.703125 + 107)
   

    # window.blit(rotated_image ,rotated_rect)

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



track-2
startig point lap - x : 493 , y : 521 - 601
checpoint 1 - x : 454 , y : 416 - 488
checpoint 2 - x : 280 , y : 251 - 323 
checpoint 3 - x : 9-110 , y : 260
checpoint 4 - x : 724 , y : 114 - 179
checpoint 5 - x : 632-704 , y : 313

track-3

startig point lap - x : 494 , y : 522 - 600
checpoint 1 - x : 106-185 , y : 457
checpoint 2 - x : 194 , y : 113-194 
checpoint 3 - x : 686 , y : 114-180
checpoint 4 - x : 716 , y : 209-273
checpoint 5 - x : 785-879 , y : 480

track-4

startig point lap - x : 450 , y : 513 - 574
checpoint 1 - x : 117 , y : 509-572
checpoint 2 - x : 126-202 , y : 329 
checpoint 3 - x : 463 , y : 202-260
checpoint 4 - x : 720-781 , y : 301
checpoint 5 - x : 787 , y : 407-470


Testing Track
startig point lap - x : 450 , y : 121 - 192


'''


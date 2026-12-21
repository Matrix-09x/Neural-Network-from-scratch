import pygame

import numpy as np

import math 


import random

import matplotlib.pyplot as plt

pygame .init()




font  = pygame.font.Font(None,40)

font_render = font.render('NEURAL NETWORK',True,(80,210,230))

font_2 = pygame.font.Font(None,24)
font_2_render = font_2.render('8 INPUTS --> 8 HIDDEN --> 4 OUTPUTS',True,(150,180,195))
font_3 = pygame.font.Font(None,22)
font_4 = pygame.font.Font(None,20)
font_5 = pygame.font.Font(None,20)
font_6 = pygame.font.Font(None,20)
font_7 = pygame.font.Font(None,22)

window = pygame.display.set_mode((1440,800))

clock = pygame.time.Clock()


car_image = pygame.image.load('car.png')
scaled_car_image = pygame.transform.scale(car_image,(39,27))

custom_track = pygame.image.load('cutomtrack.png')
custom_track = pygame.transform.scale(custom_track,(1280,720))
displat_track = pygame.transform.smoothscale(custom_track,(490,276))
# print(custom_track.get_at((640,360)))
track_2 = pygame.image.load('Track2.png')
track_2 = pygame.transform.scale(track_2,(1280,720))
displat_track2 = pygame.transform.smoothscale(track_2,(490,276))

track_3 = pygame.image.load('Track3.png')
track_3 = pygame.transform.scale(track_3,(1280,720))
displat_track3 = pygame.transform.smoothscale(track_3,(490,276))

track_4 = pygame.image.load('Track4.png')
track_4 = pygame.transform.scale(track_4,(1280,720))
displat_track4 = pygame.transform.smoothscale(track_4,(490,276))
# print(custom_track.get_size())
road_mask1 = pygame.mask.from_threshold(custom_track,(40,40,40,255),(50,50,50,255))
yellow_mask = pygame.mask.from_threshold(custom_track,(255,200,0,255),(30,30,30,255))
road_mask1.draw(yellow_mask,(0,0))

road_mask2 = pygame.mask.from_threshold(track_2,(40,40,40,255),(50,50,50,255))
yellow_mask2 = pygame.mask.from_threshold(track_2,(255,200,0,255),(30,30,30,255))
road_mask2.draw(yellow_mask2,(0,0))

road_mask3 = pygame.mask.from_threshold(track_3,(40,40,40,255),(50,50,50,255))
yellow_mask3 = pygame.mask.from_threshold(track_3,(255,200,0,255),(30,30,30,255))
road_mask3.draw(yellow_mask3,(0,0))

road_mask4 = pygame.mask.from_threshold(track_4,(40,40,40,255),(50,50,50,255))
yellow_mask4 = pygame.mask.from_threshold(track_4,(255,200,0,255),(30,30,30,255))
road_mask4.draw(yellow_mask4,(0,0))



# print(f'Road_mask | {road_mask1.get_at((592,643))}')
# print(f'yellow mask | {yellow_mask.get_at((592,643))}')
# print(custom_track.get_at((592,643)))


running = True 



car_x , car_y = 577 , 629

rotate = 90


sensor_length  = 150 

sensor_angles = [0,-90,-60,-30,30,60,90]

# input_cords = [(940,150),(940,220),(940,290),(940,360),(940,430),(940,500),(940,570)]
# hidden_cords =[(1060,150),(1060,210),(1060,270),(1060,330),(1060,390),(1060,450),(1060,510),(1060,570)]
# output_cords = [(1190,250),(1190,315),(1190,385),(1190,455)]


def sensor_length_cal(car_x,car_y,rotate,sensorlength,surface,road_mask) :


    distance = 0 
    while distance < sensorlength :
        x_end = car_x - (distance * math.sin(math.radians(rotate)))
        y_end = car_y - (distance * math.cos(math.radians(rotate)))
        x_end = int(x_end)
        y_end = int(y_end)

        # color = surface.get_at((x_end,y_end))

        if (x_end < 0  or x_end >= 1280) or  y_end < 0 or y_end >= 720 :
            break 
        else :
            cords = road_mask.get_at((x_end,y_end))
            if cords != 1 :
                     break
           
            
            
        distance += 1


    return distance , x_end , y_end


def random_cords() :
     rng = random.Random(42)
     starts = []

     while len(starts) < 20 :
          x = rng.uniform(562,592)
          y = rng.uniform(614,644)
          angle = rng.uniform(83,97)

          if road_mask1.get_at((int(x), int(y))) == 1 :
               starts.append([x,y,angle])

     return starts

        

def normalization(distance,sensor_length) :
    output = []
    for i in distance :
        no = i/sensor_length
        output.append(no)

    output = np.array(output)

    return output



def activation(output) :
    if output > 0 :
        number = output 

    else :
        number = 0

    return number


def population_func(number) :
    population_parameter_list = []
    for i in range(1,number+1) :
        weights = np.random.uniform(-1,1,(8,8))
        biases = np.random.rand(8)
        output_weight = np.random.uniform(-1,1,(4,8))
        output_bias = np.random.rand(4)
        population_parameter_list.append([weights,biases,output_weight,output_bias])

    return population_parameter_list


def selection(fitness_scores,population) :
    selected_candidates = []

    fitness_scores = np.array(fitness_scores)
    sorted_fitness = np.argsort(fitness_scores)[::-1]
    top1 , top2 = sorted_fitness[0] , sorted_fitness[1]
    selected_candidates.extend([top1,top2])  

    for i in range(1,population-1):
        random_three = random.sample(range(0,len(fitness_scores)),k=3)
        best_candidate = max(random_three,key=lambda index :fitness_scores[index])
        selected_candidates.append(best_candidate)
            
    return selected_candidates


def mutation(paramerters) :
    for metrics in paramerters :
        for i in np.ndindex(metrics.shape) :
            per_parameter = random.uniform(0,1)
            if per_parameter <= 0.1 :
                replaced_number = metrics[i] + random.gauss(0,0.3)
                metrics[i] = replaced_number

    return paramerters

        



def cross0ver(selected_candidate,population) :

    new_generation = [] 
    elite_candiadate_1 , elite_candidate_2 =  population[selected_candidate[0]] , population[selected_candidate[1]]
    new_generation.extend((elite_candiadate_1 , elite_candidate_2))
    new_selected_candidate = selected_candidate[2:]
    random.shuffle(new_selected_candidate)
    

    

    for index,candidate in enumerate(new_selected_candidate) :
        if index % 2 ==  0 :
            parent_a = new_selected_candidate[index]
            parent_b = new_selected_candidate[index+1]
            metrices_a = population[parent_a]
            metrices_b = population[parent_b]

            weights_a , bias_a , output_weights_a , output_bias_a  =  metrices_a[0], metrices_a[1] , metrices_a[2] , metrices_a[3]
            weights_b , bias_b , output_weights_b , output_bias_b = metrices_b[0] , metrices_b[1] ,  metrices_b[2] , metrices_b[3]

            child_weight = []
            second_child_weight = []
           
            for a , b  in zip(weights_a,weights_b) :
                child_a_array = []
                child_b_array = []
                  
                for i,j in  zip(a,b) :
                    selceted_val = random.choice([i,j])
                    child_a_array.append(selceted_val)
                    if selceted_val == i :
                        child_b_array.append(j)
                    else :
                        child_b_array.append(i)
                child_a_array = np.array(child_a_array)
                child_b_array = np.array(child_b_array)


                child = child_a_array
                second_child = child_b_array
                child_weight.append(child)
                second_child_weight.append(second_child)

            child_weight = np.array(child_weight)
            second_child_weight = np.array(second_child_weight)

   
            child_a = []
            child_b = []
 
            for a,b in zip(bias_a,bias_b) :
               selceted_val = random.choice([a,b])
               child_a.append(selceted_val)

               if selceted_val == a :
                   child_b.append(b)

               else :
                   child_b.append(a)
            child_a = np.array(child_a)
            child_b = np.array(child_b)

            child_bias = child_a
            second_child_bias = child_b

            second_child_output_weight = []
            child_output_weights = []
           
            for a,b in zip(output_weights_a,output_weights_b) :

                child_a = []
                child_b = []
                for i,j in zip(a,b) :
                    
                    selceted_val = random.choice([i,j])
                    child_a.append(selceted_val)
                    if selceted_val == i :
                        child_b.append(j)
                    else :
                        child_b.append(i)

                child_a = np.array(child_a)
                child_b = np.array(child_b)

                child_output_weights.append(child_a)
                second_child_output_weight.append(child_b)

            child_output_weights = np.array(child_output_weights)
            second_child_output_weight = np.array(second_child_output_weight)

       
            child_a = []
            child_b = []

            for a,b in zip(output_bias_a,output_bias_b) :
                
               selceted_val = random.choice([a,b])
               child_a.append(selceted_val)

               if selceted_val == a :
                   child_b.append(b)

               else :
                   child_b.append(a)
                
              

            child_a  = np.array(child_a)
            child_b = np.array(child_b)

            child_output_bias = child_a
            second_child_output_bias = child_b
            
                
            child_parameters = [child_weight,child_bias,child_output_weights,child_output_bias]
            second_child_parameters =  [second_child_weight,second_child_bias,second_child_output_weight,second_child_output_bias]

      
                
            child_parameters = mutation(child_parameters)
                    
            second_child_parameters = mutation(second_child_parameters)
                    


            new_generation.append(child_parameters)
            new_generation.append(second_child_parameters)
            


    return new_generation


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


        

   

def fitness_function(lap_counter,checkpoint_progress ,distance,velocity) :

  
    norm_lap_counter = lap_counter
  
    norm_distance = min(distance/3000,1)
    norm_velocity = velocity/5
    score =  0.95 * ((6*norm_lap_counter + checkpoint_progress)/18) + 0.02 * norm_distance + 0.03 * norm_velocity                                                                                                                                        
    return score
    


def cal_population_diversity(population) :


    population_diff = []
    for ind,cars in enumerate(population) :
        for index, sec_car in enumerate(population) :
            car_diff = []
            if index >  ind :
                for  metrics_a,metrics_b in  zip(cars,sec_car) : 
                    diff =   abs(metrics_a - metrics_b)
                    diff = diff.flatten()
                    car_diff.append(diff)

                car_diff = np.concatenate(car_diff)
                avg = np.mean(car_diff)

                population_diff.append(avg)

    population_diff = np.array(population_diff)
   
    population_avg = np.mean(population_diff)

    return population_avg








def training(car_parameters,checkpoint_list,render) :

        track_1_dict = {
                'car_x' : 577,
                'car_y' : 629,
                'velocity' : 0,
                'lap_counter' : 0,
                'finished' : False,
                'timer' : 0,
                'rotate' : 90,
                'frame_survived' : 0,
                'total_speed' : 0 ,
                'checkpoint_progress' : 0,
                'total_distance' : 0,
                'avg_velocity' : None,
                'normalized_inputs' : None,
                'activated_values' : None,
                'output_layer' : None,
                'x_ends' : None,
                'y_ends' : None,
                'fitness' : None,
                'total_speed' : 0,
                'start_x' : 577,
                'start_y':629,
                'road_mask' : road_mask1
        }

        track_2_dict = {
                'car_x' : 668,
                'car_y' : 647,
                'velocity' : 0,
                'lap_counter' : 0,
                'finished' : False,
                'timer' : 0,
                'rotate' : 90,
                'frame_survived' : 0,
                'total_speed' : 0 ,
                'checkpoint_progress' : 0,
                'total_distance' : 0,
                'avg_velocity' : None,
                'normalized_inputs' : None,
                'activated_values' : None,
                'output_layer' : None,
                'x_ends' : None,
                'y_ends' : None,
                'total_speed' : 0,
                'fitness' : None,
                'start_x' : 668,
                'start_y':647,
                'road_mask' : road_mask2
        }

        track_3_dict = {
                'car_x' : 660,
                'car_y' : 643,
                'velocity' : 0,
                'lap_counter' : 0,
                'finished' : False,
                'timer' : 0,
                'rotate' : 90,
                'frame_survived' : 0,
                'total_speed' : 0 ,
                'checkpoint_progress' : 0,
                'total_distance' : 0,
                'avg_velocity' : None,
                'normalized_inputs' : None,
                'activated_values' : None,
                'output_layer' : None,
                'x_ends' : None,
                'y_ends' : None,
                'total_speed' : 0,
                'fitness' : None,
                'start_x' : 660,
                'start_y':643,
                'road_mask' : road_mask3
        }

        track_4_dict = {
                'car_x' : 590,
                'car_y' : 619,
                'velocity' : 0,
                'lap_counter' : 0,
                'finished' : False,
                'timer' : 0,
                'rotate' : 90,
                'frame_survived' : 0,
                'total_speed' : 0 ,
                'checkpoint_progress' : 0,
                'total_distance' : 0,
                'avg_velocity' : None,
                'normalized_inputs' : None,
                'activated_values' : None,
                'output_layer' : None,
                'x_ends' : None,
                'y_ends' : None,
                'total_speed' : 0,
                'fitness' : None,
                'start_x' : 590,
                'start_y':619,
                'road_mask' : road_mask4
        }

        tracks = [track_1_dict,track_2_dict,track_3_dict,track_4_dict]
        weights , biases , output_weight , output_bias = car_parameters
        # checkpoint_progress = 0
        # lap_counter = 0
        # velocity = 0 
        # total_distance = 0
        # lap_counter = 0
        # timer = 0
        timer_limit = 600
        # total_speed = 0
        # car_x = st_car_x
        # car_y = st_car_y
        rotate = 90
        max_speed = 5
        max_braking = 0.2
        max_steering = 3
        acceleration = 0.1
        # frame_survived = 0 

        offset_index = [(0,35),(500,35),(0,455),(500,455)]
        input_cords_1  = [(1025, y) for y in range(115, 241, 18)]
        hidden_cords_1 = [(1180, y) for y in range(115, 241, 18)]
        output_cords_1 = [(1335, y) for y in [139, 163, 187, 211]]

        input_cords_2  = [(1025, y) for y in range(275, 401, 18)]
        hidden_cords_2 = [(1180, y) for y in range(275, 401, 18)]
        output_cords_2 = [(1335, y) for y in [299, 323, 347, 371]]

        input_cords_3  = [(1025, y) for y in range(435, 561, 18)]
        hidden_cords_3 = [(1180, y) for y in range(435, 561, 18)]
        output_cords_3 = [(1335, y) for y in [459, 483, 507, 531]]

        input_cords_4  = [(1025, y) for y in range(595, 721, 18)]
        hidden_cords_4 = [(1180, y) for y in range(595, 721, 18)]
        output_cords_4 = [(1335, y) for y in [619, 643, 667, 691]]
                
        network_cords = [(input_cords_1,hidden_cords_1,output_cords_1),
                         (input_cords_2,hidden_cords_2,output_cords_2),
                         (input_cords_3,hidden_cords_3,output_cords_3),
                         (input_cords_4,hidden_cords_4,output_cords_4)
                         ]
        

        while any(track.get('finished') == False for track in tracks ) :
            

            for index,track in enumerate(tracks) :
                    if track['finished'] != True :
                        checkpoint_l = checkpoint_list[index]
                        if track['timer'] >= timer_limit :
                                track['avg_velocity'] = track['total_speed'] / track['frame_survived']
                                track['car_x'] , track['car_y'] = track['start_x'],track['start_y']
                                track['rotate'] = 90
                                track['velocity'] = 0
                                track['fitness'] = fitness_function(track['lap_counter'],track['checkpoint_progress'],track['total_distance'],track['avg_velocity'])
                              
                                track['frame_survived'] = 0
                                track['checkpoint_progress'] = 0
                                track['finished'] = True
                                track['total_speed'] = 0
                                continue
                        
                        if track['lap_counter'] >= 3 :
                                track['avg_velocity'] = track['total_speed'] / track['frame_survived']
                                track['car_x'] , track['car_y'] = track['start_x'],track['start_y']
                                track['rotate'] = 90
                                track['fitness'] = fitness_function(track['lap_counter'],track['checkpoint_progress'],track['total_distance'],track['avg_velocity'])
                              
                                track['frame_survived'] = 0
                                track['checkpoint_progress'] = 0
                                track['velocity'] = 0
                                track['finished'] = True
                                track['total_speed'] = 0
                                continue

                        track['timer']  += 1
                        

                        track['frame_survived'] += 1

                        for event in pygame.event.get() :
                            if event.type == pygame.QUIT :
                                running = False


                            
                        color = window.get_at((track['car_x'],track['car_y']))

                        keys = pygame.key.get_pressed()

                
                    
                        current_car_x = track['car_x'] 
                        current_car_y = track['car_y']

                        track['car_x'] -=  track['velocity'] * math.sin(math.radians(track['rotate']))
                        track['car_y'] -= track['velocity'] * math.cos(math.radians(track['rotate']))

                        if track['car_x']  > checkpoint_l[0][0]  and current_car_x <= checkpoint_l[0][0] and current_car_y >=  checkpoint_l[0][1] and current_car_y <= checkpoint_l[0][2] :
                                track['avg_velocity'] = track['total_speed'] / track['frame_survived']
                                track['car_x'] , track['car_y'] = track['start_x'],track['start_y']
                                track['rotate'] = 90
                              
                                track['fitness'] = fitness_function(track['lap_counter'],track['checkpoint_progress'],track['total_distance'],track['avg_velocity'])
                          
                                track['frame_survived'] = 0
                                track['checkpoint_progress'] = 0
                                track['finished'] = True
                                track['total_speed'] = 0
                                track['velocity'] = 0
                                continue

                        checkpoint_1 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[1][0],checkpoint_l[1][1],checkpoint_l[1][2],checkpoint_l[1][3],checkpoint_l[1][4])
                        checkpoint_2 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[2][0],checkpoint_l[2][1],checkpoint_l[2][2],checkpoint_l[2][3],checkpoint_l[2][4])
                        checkpoint_3 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[3][0],checkpoint_l[3][1],checkpoint_l[3][2],checkpoint_l[3][3],checkpoint_l[3][4])
                        checkpoint_4 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[4][0],checkpoint_l[4][1],checkpoint_l[4][2],checkpoint_l[4][3],checkpoint_l[4][4])
                        checkpoint_5 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[5][0],checkpoint_l[5][1],checkpoint_l[5][2],checkpoint_l[5][3],checkpoint_l[5][4])
                        lap_checker = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[0][0],checkpoint_l[0][1],checkpoint_l[0][2],checkpoint_l[0][3],checkpoint_l[0][4])
                                                                                                                                                                                                                                                                                                            
                                                                                                                                                                                                                                                                                                                        
                        if track['checkpoint_progress'] == 0 :
                            if checkpoint_1 :
                                track['timer'] = 0
                                track['checkpoint_progress'] += 1 

                        elif track['checkpoint_progress'] == 1 :
                            if checkpoint_2 :
                                track['timer'] = 0
                                track['checkpoint_progress'] += 1 

                        elif track['checkpoint_progress'] == 2 :
                            if checkpoint_3 :
                                track['timer'] = 0
                                track['checkpoint_progress'] += 1

                        elif track['checkpoint_progress'] == 3 : 
                            if checkpoint_4 :
                                track['timer'] = 0
                                track['checkpoint_progress'] += 1

                        elif track['checkpoint_progress'] == 4 :
                            if checkpoint_5 :
                                track['timer'] = 0
                                track['checkpoint_progress'] += 1 

                        elif track['checkpoint_progress'] == 5 :
                            if lap_checker :
                                track['lap_counter'] += 1
                                track['checkpoint_progress'] = 0
                                track['timer'] = 0



                        distance_travelled = math.sqrt((track['car_x']-current_car_x)**2 + (track['car_y'] - current_car_y)**2)

                        track['total_distance'] += distance_travelled
                        track['avg_velocity'] = track['total_speed']/track['frame_survived']
                        # temp_fitness = fitness_function(lap_counter,checkpoint_progress,total_distance,avg_velocity)
                                                                                                                    

                            
                
                        

                        distances = []
                        track['x_ends'] = []
                        track['y_ends'] = []
                        
                        for i in  sensor_angles :

                            distance, x_end , y_end = sensor_length_cal(track['car_x'],track['car_y'],track['rotate']+i,sensor_length,custom_track,track['road_mask'])

                            distances.append(distance)                                                                     
                            track['x_ends'].append(x_end)
                            track['y_ends'].append(y_end)

                        track['normalized_inputs'] = normalization(distances,sensor_length)
                        input_velocity = track['velocity']/max_speed
                        track['normalized_inputs'] = np.append(track['normalized_inputs'],input_velocity)
                    


                        layer_output = np.dot(weights,track['normalized_inputs']) + biases
                    
                    

                        track['activated_values'] = []

                        for index,i in enumerate(layer_output):
                        
                            value = activation(i)
                            track['activated_values'].append(value)

                        track['activated_values'] = np.array(track['activated_values'])
                    
                        track['output_layer'] = np.dot(output_weight,track['activated_values']) + output_bias

                        
                        output_activated_values = 1/(1+ np.exp(-track['output_layer']))
                    

                        drive = output_activated_values[2] - output_activated_values[3]
                    
            
                        
                        act_acclearation = drive * acceleration
                        track['velocity'] = track['velocity'] + act_acclearation
            
                        track['velocity'] = track['velocity'] * 0.99
                        track['velocity']  = min(5,track['velocity'])
                        track['velocity'] = max(track['velocity'],-5)
                        track['total_speed'] += abs(track['velocity'])

                        
                        steering = output_activated_values[0] - output_activated_values[1]
                        rotation_change = max_steering * steering 
                        track['rotate'] = track['rotate'] + rotation_change

                        correct_position = False 

                        # if  ((track['car_x']- 640)**2/500**2) + ((track['car_y'] - 360 )**2/300**2) < 1 and ((track['car_x'] - 640)**2/400**2) + ((track['car_y']-  360)**2/200**2) > 1  :
                        if (track['car_x'] > 0 and track['car_x'] < 1280)  and (track['car_y'] > 0 and track['car_y']  < 720)  :
                            cords = track['road_mask'].get_at((int(track['car_x']),int(track['car_y']))) 
                            if cords == 1 :

                                correct_position = True
                    
                        if not correct_position :
                                track['avg_velocity'] = track['total_speed'] / track['frame_survived']
                                track['car_x'] , track['car_y'] = track['start_x'],track['start_y']
                                track['rotate'] = 90
                                track['fitness'] = fitness_function(track['lap_counter'],track['checkpoint_progress'],track['total_distance'],track['avg_velocity'])
                          
                                track['frame_survived'] = 0
                                track['checkpoint_progress'] = 0
                                track['finished'] = True
                                track['total_speed'] = 0
                                track['velocity'] = 0
                                continue



            
            if render :
                            window.fill('green')
                            
                            window.blit(displat_track,(0,35))
                            window.blit(displat_track2,(500,35))
                            window.blit(displat_track3,(0,445))
                            window.blit(displat_track4,(500,445))
                            pygame.draw.rect(window,(10,14,28),(1000,0,440,800))


                            for track_index,track in enumerate(tracks) :
                                 
                                rotated_image = pygame.transform.rotate(scaled_car_image,track['rotate'])
                                
                                rotated_rect = rotated_image.get_rect()
                                
                                rotated_rect.center =  (track['car_x']* 0.3828125 + offset_index[track_index][0], track['car_y'] * 0.3828125 + offset_index[track_index][1])
                                window.blit(rotated_image,rotated_rect)
                                for x_e,y_e in zip(track['x_ends'],track['y_ends']) :
                                
                                                        pygame.draw.line(window,'yellow',[track['car_x'] * 0.3828125+ offset_index[track_index][0],track['car_y']*0.3828125 + offset_index[track_index][1]],[x_e*0.3828125 + offset_index[track_index][0],y_e*0.3828125 + offset_index[track_index][1]],width=1)
                                                    
                                for index,i in enumerate(network_cords[track_index][0]):
                                
                                        for index_2, h in enumerate(network_cords[track_index][1]) :
                                                            weightss = weights[index_2][index]
                                                            weightss_mag= abs(weights[index_2][index])
                                                            brightness = min(int(weightss_mag*255),255)
                                                            # print(brightness)
                                                            
                                                            if weightss > 0 :
                                                                pygame.draw.line(window,(0,int(brightness),int(brightness)),i,h,1)
                                                            elif weightss < 0 :
                                                                pygame.draw.line(window,(int(brightness * 0.7),0,int(brightness)),i,h,1)
                                                            else :
                                                                pygame.draw.line(window,(65,75,95),i,h,1)
                                for index,h in enumerate(network_cords[track_index][1]) :
                                                        for index_2,o in enumerate(network_cords[track_index][2]) :
                                                            out_weights = output_weight[index_2][index]
                                                            out_weightss_mag = abs(output_weight[index_2][index])
                                                            brightness = min(int(out_weightss_mag*255),255)
                                
                                                            if out_weights > 0 :
                                                                pygame.draw.line(window,(0,int(brightness),int(brightness)),h,o,1)
                                
                                                            elif out_weights < 0 :
                                                                pygame.draw.line(window,(int(brightness * 0.7),0,int(brightness)),h,o,1)
                                
                                                            else :
                                                                pygame.draw.line(window,(65,75,95),h,o,1)
                                for i,n in zip(network_cords[track_index][0],track['normalized_inputs']) :
                                                        brightness = max(0,min(int(n*255),255))
                                                        pygame.draw.circle(window,(0,110,145),i,7)
                                                        pygame.draw.circle(window,(0,200,230),i,5,width=2)
                                                        pygame.draw.circle(window,(int(brightness * 0.08),int(brightness*0.39),int(brightness)),i,3)
                                
                                for i,a in zip(network_cords[track_index][1],track['activated_values']) :
                                                        acti = min(a,1)
                                                        brightness = int(acti * 255)
                                                        pygame.draw.circle(window,(145,45,210),i,7)
                                                        pygame.draw.circle(window,(190,70,255),i,5,width=3)
                                                        pygame.draw.circle(window,(int(brightness),0,int(brightness)),i,3)
                                
                                selected = np.argmax(track['output_layer'])
                                for index,i in enumerate(network_cords[track_index][2]) :
                                                        pygame.draw.circle(window,(0,100,45),i,7)
                                                        pygame.draw.circle(window,(0,200,100),i,5,width=2)
                                                        if index == selected :
                                                            pygame.draw.circle(window,(0,255,0),i,3)
                                                        else :
                                                            pygame.draw.circle(window,(0,80,0),i,3)
                                                        
                                
                            window.blit(font_render,(1058,30))
                            window.blit(font_2_render,(1050 , 75))

                            pygame.display.flip()
                            clock.tick(60)




                            # window.blit(font_3_render,(910,105))
                            # window.blit(font_7_render,(1190,105))
                                        
                            # font_4_render = font_4.render(f'Current fitness score : {temp_fitness:.3f}',True,(100,220,140))
                            # if fitness_scores == [] :
                            #                         font_5_render = font_5.render(f'Best fitness : -----',True,(100,220,140))
                            #                         font_6_render = font_6.render(f'Average fitness : -----',True,(100,220,140))
                            # else :
                            #                         font_5_render = font_5.render(f'Best fitness : {max(fitness_scores):.3f}',True,(100,220,140))
                            #                         font_6_render = font_6.render(f'Average fitness : {sum(fitness_scores)/len(fitness_scores):.3f}',True,(100,220,140))
                                                                                                                            
                            # # window.blit(font_4_render,(910,600))
                            # window.blit(font_5_render,(1156,600))
                            # window.blit(font_6_render,(910,620))
                                                                                                                  
                                            
                                                                                                       
                                            
                                            
                                    
                            
                            

                            
                            # window.blit(rotated_image ,rotated_rect)
                                                
                            # pygame.display.flip()
                            # clock.tick(60)

               
            

        return track_1_dict, track_2_dict, track_3_dict , track_4_dict





def evaluation(best_car_parameters,run,starts,render,checkpoint_list) :
        weights , biases , output_weight , output_bias = best_car_parameters
        success = 0
        track_1_dict = {
                'car_x' : starts[0],
                'car_y' : 629,
                'velocity' : 0,
                'lap_counter' : 0,
                'finished' : False,
                'timer' : 0,
                'rotate' : 90,
                'frame_survived' : 0,
                'total_speed' : 0 ,
                'checkpoint_progress' : 0,
                'total_distance' : 0,
                'avg_velocity' : None,
                'normalized_inputs' : None,
                'activated_values' : None,
                'output_layer' : None,
                'x_ends' : None,
                'y_ends' : None,
                'fitness' : None,
                'total_speed' : 0,
                'start_x' : 577,
                'start_y':629,
                'road_mask' : road_mask1,
                'success' : 0
        }

        track_2_dict = {
                'car_x' : 668,
                'car_y' : 647,
                'velocity' : 0,
                'lap_counter' : 0,
                'finished' : False,
                'timer' : 0,
                'rotate' : 90,
                'frame_survived' : 0,
                'total_speed' : 0 ,
                'checkpoint_progress' : 0,
                'total_distance' : 0,
                'avg_velocity' : None,
                'normalized_inputs' : None,
                'activated_values' : None,
                'output_layer' : None,
                'x_ends' : None,
                'y_ends' : None,
                'total_speed' : 0,
                'fitness' : None,
                'start_x' : 668,
                'start_y':647,
                'road_mask' : road_mask2,
                'success' : 0
        }

        track_3_dict = {
                'car_x' : 660,
                'car_y' : 643,
                'velocity' : 0,
                'lap_counter' : 0,
                'finished' : False,
                'timer' : 0,
                'rotate' : 90,
                'frame_survived' : 0,
                'total_speed' : 0 ,
                'checkpoint_progress' : 0,
                'total_distance' : 0,
                'avg_velocity' : None,
                'normalized_inputs' : None,
                'activated_values' : None,
                'output_layer' : None,
                'x_ends' : None,
                'y_ends' : None,
                'total_speed' : 0,
                'fitness' : None,
                'start_x' : 660,
                'start_y':643,
                'road_mask' : road_mask3,
                'success' : 0
        }

        track_4_dict = {
                'car_x' : 590,
                'car_y' : 619,
                'velocity' : 0,
                'lap_counter' : 0,
                'finished' : False,
                'timer' : 0,
                'rotate' : 90,
                'frame_survived' : 0,
                'total_speed' : 0 ,
                'checkpoint_progress' : 0,
                'total_distance' : 0,
                'avg_velocity' : None,
                'normalized_inputs' : None,
                'activated_values' : None,
                'output_layer' : None,
                'x_ends' : None,
                'y_ends' : None,
                'total_speed' : 0,
                'fitness' : None,
                'start_x' : 590,
                'start_y':619,
                'road_mask' : road_mask4,
                'success' : 0
        }

        tracks = [track_1_dict,track_2_dict,track_3_dict,track_4_dict]
        weights , biases , output_weight , output_bias = best_car_parameters
        # checkpoint_progress = 0
        # lap_counter = 0
        # velocity = 0 
        # total_distance = 0
        # lap_counter = 0
        # timer = 0
        timer_limit = 600
        # total_speed = 0
        # car_x = st_car_x
        # car_y = st_car_y
        rotate = 90
        max_speed = 5
        max_braking = 0.2
        max_steering = 3
        acceleration = 0.1


        # frame_survived = 0 

        for i in range(0,run) :
                for index , track in enumerate(tracks) : 
                    track['car_x'] = starts[i][0]
                    track['car_y'] = starts[i][1]
                    track['rotate']  = starts[i][2]
                    track['total_distance'] = 0
                    track['frame_survived'] = 0
                    track['checkpoint_progress'] = 0
                    track['total_speed'] = 0
                    track['velocity'] = 0
                    track['lap_counter'] = 0
                    track['timer'] = 0
                    track['finished'] = False
                while any(track.get('finished') == False for track in tracks ) :


                    for index,track in enumerate(tracks) :

                        
                            if track['finished'] != True :
                                checkpoint_l = checkpoint_list[index]
                                if track['timer'] >= timer_limit :
                                        track['finished'] = True
                                        continue
                                
                                if track['lap_counter'] >= 3 :
                                        track['finished'] = True
                                        track['success'] += 1
                                        continue

                                track['timer']  += 1
                                

                                track['frame_survived'] += 1

                                for event in pygame.event.get() :
                                    if event.type == pygame.QUIT :
                                        running = False


                                    
                                color = window.get_at((track['car_x'],track['car_y']))

                                keys = pygame.key.get_pressed()

                        
                            
                                current_car_x = track['car_x'] 
                                current_car_y = track['car_y']

                                track['car_x'] -=  track['velocity'] * math.sin(math.radians(track['rotate']))
                                track['car_y'] -= track['velocity'] * math.cos(math.radians(track['rotate']))

                                if track['car_x']  > checkpoint_l[0][0]  and current_car_x <= checkpoint_l[0][0] and current_car_y >=  checkpoint_l[0][1] and current_car_y <= checkpoint_l[0][2] :
                                        track['finished'] = True      
                                        continue
                                
                                checkpoint_1 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[1][0],checkpoint_l[1][1],checkpoint_l[1][2],checkpoint_l[1][3],checkpoint_l[1][4])
                                checkpoint_2 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[2][0],checkpoint_l[2][1],checkpoint_l[2][2],checkpoint_l[2][3],checkpoint_l[2][4])
                                checkpoint_3 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[3][0],checkpoint_l[3][1],checkpoint_l[3][2],checkpoint_l[3][3],checkpoint_l[3][4])
                                checkpoint_4 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[4][0],checkpoint_l[4][1],checkpoint_l[4][2],checkpoint_l[4][3],checkpoint_l[4][4])
                                checkpoint_5 = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[5][0],checkpoint_l[5][1],checkpoint_l[5][2],checkpoint_l[5][3],checkpoint_l[5][4])
                                lap_checker = lap_completion(current_car_x,current_car_y,track['car_x'],track['car_y'],checkpoint_l[0][0],checkpoint_l[0][1],checkpoint_l[0][2],checkpoint_l[0][3],checkpoint_l[0][4])
                                                                                                                                                                                                                                                                                                                    
                                                                                                                                                                                                                                                                                                                                
                                if track['checkpoint_progress'] == 0 :
                                    if checkpoint_1 :
                                        track['timer'] = 0
                                        track['checkpoint_progress'] += 1 

                                elif track['checkpoint_progress'] == 1 :
                                    if checkpoint_2 :
                                        track['timer'] = 0
                                        track['checkpoint_progress'] += 1 

                                elif track['checkpoint_progress'] == 2 :
                                    if checkpoint_3 :
                                        track['timer'] = 0
                                        track['checkpoint_progress'] += 1

                                elif track['checkpoint_progress'] == 3 : 
                                    if checkpoint_4 :
                                        track['timer'] = 0
                                        track['checkpoint_progress'] += 1

                                elif track['checkpoint_progress'] == 4 :
                                    if checkpoint_5 :
                                        track['timer'] = 0
                                        track['checkpoint_progress'] += 1 

                                elif track['checkpoint_progress'] == 5 :
                                    if lap_checker :
                                        track['lap_counter'] += 1
                                        track['checkpoint_progress'] = 0
                                        track['timer'] = 0



                                distance_travelled = math.sqrt((track['car_x']-current_car_x)**2 + (track['car_y'] - current_car_y)**2)

                                track['total_distance'] += distance_travelled
                                track['avg_velocity'] = track['total_speed']/track['frame_survived']
                                # temp_fitness = fitness_function(lap_counter,checkpoint_progress,total_distance,avg_velocity)
                                                                                                                            

                                    
                        
                                

                                distances = []
                                track['x_ends'] = []
                                track['y_ends'] = []
                                
                                for i in  sensor_angles :

                                    distance, x_end , y_end = sensor_length_cal(track['car_x'],track['car_y'],track['rotate']+i,sensor_length,custom_track,track['road_mask'])

                                    distances.append(distance)                                                                     
                                    track['x_ends'].append(x_end)
                                    track['y_ends'].append(y_end)

                                track['normalized_inputs'] = normalization(distances,sensor_length)
                                input_velocity = track['velocity']/max_speed
                                track['normalized_inputs'] = np.append(track['normalized_inputs'],input_velocity)
                            


                                layer_output = np.dot(weights,track['normalized_inputs']) + biases
                            
                            

                                track['activated_values'] = []

                                for index,i in enumerate(layer_output):
                                
                                    value = activation(i)
                                    track['activated_values'].append(value)

                                track['activated_values'] = np.array(track['activated_values'])
                            
                                track['output_layer'] = np.dot(output_weight,track['activated_values']) + output_bias

                                
                                output_activated_values = 1/(1+ np.exp(-track['output_layer']))
                            

                                drive = output_activated_values[2] - output_activated_values[3]
                            
                    
                                
                                act_acclearation = drive * acceleration
                                track['velocity'] = track['velocity'] + act_acclearation
                    
                                track['velocity'] = track['velocity'] * 0.99
                                track['velocity']  = min(5,track['velocity'])
                                track['velocity'] = max(track['velocity'],-5)
                                track['total_speed'] += abs(track['velocity'])

                                
                                steering = output_activated_values[0] - output_activated_values[1]
                                rotation_change = max_steering * steering 
                                track['rotate'] = track['rotate'] + rotation_change

                                correct_position = False 

                                # if  ((track['car_x']- 640)**2/500**2) + ((track['car_y'] - 360 )**2/300**2) < 1 and ((track['car_x'] - 640)**2/400**2) + ((track['car_y']-  360)**2/200**2) > 1  :
                                if (track['car_x'] > 0 and track['car_x'] < 1280)  and (track['car_y'] > 0 and track['car_y']  < 720)  :
                                    cords = track['road_mask'].get_at((int(track['car_x']),int(track['car_y']))) 
                                    if cords == 1 :

                                        correct_position = True
                            
                                if not correct_position :
                                        track['finished'] = True
                                        continue

      
        success_percent_1  =  track_1_dict['success']/run  * 100 
        success_percent_2  =  track_2_dict['success']/run  * 100 
        success_percent_3  =  track_3_dict['success']/run  * 100 
        success_percent_4  =  track_4_dict['success']/run  * 100 

        if all([success_percent_1 >= 90,success_percent_2 >= 90 , success_percent_3 >= 90,success_percent_4 >= 90]) :
             return True

        else :
            return False

   




# data = np.load('best_car.npz')
# parameters = (data['weights'],data['biases'],data['output_weight'],data['output_bias'])
# starts = random_cords()

# success_percent = evaluation(parameters,20,starts,True)



hard_maxx = 1000


population = population_func(100)

frame_survived = 0

fitness_scores = []

parameters_list = []


g = 0


acceleration = 0.1
max_speed = 5 
friction = 0.99
max_braking  = 0.2
max_steering = 3

best_fitness = []
max_lap_count = []
avg_fitness = []
population_diversity_list = []
best_car_index = []

total_generation = 300

gen_parameters_l = []

gen_tracker = True

last_test_gen = -10000
                                                                                                       

                                                                                                                                                                                                                      
checkpoint_list = [[[593,592,704,'vertical','left'],[219,593,701,'vertical','left'],[181,309,415,'vertical','left'],[732,71,175,'vertical','right'],[1062,623,700,'vertical','left'],[558,612,761,'horizontal','downward']],
                    [[701,588,702,'vertical','left'],[645,439,541,'vertical','right'],[398,204,307,'vertical','left'],[217,12,156,'horizontal','upward'],[1029,9,102,'vertical','right'],[293,898,1001,'horizontal','downward']],
                    [[702,590,701,'vertical','left'],[497,150,263,'horizontal','upward'],[275,8,123,'vertical','right'],[975,9,103,'vertical','right'],[1018,145,236,'vertical','left'],[530,1116,1249,'horizontal','downward']],
                    [[640,577,664,'vertical','left'],[166,571,661,'vertical','left'],[315,179,287,'horizontal','upward'],[658,135,217,'vertical','right'],[275,1024,1110,'horizontal','downward'],[1118,426,516,'vertical','right']]
                   ]


while gen_tracker and g < total_generation: 

    g += 1 
    font_3_render = font_3.render(f'Generation {g}',True,(150,180,195))
    print(f'generation no : {g}')
    car_distance_list_1 = []
    lap_counter_list_1 = []
    fitness_scores_1 = []
    car_distance_list_2 = []
    lap_counter_list_2 = []
    fitness_scores_2 = []
    car_distance_list_3 = []
    lap_counter_list_3 = []
    fitness_scores_3 = []
    car_distance_list_4 = []
    lap_counter_list_4 = []
    fitness_scores_4 = []
    gen_parameters_l.append(population)
    combines_fitness_list = []
    combined_lap_counter = []

    qualified = []
    for index,popu in enumerate(population):

        font_7_render = font_7.render(f'Car {index+1} / {len(population)}',True,(150,180,195))
        render = (index == 0  and g % 10 == 0)
        track_1 , track_2 , track_3 , track_4 = training(popu,checkpoint_list,render)
        combined_fitness = (track_1['fitness'] + track_2['fitness'] + track_3['fitness'] + track_4['fitness'])/4
        combines_fitness_list.append(combined_fitness)
        if all([track_1['lap_counter'] >= 3 , track_2['lap_counter'] >= 3 , track_3['lap_counter'] >= 3 , track_4['lap_counter'] >= 3 ]) :
             qualified.append(index)
        lap_counter_list_1.append(track_1['lap_counter'])
        lap_counter_list_2.append(track_2['lap_counter'])
        lap_counter_list_3.append(track_3['lap_counter'])
        lap_counter_list_4.append(track_4['lap_counter'])

        combined_lap_counter.extend([track_1['lap_counter'],track_2['lap_counter'],track_3['lap_counter'],track_4['lap_counter']])
        fitness_scores_1.append(track_1['fitness'])
        fitness_scores_2.append(track_2['fitness'])
        fitness_scores_3.append(track_3['fitness'])
        fitness_scores_4.append(track_4['fitness'])

        car_distance_list_1.append(track_1['total_distance'])
        car_distance_list_2.append(track_2['total_distance'])
        car_distance_list_3.append(track_3['total_distance'])
        car_distance_list_4.append(track_4['total_distance'])
    


    diversity = cal_population_diversity(population)
    selected_candidate = selection(combines_fitness_list,100)
    new_generation = cross0ver(selected_candidate,population)

    com_fit_ar = np.array(combines_fitness_list)
    best_car_index.append(np.argmax(com_fit_ar))
    best_fitness.append(max(combines_fitness_list))

    population = new_generation
    if qualified :
           if g - last_test_gen >= 20:
                  print('Testing has started')
                  last_test_gen = g 
                  com_best_ar = np.array(best_fitness)
                  best_cargen_index = np.argmax(com_best_ar)

                  best_car_parameters = gen_parameters_l[-1][qualified[-1]]
                  weights , biases , output_weight , output_bias  = best_car_parameters
                  np.savez('best_car.npz',weights=weights,biases=biases,output_weight=output_weight,output_bias=output_bias)

                  starts = random_cords()

                  success_per = evaluation(best_car_parameters,20,starts,False,checkpoint_list)

                  if success_per  :
                         gen_tracker = False
                         np.savez('best_car.npz',weights=weights,biases=biases,output_weight=output_weight,output_bias=output_bias)

                  else :
                         total_generation = min(max(total_generation,g+100),hard_maxx)
                     





    # if render :
    #                         window.fill('green')
                            
    #                         window.blit(displat_track,(0,52))
    #                         window.blit(displat_track2,(455,52))
    #                         window.blit(displat_track3,(0,417))
    #                         window.blit(displat_track4,(455,417))
    #                         pygame.draw.rect(window,(10,14,28),(900,0,380,720))
                            
    #                         rotated_image = pygame.transform.rotate(scaled_car_image,rotate)
                            
    #                         rotated_rect = rotated_image.get_rect()
                            
    #                         rotated_rect.center =  (car_x* 0.3828125 , car_y * 0.34765625 + 52)
    #                         window.blit(font_render,(958,30))
    #                         window.blit(font_2_render,(950 , 75))
    #                         # window.blit(font_3_render,(910,105))
    #                         # window.blit(font_7_render,(1190,105))
                                        
    #                         # font_4_render = font_4.render(f'Current fitness score : {temp_fitness:.3f}',True,(100,220,140))
    #                         if fitness_scores == [] :
    #                                                 font_5_render = font_5.render(f'Best fitness : -----',True,(100,220,140))
    #                                                 font_6_render = font_6.render(f'Average fitness : -----',True,(100,220,140))
    #                         else :
    #                                                 font_5_render = font_5.render(f'Best fitness : {max(fitness_scores):.3f}',True,(100,220,140))
    #                                                 font_6_render = font_6.render(f'Average fitness : {sum(fitness_scores)/len(fitness_scores):.3f}',True,(100,220,140))
                                                                                                                            
    #                         # window.blit(font_4_render,(910,600))
    #                         window.blit(font_5_render,(1156,600))
    #                         window.blit(font_6_render,(910,620))
    #                         for index,i in enumerate(input_cords):
    #                                 for index_2, h in enumerate(hidden_cords) :
    #                                                     weightss = weights[index_2][index]
    #                                                     weightss_mag= abs(weights[index_2][index])
    #                                                     brightness = min(int(weightss_mag*255),255)
                                                        
    #                                                     if weightss > 0 :
    #                                                         pygame.draw.line(window,(0,brightness,brightness),i,h,1)
    #                                                     elif weightss < 0 :
    #                                                         pygame.draw.line(window,(int(brightness * 0.7),0,brightness),i,h,1)
    #                                                     else :
    #                                                         pygame.draw.line(window,(65,75,95),i,h,1)
                            
                                                                                                                  
    #                         for index,h in enumerate(hidden_cords) :
    #                                                 for index_2,o in enumerate(output_cords) :
    #                                                     out_weights = output_weight[index_2][index]
    #                                                     out_weightss_mag = abs(output_weight[index_2][index])
    #                                                     brightness = min(int(out_weightss_mag*255),255)
                            
    #                                                     if out_weights > 0 :
    #                                                         pygame.draw.line(window,(0,brightness,brightness),h,o,1)
                            
    #                                                     elif out_weights < 0 :
    #                                                         pygame.draw.line(window,(int(brightness * 0.7),0,brightness),h,o,1)
                            
    #                                                     else :
    #                                                         pygame.draw.line(window,(65,75,95),h,o,1)
                                            
                                                                                                       
    #                         for i,n in zip(input_cords,normalized_inputs) :
    #                                                 brightness = int(n * 255)
    #                                                 pygame.draw.circle(window,(0,110,145),i,19)
    #                                                 pygame.draw.circle(window,(0,200,230),i,14,width=2)
    #                                                 pygame.draw.circle(window,(int(brightness * 0.08),int(brightness*0.39),brightness),i,12)
                            
    #                         for i,a in zip(hidden_cords,activated_values) :
    #                                                 acti = min(a,1)
    #                                                 brightness = int(acti * 255)
    #                                                 pygame.draw.circle(window,(145,45,210),i,19)
    #                                                 pygame.draw.circle(window,(190,70,255),i,15,width=3)
    #                                                 pygame.draw.circle(window,(brightness,0,brightness),i,12)
                            
    #                         selected = np.argmax(output_layer)
    #                         for index,i in enumerate(output_cords) :
    #                                                 pygame.draw.circle(window,(0,100,45),i,19)
    #                                                 pygame.draw.circle(window,(0,200,100),i,14,width=2)
    #                                                 if index == selected :
    #                                                     pygame.draw.circle(window,(0,255,0),i,12)
    #                                                 else :
    #                                                     pygame.draw.circle(window,(0,80,0),i,12)
                                                    
                                            
                                            
                                    
                            
                            
    #                         for x_e,y_e in zip(x_ends,y_ends) :
                            
    #                                                 pygame.draw.line(window,'yellow',[car_x * 0.34765625,car_y*0.34765625 + 52],[x_e*0.34765625,y_e*0.34765625 + 52],width=1)
                                                

                            
    #                         window.blit(rotated_image ,rotated_rect)
                                                
    #                         pygame.display.flip()
    #                         clock.tick(60)

    



    










        # weights = popu[0]
        # biases = popu[1]
        # output_weight = popu[2]
        # output_bias = popu[3]
        
        # total_distance = 0
        # lap_counter = 0
        # timer = 0
        # timer_limit = 600
        # total_speed = 0



#         while running :
             

#             if timer >= timer_limit :
#                 avg_velocity = total_speed / frame_survived
#                 car_x , car_y = 577 , 629 
#                 rotate = 90
#                 fitness = fitness_function(lap_counter,checkpoint_progress,total_distance,avg_velocity)
#                 fitness_scores.append(fitness)
#                 car_distance_list.append(total_distance)
#                 total_distance = 0
#                 lap_counter_list.append(lap_counter)
#                 frame_survived = 0
#                 checkpoint_progress = 0
#                 break 
                

#             if lap_counter >= 3 :
#                 avg_velocity = total_speed / frame_survived
#                 car_x , car_y = 577 , 629 
#                 rotate = 90
#                 fitness = fitness_function(lap_counter,checkpoint_progress,total_distance,avg_velocity)
#                 fitness_scores.append(fitness)
#                 car_distance_list.append(total_distance)
#                 total_distance = 0
#                 lap_counter_list.append(lap_counter)
#                 frame_survived = 0
#                 checkpoint_progress = 0
#                 break 

            
            
#             timer  += 1
            

#             frame_survived += 1

#             for event in pygame.event.get() :
#                 if event.type == pygame.QUIT :
#                     running = False

        
            


                
#             color = window.get_at((car_x,car_y))

#             keys = pygame.key.get_pressed()

     
        
#             current_car_x = car_x 
#             current_car_y = car_y

#             car_x -=  velocity * math.sin(math.radians(rotate))
#             car_y -= velocity * math.cos(math.radians(rotate))

#             if car_x  > 593  and current_car_x <= 593 and current_car_y >=  592 and current_car_y <= 704 :
#                 avg_velocity = total_speed / frame_survived
#                 car_x , car_y = 577 , 629 
#                 rotate = 90
#                 fitness = fitness_function(lap_counter,checkpoint_progress,total_distance,avg_velocity)
#                 fitness_scores.append(fitness)
#                 car_distance_list.append(total_distance)
#                 total_distance = 0
#                 lap_counter_list.append(lap_counter)
#                 frame_survived = 0
#                 checkpoint_progress = 0
#                 break 



                                                              
#             checkpoint_1 = lap_completion(current_car_x,current_car_y,car_x,car_y,219,593,701,'vertical','left')
#             checkpoint_2 = lap_completion(current_car_x,current_car_y,car_x,car_y,181,309,415,'vertical','left')
#             checkpoint_3 = lap_completion(current_car_x,current_car_y,car_x,car_y,732,71,175,'vertical','right')
#             checkpoint_4 = lap_completion(current_car_x,current_car_y,car_x,car_y,1062,623,700,'vertical','left')
#             checkpoint_5 = lap_completion(current_car_x,current_car_y,car_x,car_y,558,612,761,'horizontal','none')
#             lap_checker = lap_completion(current_car_x,current_car_y,car_x,car_y,593,592,704,'vertical','left')
                                                                                                                                        
    
            
#             if checkpoint_progress == 0 :
#                 if checkpoint_1 :
#                     timer = 0
#                     checkpoint_progress += 1 

#             elif checkpoint_progress == 1 :
#                 if checkpoint_2 :
#                     timer = 0
#                     checkpoint_progress += 1 

#             elif checkpoint_progress == 2 :
#                 if checkpoint_3 :
#                     timer = 0
#                     checkpoint_progress += 1

#             elif checkpoint_progress == 3 : 
#                 if checkpoint_4 :
#                     timer = 0
#                     checkpoint_progress += 1

#             elif checkpoint_progress == 4 :
#                 if checkpoint_5 :
#                     timer = 0
#                     checkpoint_progress += 1 

#             elif checkpoint_progress == 5 :
#                 if lap_checker :
#                     lap_counter += 1
#                     checkpoint_progress = 0
#                     timer = 0



#             distance_travelled = math.sqrt((car_x-current_car_x)**2 + (car_y - current_car_y)**2)

#             total_distance += distance_travelled
#             avg_velocity = total_speed/frame_survived
#             temp_fitness = fitness_function(lap_counter,checkpoint_progress,total_distance,avg_velocity)
                                                                                                          

                
      
            

#             distances = []
#             x_ends = []
#             y_ends = []
            
#             for i in  sensor_angles :

#                 distance, x_end , y_end = sensor_length_cal(car_x,car_y,rotate+i,sensor_length,custom_track)

#                 distances.append(distance)                                                                     
#                 x_ends.append(x_end)
#                 y_ends.append(y_end)

#             normalized_inputs = normalization(distances,sensor_length)
#             input_velocity = velocity/max_speed
#             normalized_inputs = np.append(normalized_inputs,input_velocity)
          


#             layer_output = np.dot(weights,normalized_inputs) + biases
         
        

#             activated_values = []

#             for index,i in enumerate(layer_output):
               
#                 value = activation(i)
#                 activated_values.append(value)

#             activated_values = np.array(activated_values)
        
#             output_layer = np.dot(output_weight,activated_values) + output_bias

            
#             output_activated_values = 1/(1+ np.exp(-output_layer))
        

#             drive = output_activated_values[2] - output_activated_values[3]
          
   
            
#             act_acclearation = drive * acceleration
#             velocity = velocity + act_acclearation
 
#             velocity = velocity * 0.99
#             velocity  = min(5,velocity)
#             velocity = max(velocity,-5)
#             total_speed += abs(velocity)

            
#             steering = output_activated_values[0] - output_activated_values[1]
#             rotation_change = max_steering * steering 
#             rotate = rotate + rotation_change

                
#             if render == True :
                    
#                     window.fill('green')

#                     window.blit(displat_track,(0,107))
#                     pygame.draw.rect(window,(10,14,28),(900,0,380,720))

#                     rotated_image = pygame.transform.rotate(scaled_car_image,rotate)

#                     rotated_rect = rotated_image.get_rect()

#                     rotated_rect.center =  (car_x* 0.703125 , car_y * 0.703125 + 107)
#                     window.blit(font_render,(958,30))
#                     window.blit(font_2_render,(950 , 75))
#                     window.blit(font_3_render,(910,105))
#                     window.blit(font_7_render,(1190,105))
            
#                     font_4_render = font_4.render(f'Current fitness score : {temp_fitness:.3f}',True,(100,220,140))
#                     if fitness_scores == [] :
#                         font_5_render = font_5.render(f'Best fitness : -----',True,(100,220,140))
#                         font_6_render = font_6.render(f'Average fitness : -----',True,(100,220,140))
#                     else :
#                         font_5_render = font_5.render(f'Best fitness : {max(fitness_scores):.3f}',True,(100,220,140))
#                         font_6_render = font_6.render(f'Average fitness : {sum(fitness_scores)/len(fitness_scores):.3f}',True,(100,220,140))
                                                                                                
#                     window.blit(font_4_render,(910,600))
#                     window.blit(font_5_render,(1156,600))
#                     window.blit(font_6_render,(910,620))
#                     for index,i in enumerate(input_cords):
#                         for index_2, h in enumerate(hidden_cords) :
#                             weightss = weights[index_2][index]
#                             weightss_mag= abs(weights[index_2][index])
#                             brightness = min(int(weightss_mag*255),255)
                            
#                             if weightss > 0 :
#                                 pygame.draw.line(window,(0,brightness,brightness),i,h,1)
#                             elif weightss < 0 :
#                                 pygame.draw.line(window,(int(brightness * 0.7),0,brightness),i,h,1)
#                             else :
#                                 pygame.draw.line(window,(65,75,95),i,h,1)


#                     for index,h in enumerate(hidden_cords) :
#                         for index_2,o in enumerate(output_cords) :
#                             out_weights = output_weight[index_2][index]
#                             out_weightss_mag = abs(output_weight[index_2][index])
#                             brightness = min(int(out_weightss_mag*255),255)

#                             if out_weights > 0 :
#                                 pygame.draw.line(window,(0,brightness,brightness),h,o,1)

#                             elif out_weights < 0 :
#                                 pygame.draw.line(window,(int(brightness * 0.7),0,brightness),h,o,1)

#                             else :
#                                 pygame.draw.line(window,(65,75,95),h,o,1)
                

#                     for i,n in zip(input_cords,normalized_inputs) :
#                         brightness = int(n * 255)
#                         pygame.draw.circle(window,(0,110,145),i,19)
#                         pygame.draw.circle(window,(0,200,230),i,14,width=2)
#                         pygame.draw.circle(window,(int(brightness * 0.08),int(brightness*0.39),brightness),i,12)

#                     for i,a in zip(hidden_cords,activated_values) :
#                         acti = min(a,1)
#                         brightness = int(acti * 255)
#                         pygame.draw.circle(window,(145,45,210),i,19)
#                         pygame.draw.circle(window,(190,70,255),i,15,width=3)
#                         pygame.draw.circle(window,(brightness,0,brightness),i,12)

#                     selected = np.argmax(output_layer)
#                     for index,i in enumerate(output_cords) :
#                         pygame.draw.circle(window,(0,100,45),i,19)
#                         pygame.draw.circle(window,(0,200,100),i,14,width=2)
#                         if index == selected :
#                             pygame.draw.circle(window,(0,255,0),i,12)
#                         else :
#                             pygame.draw.circle(window,(0,80,0),i,12)
                        
                
                
        


#                     for x_e,y_e in zip(x_ends,y_ends) :

#                         pygame.draw.line(window,'yellow',[car_x * 0.703125,car_y*0.703125 + 107],[x_e*0.703125,y_e*0.703125 + 107],width=1)
                    


#                     window.blit(rotated_image ,rotated_rect)
                    
#                     pygame.display.flip()
#                     clock.tick(60)
        


#             correct_position = False 

#             # if  ((car_x- 640)**2/500**2) + ((car_y - 360 )**2/300**2) < 1 and ((car_x - 640)**2/400**2) + ((car_y-  360)**2/200**2) > 1  :
#             if (car_x > 0 and car_x < 1280)  and (car_y > 0 and car_y  < 720)  :
#                 cords = road_mask1.get_at((int(car_x),int(car_y))) 
#                 if cords == 1 :

#                     correct_position = True
        
#             if not correct_position :
#                 avg_velocity = total_speed/frame_survived

#                 car_x , car_y = 577 , 629
#                 rotate = 90
#                 fitness = fitness_function(lap_counter,checkpoint_progress,total_distance,avg_velocity)
#                 # print(f'fitness score | {fitness}')
#                 # print(f'lap counter | {lap_counter}')
#                 # print(f'ditance travelled  |{total_distance}')
#                 # print(f'frame survived | {frame_survived}')
#                 fitness_scores.append(fitness)
#                 car_distance_list.append(total_distance)
#                 total_distance = 0
#                 lap_counter_list.append(lap_counter)
#                 frame_survived = 0
#                 checkpoint_progress = 0

#                 break
            
                
            
            
        

         

#         if running == False :
#             break 


#     if not running :
#            break
  
#     diversity = cal_population_diversity(population)

#     selected_candidate = selection(fitness_scores,100)
     
#     new_generation = cross0ver(selected_candidate,population)



#     fitness_score_ar = np.array(fitness_scores)
#     best_car_index.append(np.argmax(fitness_score_ar))

    
#     population  = new_generation
#     best_fitness.append(max(fitness_scores))
#     max_lap_count.append(max(lap_counter_list))
#     avg_fitness.append(sum(fitness_scores)/len(fitness_scores))
#     population_diversity_list.append(diversity)


#     print(f'Population size| {len(population)}')
#     print(f'Best fitness | {max(fitness_scores)}')
#     print(f'Average fitness | {sum(fitness_scores)/len(fitness_scores)}')
#     print(f'Fitness socres Standard Deviation | {np.std(fitness_scores)}')
#     print(f'population diversity | {diversity}')
#     print(f'Maximum distance | {max(car_distance_list)}')
#     print(f'lap count {lap_counter_list}')

#     fitness_scores = []

#     if max(lap_counter_list) >= 3 :
#         if g - last_test_gen >= 20 :
#             print('Testing has started')
#             last_test_gen = g
#             best_fitness_ar = np.array(best_fitness)
#             # best_car  = np.max(best_fitness_ar)
#             best_cargen_index = np.argmax(best_fitness_ar)

#             best_car_parameters = gen_parameters_l[-1][best_car_index[-1]]

                                
#             weights , biases , output_weight , output_bias  = best_car_parameters
#             np.savez('best_car.npz',weights=weights,biases=biases,output_weight=output_weight,output_bias=output_bias)

            
#             starts = random_cords()
            
#             success_percent =   evaluation(best_car_parameters,20,starts,False) 

#             if success_percent >= 90:
#                 gen_tracker = False
#                 np.savez('best_car.npz',weights=weights,biases=biases,output_weight=output_weight,output_bias=output_bias)
                                                                                                                                 
                
#             else :
#                    total_generation = min(max(total_generation,g+100),hard_maxx)




# pygame.quit()


# x = range(1,len(best_fitness)+1)


# fig, axes = plt.subplots(2,2,figsize=(12, 8))

# axes[0,0].plot(x, best_fitness,color='blue')
# axes[0,0].set_title('Best fitness')

# axes[0,1].plot(x, avg_fitness,color='red')
# axes[0,1].set_title('Avg Fitness')

# axes[1,0].plot(x, population_diversity_list,color='orange')
# axes[1,0].set_title('Population Diversity')

# axes[1,1].plot(x, max_lap_count,color='green')
# axes[1,1].set_title('Maximum Lap Count')

# for ax in axes.flat:
#     ax.set_xlabel('Generation')
#     ax.grid(True,alpha=0.3)

# plt.tight_layout()
# plt.show()

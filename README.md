# Neurodrive

## An Evolutionary learning Neural Network Racing Simulation

Neurodrive is an neural network build from scratch which act as brain for my self driving car  to driving on the track .
It workd on evoulutionary learning where we evolve the car through generations and train them to actually learn driving.

# How Evolutionary Learning Works 

**1. Population** - The process begins by generating a population of 100 cars. Each car is assigned a neural network with randomly
initialized weights and biases. Initially  their driving behaviour is random.

**2. Fitness Evaluation** - Every car is placed on the racing tracks and evaluated based on its driving performance.
The fitness function measures how well each car performs.

**3. Selection** - After evaluating the population, better performing cars have a higher chance of being selected as parents for
the next generation. NeuroDrive uses tournament selection.

**4. Crossover (Breeding)** -  The selected parent networks are combined to produce offspring. Their neural network weights and 
biases are inherited through single point crossover.

**5. Mutation** - Small random changes are introduced into the offspring's neural network parameters. This helps maintain genetic 
diversity and allows the population to explore new driving behaviours.

**6. Elitism** - The top two individuals are preserved and carried directly into the next generation, ensuring that the best solutions 
are not lost.

**7. Next Generation** - The new population is evaluated again, and the cycle repeats across generations. Over time, the population can 
develop increasingly effective driving strategies.

# Neural Network Archtecture
NeuroDrive uses a feedforward neural network with an 8–>8–>4 architecture. The input layer receives 7 directional sensor readings and the cars
normalized velocity. These inputs are processed by an 8 neuron hidden layer using the relu activation function. Finally a 4 neuron output 
layer with Sigmoid activation produces the cars control signals left, right, forward, and backward.

# How ALL thing work

### 1. Multi-Track Training

Its trained on 4 tracks using genetic algorithm   , it runs through generation until the car has learned to complete one lap .
Training across multiple tracks encourages the AI to learn general driving behaviour rather than simply memorizing one track.


### 2. Robustness Evaluation

Once a candidate neural network demonstrates the required performance, it undergoes a robustness evaluation. The candidate is tested across
20 randomized starting configurations on each of the four training tracks.To pass, the model must successfully complete the required 
evaluation in at least 18 out of 20 runs per track. This helps determine whether the AI can consistently navigate the tracks despite variations
in its starting position and orientation.

### 3. Unseen Track Testing

After training and robustness evaluation, the trained neural network is tested on two additional tracks that were not used during training 
This final stage evaluates generalization  whether the AI has learned driving behaviour that transfers to unfamiliar track layouts instead
of merely memorizing the training environments.


# Installation 

## There are two ways for it -- 

## 1. Download the windows application 
Download the prebuilt Windows application from the github releases page. Extract the zip file, open the extracted folder, and run main.exe. 
No separate Python installation is required. Make sure the _internal folder remains alongside main.exe.


## 2. Run  from source Code

**U can just simply clone the repo**
https://github.com/Matrix-09x/Neural-Network-from-scratch

git clone https://github.com/Matrix-09x/Neural-Network-from-scratch.git
cd Neural-Network-from-scratch

**Install the required dependecies:**
pip install numpy pygame matplotlib

**Run the application**
python main.py

# Usage
Usage Guide

After launching NeuroDrive, you'll be greeted by the main dashboard, where you can choose between three sections: Train AI, Test AI, and 
Evolutionary Learning. Navigate by clicking the corresponding cards.

1. Train AI

Select Train AI to start evolving a population of 100 neural networks. The dashboard displays four training tracks, where you can watch the AI cars learn to
navigate. It also visualizes their neural networks, sensor readings, current fitness, best fitness, and average fitness as generations progress. Training runs
automatically until the model satisfies the evaluation criteria or reaches its generation limit.Than it moves to Evaluation test where we test it with robustness.

2. Test AI

Select Test AI to open the model selection screen. **You can choose Pretrained AI to test the included model or My Trained AI to test a model 
you've trained yourself**. The selected model is evaluated on two previously unseen racing tracks, allowing you to observe how well it generalizes 
to unfamiliar environments.
**Imp** - Initially my trained ai is filled with random weights because u have to train it on ur own to test that , if u dont have time than u can
test my pretrained model that i am providing on the two unseen tracks

3. Evolutionary Learning

Select Evolutionary Learning to explore a separate genetic algorithm demonstration. Enter a target word using lowercase letters (a–z) and spaces,
then click Start Evolution. Watch as the population evolves and progressively discovers the target word.

Navigation
Use the Back button or press ESC on the Evolutionary Learning and model selection screens to return to the previous dashboard. Use the windows close button to exit the application.

# Made by --
**Matrix** 17 year old ambitious of becoming top 1 percent elite ai engineer . 

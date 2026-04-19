# You wrote some code to help you cook a gorgeous lasagna from your favorite cookbook. 
# Now, you want to find the total number of minutes you've been cooking for the sum of your preparation time and 
# the time the lasagna has already spent baking in the oven. The preparation time of one layer is 2 minutes. 
# Given the number of layers added to the lasagna and the number of minutes the lasagna has been baking in 
# the oven, find the total elapsed cooking time (prep + bake) in minutes.


# Output Format

# Print in a single line the total elapsed cooking time.


# Example Input

# Input 1:-
# 3
# 20

# Input 2:-
# 1
# 29


# Example Output

# Output 1:-
# 26

# Output 2:-
# 31

N = input()
M = input()
N=int(N)*int(2)
print(int(N)+int(M))
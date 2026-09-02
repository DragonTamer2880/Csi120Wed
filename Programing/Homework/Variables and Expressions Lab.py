# CISW 125
# Intro to programming

# Follow the Documentation Policy as it's good practice and will get you used to what you should do for
# your projects and other labs.

# If you're stuck, ask questions. There are no dumb questions.
# ------------------------------------------------------------------------------------------------------
# We're going to play around with variables and expressions today
# The goal is to just test out things and put them to use and possibly
# save the ideas/work for projects down the line.

# Again, the goal is to "play" around and explore. There's no right or wrong to this.
# Just think about input vs output and what we can do with them.
# ------------------------------------------------------------------------------------------------------


# Create some variables, give them a theme. Example: items on a grocery list, games/books/movies you enjoy, etc.
favgame_1="Hollow Knight"
favgame_2="Silksong"
favgame_3="Rain World"
favgame_4="Peak"

# Then print your variables.
print(favgame_1)
print(favgame_2)
print(favgame_3)
print(favgame_4)
# Now try to reassign a value. This is essentially "overwriting" your variables data with new data. Python works from top to bottom.
favgame_4="Sky Cotl"

# After you've done this, try to print your variables in string using f-strings.
print(f"Some of my fav games are {favgame_1}, {favgame_2}, {favgame_3}, and {favgame_4}.")

# Next, try to create some expressions that involve addition, subtraction, multiplication, and division
add=5+9
sub=6-2
muti=8*2
div=9/3

# Store the results of your expressions in a variable and then print the outcome
print(add)
print(sub)
print(muti)
print(div)

# See if you can find other ways to "do maths" (hint: operators are useful and efficient.)
# https://www.w3schools.com/python/python_operators.asp

# Now, I'd like you to make two variables that contain your first and last name
firstName="Ruth "
lastName="Bennett"

# After you've made the variables, find a way to join the two strings to print your full name. This is string concatenation.
# Think of it as "adding" your variables together.
fullName=firstName+lastName

# While we did some math earlier, I'd like you to try doing math with variables this time. (If you already did this, you can skip this. Good job.)
# Lastly, do something of your own choice. Anything that involves variables and expressions is allowed here.
# If you're stumped on ideas, just try and make an expression that converts Celsius to Fahrenheit or vice versa.
import random
temp=random.randint(32,100)

print(f"It is {temp} degrees outside")


# Upload this to Canvas under the Variable and Expressions Lab assignment.

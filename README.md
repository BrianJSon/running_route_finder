# running_route_finder
## **What it is:**<br/>
A program to find a local running loop using search algorithms (DFS).<br/>
Input: start location (lat, long), target distance D<br/>
Output: a loop starting and ending from starting point, with total length ∈ [D-ε, D+ε]<br/>
ε = margin of error (0.3 mi)<br/>
## **How it was made:**<br/>
[Planning document](https://docs.google.com/document/d/1akuV6wWasrcj0cF2JLty_ZRFa1FRST6Hhyj7fIu3Ec0/edit?usp=sharing)
## **What I learned:**<br/>
<p>Through this project, I learned how to bridge the search algorithms I learned during my AI class (ex. DFS, A*) and apply it to real life.
   However, I also realized the difficulties of implementing such programs to real life. DFS requires lots of time as it could get stuck searching paths, 
   which took a long time. It was also hard to find running routes that strictly matched the conditions, even with the margin of error.
   I learned how to use code from APIs and documentations in my own programs. I was able to practice with searching through a graph structure.</p>
## **What I want to improve:**<br/>

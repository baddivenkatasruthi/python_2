import matplotlib.pyplot as plt
import numpy as np
marks=[90,50,40,60,55,44,30,10,35,84]
grade_intervals=[0,35,50,60,70,80,90,100]
plt.title('Students Grade Analysis')
plt.hist(marks,grade_intervals,histtype='stepfilled',rwidth=0.7,facecolor='b')
plt.xticks(grade_intervals)
plt.xlabel('Distribution of students')
plt.ylabel('Count of students')
plt.show()

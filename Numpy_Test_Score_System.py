#Task 1 — Generate and Inspect the Data
import numpy as np
np.random.seed(42)
Scores_array=np.random.randint(50,101,size=(5,4))
Scores_array
#Rows → students with their marks
#Columns → subjects 
third_student_second_subject=Scores_array[2,1]#since indexing starts from zero 3->2 and 2->1
print(f"the marks obtained by the third student in the second subject is : {third_student_second_subject}")
the_last_two_students=Scores_array[-2: , :]
print(f"the marks obtained by the last two students are : {the_last_two_students}")
#"-2" to limit to the last two rows and ":" for columns because we need all the marks there is no need to give them
the_first_3_students_2_and_3_marks=Scores_array[0:3,1:3]
print(f"the marks of the first three students in 2nd and 3rd subjects is :{the_first_3_students_2_and_3_marks}")
#Task 2 — Analyze with Broadcasting
column_mean=np.round(np.mean(Scores_array,axis=0),2)#subject average
print(f"Subject Average: {column_mean}")
curve = np.array([5,3,7,2])
curved_scores_array=Scores_array+curve
#since scores is in (5,4) and curve is (1,4) numpy automatically broadcasts and adds both arrays element wise
curved_scores_array=np.clip(curved_scores_array,0,100)
print(f"Curved Scores: {curved_scores_array}")
#limits the value to 100 so subject marks do not exceed 100 
rows_max=np.max(curved_scores_array,axis=1)
print(f"Best Subject Marks per student: \n{rows_max}")
rows_max=np.max(curved_scores_array,axis=1,keepdims=True)
rows_min=np.min(curved_scores_array,axis=1,keepdims=True)
normalized_scores_array=(curved_scores_array-rows_min)/(rows_max-rows_min)
normalized_scores_array
max_index = np.unravel_index(np.argmax(normalized_scores_array), normalized_scores_array.shape)
print("Student index:", max_index[0])
print("Subject index:", max_index[1])
Marks_above_90 = curved_scores_array[curved_scores_array > 90]
print(Marks_above_90)

import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

def remove_Extra_col(sal):
    important_col= ['EmpID','FirstName','LastName','StartDate','ExitDate','Title','ADEmail',
                'GenderCode','EmployeeClassificationType','LocationCode']
    # for col in sal.columns:
    #     if col not in important_col :
    #         sal.drop(col,axis=1,inplace=True)
    sal=sal[important_col]
    return sal


def conver_dataType(sal):
    sal = sal.astype({
    "FirstName": "string",
    "LastName": "string",
    "Title": "category",
    "ADEmail": "string",
    "EmployeeClassificationType": "category",
    "GenderCode": "category",
    "LocationCode":"float",
})
    return sal

def Show_info(sal):
    print("************************************")
    avg_salary= sal['salary'].mean()
    max_salary= sal['salary'].max()
    min_salary= sal['salary'].min()
    avg_salary_dep= sal.groupby('Title')['salary'].mean()
    print(f"average Salary: {avg_salary}\nmax salary: {max_salary}\nmin salary: {min_salary}\n\naverage salary by department: {avg_salary_dep}")
    print("************************************\n")

def plot(sal):
    fig,axes = plt.subplots(1,2,figsize=(10,4))

    #plot 1 
    avg_salary_dep= sal.groupby('Title')['salary'].mean()
    top7_dep = avg_salary_dep.sort_values(ascending=False).head(5)
    axes[0].bar(top7_dep.index,top7_dep.values,color="purple")
    axes[0].set_title("Average Salary of All Department")
    axes[0].set_xticklabels(top7_dep.index, rotation=45, ha='right')  
    axes[0].tick_params(axis='x', rotation=45)
    axes[0].set_xlabel('department')
    axes[0].set_ylabel('salary')

    # plot2
    Emp_dep = sal.groupby('Title')['EmpID'].count()
    Top_Emp_dep=Emp_dep.head(5)
    axes[1].plot(Top_Emp_dep.index,Top_Emp_dep.values,color="red",lw=1.2)
    axes[1].set_title("Number of workers")
    axes[1].set_xlabel('department')
    axes[1].set_ylabel('counts')
    
    #plot end 
    plt.xticks(rotation=45)  # 45 degrees, you can also try 90
    plt.tight_layout()
    plt.show()
    fig.savefig('images/figures.png')

sal = pd.read_csv('data/employee_data.csv')
#Data Cleaning 
sal= remove_Extra_col(sal) #Extra columns
sal.dropna(inplace=True) #  NAN values
sal = conver_dataType(sal) # dataType update
sal = sal.drop_duplicates() #duplicate 
#rename columns 
sal= sal.rename(columns={'ADEmail':'Email',
                        'GenderCode':'Gender',
                        'EmployeeClassificationType':'Work_type',
                        'LocationCode':'salary'
                        })

plot(sal)
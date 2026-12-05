# Write your MySQL query statement below
select name as Employee
from (
    select e.name,e.salary as emp_salary,f.salary as manager_salary
    from Employee e
    join Employee f
    on e.managerId = f.id 
)as temp
where emp_salary > manager_salary
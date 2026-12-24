# Write your MySQL query statement bsse

select Max(salary) as SecondHighestSalary
from(
    select salary, dense_rank() over(order by salary desc) as rnk
    from Employee
) as temp
where rnk = 2 
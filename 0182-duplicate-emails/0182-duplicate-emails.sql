# Write your MySQL query statement belows
select email from Person 
group by email
having count(*) > 1
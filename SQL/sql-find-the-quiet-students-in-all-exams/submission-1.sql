-- Write your query below
with cte as (
    select b.student_id, b.student_name, a.exam_id, a.score
    from exam a
    left join student b using(student_id)
),
cte2 as (
    select exam_id, max(score) as max_score,
        min(score) as min_score
    from cte
    group by exam_id
),
cte3 as (
    select a.student_id, a.student_name, a.exam_id, a.score,
        b.max_score, b.min_score
    from cte a
    left join cte2 b using(exam_id)
),
cte4 as (
    select student_id, student_name, exam_id, 
        max_score, min_score,
        min(score) as student_min,
        max(score) as student_max
    from cte3
    group by student_id, student_name, exam_id, max_score, min_score
),
cte5 as (
    select student_id
    from cte4
    where student_min = min_score
        or student_max = max_score
)
select distinct student_id, student_name
from cte
where student_id not in (
    select student_id
    from cte5
)
order by student_id;


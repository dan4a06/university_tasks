select AVG(weight) from afanasiev342.part group by color;

select supplier_name, count(part_id) 
from afanasiev342.supplier left outer join afanasiev342.sells using(supplier_id)
group by supplier_id, supplier_name;

--только тех поставщиков, которые продают более чем две детали 
select supplier_name, count(part_id) 
from afanasiev342.supplier inner join afanasiev342.sells using(supplier_id)
group by supplier_id, supplier_name
having count(part_id) > 2;

--вывести детали цена которых больше средних
select avg(price) from afanasiev342.part;

select * from afanasiev342.part where price>(select avg(price) from afanasiev342.part);


select * from afanasiev342.sells left outer join afanasiev342.supplier using(supplier_id) inner join afanasiev342.part using(part_id);

create view afanasiev342.all as select * from afanasiev342.sells left outer join afanasiev342.supplier using(supplier_id) inner join afanasiev342.part using(part_id);

select * from afanasiev342.all;
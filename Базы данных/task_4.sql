create table afanasiev342.girs (
gnamne varchar(20),
city varchar(20)
);

create table afanasiev342.boys (
bname varchar(20),
city varchar(20)
);

insert into afanasiev342.girls values
('Kira', 'Saratov'),
('Nancy', NULL),
('Mary', 'Moscow'),
('Lena', 'Moscow'),
('Anne', 'Samara');

insert into afanasiev342.boys values
('Ivan', 'Saratov'),
('Stefan', 'Saratov'),
('Igor', NULL),
('Vladimir', 'Moscow'),
('Oleg', 'Samara');


--1 задание
select * from afanasiev342.boys, afanasiev342.girls;
select * from afanasiev342.boys cross join afanasiev342.girls;


--2 задание
select * from afanasiev342.boys, afanasiev342.girls where boys.city=girls.city;
select * from afanasiev342.boys inner join afanasiev342.girls on boys.city=girls.city;
Select * From afanasiev342.boys INNER JOIN afanasiev342.girls using (city);

select * from afanasiev342.boys full outer join afanasiev342.girls using (city);
select * from afanasiev342.boys left outer join afanasiev342.girls using(city);
select * from afanasiev342.boys right outer join afanasiev342.girls using(city);


--3 задание
Select * From afanasiev342.boys natural INNER JOIN afanasiev342.girls;


select suplier_name from afanasiev342.sells left outer join afanasiev342.part using (supplier_id);
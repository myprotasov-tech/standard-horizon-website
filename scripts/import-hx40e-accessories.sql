-- HX40E accessories text-only import. Images are imported separately.
-- Re-running is safe: existing (product, name, category) rows are skipped.
BEGIN;
INSERT INTO public.product_accessories (product, name, description, category, status, sort)
SELECT 1, v.name, v.description, v.category, 'draft', v.sort
FROM (VALUES
 ('CAT460','Гибкая антенна','included',1),
 ('SBH-27','Настольная зарядная подставка','included',2),
 ('SAD-25','Сетевой адаптер питания 220 В','included',3),
 ('E-DC-19A','Кабель питания с автомобильным штекером 12 В','included',4),
 ('SHB-19','Клипса для крепления на ремень','included',5),
 ('Ремешок на руку',NULL,'included',6),
 ('Руководство пользователя',NULL,'included',7),
 ('SSM-14A','Водозащищённый выносной динамик-микрофон с гнездом для наушника','optional',8),
 ('SEP-10A','Наушник для SSM-14A','optional',9),
 ('MH-73A4B','Водозащищённый выносной динамик-микрофон','optional',10),
 ('SSM-64A','Гарнитура с VOX','optional',11),
 ('SSM-55A','Гарнитура с микрофоном','optional',12),
 ('CN-3','Адаптер для подключения к судовой антенне','optional',13),
 ('SHC-29','Плавучий чехол','optional',14)
) AS v(name, description, category, sort)
WHERE EXISTS (SELECT 1 FROM public.products WHERE id=1 AND slug='hx40e')
AND NOT EXISTS (
 SELECT 1 FROM public.product_accessories a
 WHERE a.product=1 AND a.name=v.name AND a.category=v.category
);
COMMIT;
SELECT id, product, name, category, status, sort FROM public.product_accessories WHERE product=1 ORDER BY sort;

SELECT id, name FROM tickets_category ORDER BY id;

SELECT id, title, description, priority, created_at, category_id, reporter_id
FROM tickets_ticket ORDER BY id;

SELECT t.id, t.title, t.priority, c.name AS category,
       u.username AS reporter, t.created_at
FROM tickets_ticket AS t
JOIN tickets_category AS c ON c.id = t.category_id
JOIN auth_user AS u ON u.id = t.reporter_id
ORDER BY t.id;

SELECT id, username, is_staff, is_superuser
FROM auth_user ORDER BY id;

SELECT title FROM tickets_ticket WHERE priority = 'High';

SELECT COUNT(*) FROM tickets_ticket AS t
JOIN tickets_category AS c ON c.id = t.category_id
WHERE c.name = 'Network';

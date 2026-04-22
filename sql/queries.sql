-- 1. Tampilkan judul artikel dan nama author yang sudah dibersihkan dari kata "By"
SELECT
    title,
    TRIM(REPLACE(author, 'By', '')) AS clean_author
FROM wired_articles;

-- 2. Tampilkan 3 nama penulis yang paling sering muncul
SELECT
    TRIM(REPLACE(author, 'By', '')) AS clean_author,
    COUNT(*) AS total_articles
FROM wired_articles
GROUP BY clean_author
ORDER BY total_articles DESC
LIMIT 3;

-- 3. Cari artikel yang mengandung kata kunci AI, Climate, atau Security
SELECT
    title,
    author,
    description
FROM wired_articles
WHERE LOWER(title) LIKE '%ai%'
   OR LOWER(description) LIKE '%ai%'
   OR LOWER(title) LIKE '%climate%'
   OR LOWER(description) LIKE '%climate%'
   OR LOWER(title) LIKE '%security%'
   OR LOWER(description) LIKE '%security%';
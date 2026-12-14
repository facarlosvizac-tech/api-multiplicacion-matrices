-- Ejecutar en la base de datos PostgreSQL remota.
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL
);

INSERT INTO users (username, password_hash)
VALUES
    ('admin', 'pbkdf2_sha256$310000$sal_admin_2026$52bd2a7af1f9b99d93901b3f348b937ecdf4cb2331cdd51e1e18ec03e668fdf1'),
    ('estudiante', 'pbkdf2_sha256$310000$sal_estudiante_2026$c5719cec99210a64b739dc81517fe53aa7d28e9b134c603b6f8490c706bdc400')
ON CONFLICT (username) DO NOTHING;

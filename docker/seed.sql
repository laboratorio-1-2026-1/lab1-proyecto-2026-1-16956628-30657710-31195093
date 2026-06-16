-- ============================================
-- SEMILLA: Datos iniciales para SmartGym
-- ============================================

-- Roles del sistema
INSERT INTO roles (nombre) VALUES
    ('Administrador'),
    ('Finanzas'),
    ('Entrenador'),
    ('Cliente')
ON CONFLICT (nombre) DO NOTHING;

-- Usuario Administrador (password: Admin123!)
-- Generar hash con: docker-compose exec api python -c "from passlib.context import CryptContext; print(CryptContext(schemes=['bcrypt']).hash('Admin123!'))"
INSERT INTO usuarios (rol_id, email, password_hash, nombre, apellido, activo, created_at)
SELECT id, 'admin@smartgym.com', '$2b$12$j.3eYBBPWXAJVN9vrDvRBOuAkF.wGQANdMnlmhIA3oyi.bLNeay1m', 'Admin', 'Sistema', true, NOW()
FROM roles WHERE nombre = 'Administrador'
ON CONFLICT (email) DO NOTHING;

-- Disciplinas de ejemplo
INSERT INTO disciplinas (nombre, descripcion) VALUES
    ('Yoga', 'Clase de yoga para todos los niveles'),
    ('CrossFit', 'Entrenamiento funcional de alta intensidad'),
    ('Spinning', 'Ciclismo indoor'),
    ('Pilates', 'Fortalecimiento del core y flexibilidad')
ON CONFLICT (nombre) DO NOTHING;

-- Planes de suscripción de ejemplo
INSERT INTO planes_suscripcion (nombre, descripcion, costo, duracion_dias, activo) VALUES
    ('Plan Mensual', 'Acceso ilimitado por 30 días', 44.99, 30, true),
    ('Plan Trimestral', 'Acceso ilimitado por 90 días', 129.99, 90, true),
    ('Plan Anual', 'Acceso ilimitado por 365 días', 499.99, 365, true)
ON CONFLICT (nombre) DO NOTHING;

-- Categorías de máquinas de ejemplo
INSERT INTO categorias_maquinas (nombre, descripcion) VALUES
    ('Cardio', 'Máquinas de ejercicio cardiovascular'),
    ('Fuerza', 'Máquinas de musculación y peso'),
    ('Funcional', 'Equipamiento para entrenamiento funcional')
ON CONFLICT (nombre) DO NOTHING;
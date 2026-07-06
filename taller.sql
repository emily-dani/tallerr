CREATE TABLE productos(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
	activo BOOL not null,
	proveedor VARCHAR NOT NULL	
);

INSERT INTO productos (nombre, precio, activo, proveedor) VALUES
('yogurt', 1.50, false, 'Monica'),
('chetos', 1.00, true, 'Luis'),
('chocolate', 0.50, true, 'Sofia'),
('fideos', 2.00, false, 'Wendy'),
('cafe', 0.40, true, 'Jose');

select * from productos
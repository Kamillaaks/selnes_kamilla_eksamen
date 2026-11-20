CREATE DATABASE IF NOT EXISTS dyrepensjonat;

USE dyrepensjonat;

DROP TABLE IF EXISTS stays;
DROP TABLE IF EXISTS pets;
DROP TABLE IF EXISTS rooms;
DROP TABLE IF EXISTS owners;

CREATE TABLE owners (
    owner_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL UNIQUE,
    email VARCHAR(120) NOT NULL UNIQUE
);

CREATE TABLE rooms (
    room_id INT AUTO_INCREMENT PRIMARY KEY,
    room_number VARCHAR(10) NOT NULL UNIQUE,
    room_type VARCHAR(40) NOT NULL,
    daily_rate DECIMAL(8,2) NOT NULL
);

CREATE TABLE pets (
    pet_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(80) NOT NULL,
    species VARCHAR(40) NOT NULL,
    breed VARCHAR(80) NOT NULL,
    owner_id INT NOT NULL,
    FOREIGN KEY (owner_id) REFERENCES owners(owner_id)
);

CREATE TABLE stays (
    stay_id INT AUTO_INCREMENT PRIMARY KEY,
    check_in DATE NOT NULL,
    check_out DATE NOT NULL,
    pet_id INT NOT NULL,
    room_id INT NOT NULL,
    FOREIGN KEY (pet_id) REFERENCES pets(pet_id),
    FOREIGN KEY (room_id) REFERENCES rooms(room_id)
);

-- Eksempeldata
INSERT INTO owners
VALUES (1, 'Ola Nordmann', '99559955', 'ola.nordmann@example.com'),
       (2, 'Kari Hansen', '99887766', 'kari.hansen@example.com'),
       (3, 'Per Johansen', '44556677', 'per.johansen@example.com'),
       (4, 'Anne Larsen', '45678901', 'anne.larsen@example.com'),
       (5, 'Thomas Andersen', '43215678', 'thomas.andersen@example.com');

INSERT INTO rooms
VALUES (1, '1', 'Standard', 500.00),
       (2, '2', 'Standard', 500.00),
       (3, '3', 'Deluxe', 1500.00),
       (4, '4', 'Standard', 500.00),
       (5, '5', 'Deluxe', 1500.00),
       (6, '6', 'Special', 700.00),
       (7, '7', 'Special', 700.00),
       (8, '8', 'Standard', 500.00),
       (9, '9', 'Standard', 500.00),
       (10, '10', 'Deluxe', 1500.00);

INSERT INTO pets
VALUES (1, 'Sylvanas', 'Cat', 'Norwegian Forest Cat', 3),
       (2, 'Thrall', 'Cat', 'Ragdoll', 4),
       (3, 'Illidian', 'Dog', 'Golden Retriever', 4),
       (4, 'Jaina', 'Rabbit', 'Dwarf Lop', 1),
       (5, 'Anduin', 'Bird', 'Parrot', 5),
       (6, 'Guldan', 'Cat', 'Maine Coon', 2),
       (7, 'Malfurion', 'Dog', 'Chihuahua', 1),
       (8, 'Deathwing', 'Dog', 'Pomeranian', 5);

INSERT INTO stays
VALUES (1, '2026-01-04', '2026-01-16', 1, 3),
       (2, '2026-01-05', '2026-02-22', 4, 1),
       (3, '2026-01-22', '2026-02-02', 5, 3),
       (4, '2026-01-22', '2026-02-02', 8, 5),
       (5, '2026-02-03', '2026-02-05', 2, 4),
       (6, '2026-02-07', '2026-02-14', 4, 6),
       (7, '2026-02-07', '2026-02-14', 7, 7),
       (8, '2026-02-08', '2026-02-22', 1, 10),
       (9, '2026-02-23', '2026-03-02', 4, 4),
       (10, '2026-02-28', '2026-03-24', 2, 7),
       (11, '2026-03-01', '2026-03-07', 8, 9),
       (12, '2026-03-05', '2026-03-15', 3, 3),
       (13, '2026-03-10', '2026-03-24', 6, 1),
       (14, '2026-03-15', '2026-04-01', 5, 5),
       (15, '2026-03-30', '2026-04-14', 2, 10);



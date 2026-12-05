CREATE TABLE IF NOT EXISTS "characters" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	"hp" INTEGER,
	"defense" INTEGER,
	"attack" INTEGER,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "monsters" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	"hp" INTEGER,
	"defense" INTEGER,
	"attack" INTEGER,
	"id_dropables" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "wave_monster"("id_monster")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "waves" (
	"id" INTEGER NOT NULL,
	"start_number" INTEGER,
	"end_number" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "wave_monster"("id_wave")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "wave_monster" (
	"id" INTEGER NOT NULL,
	"id_wave" INTEGER,
	"id_monster" INTEGER,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "saves" (
	"id" INTEGER NOT NULL,
	"player_name" VARCHAR,
	"score" INTEGER,
	"vague_actuelle" INTEGER,
	"id_equipe" INTEGER,
	"id_monstres" INTEGER,
	"id_inventaire" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_equipe") REFERENCES "equipe_joueur_save"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_monstres") REFERENCES "equipe_monstre_save"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "equipe_joueur_save" (
	"id" INTEGER NOT NULL,
	"id_character_save" INTEGER,
	PRIMARY KEY("id", "id_character_save"),
	FOREIGN KEY ("id_character_save") REFERENCES "characters_save"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "characters_save" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	"hp" INTEGER,
	"defense" INTEGER,
	"attack" INTEGER,
	"id_equipements" INTEGER,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "character_equipement_save" (
	"id" INTEGER NOT NULL,
	"id_equipement_save" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "characters_save"("id_equipements")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_equipement_save") REFERENCES "equipement_save"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "equipe_monstre_save" (
	"id" INTEGER NOT NULL,
	"id_monstre_save" INTEGER,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "monstre_save" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	"hp" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "equipe_monstre_save"("id_monstre_save")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "inventaire_save" (
	"id" INTEGER NOT NULL,
	"id_item" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "saves"("id_inventaire")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "item_save" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "inventaire_save"("id_item")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "scores" (
	"id" INTEGER NOT NULL,
	"player_name" VARCHAR,
	"score" INTEGER,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "rarities" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	"drop_rate" REAL,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "items" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	"rarity" VARCHAR,
	"item_type" VARCHAR,
	"id_effects" INTEGER,
	"consumable" BOOLEAN,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_effects") REFERENCES "item_effect"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "item_effect" (
	"id" INTEGER NOT NULL,
	"id_effect" INTEGER,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "effects" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	"value" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "item_effect"("id_effect")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "difficulty" (
	"id" INTEGER NOT NULL,
	"lap" INTEGER,
	"health_multiplier" REAL,
	"attack_multiplier" REAL,
	"defense_multiplier" REAL,
	"item_multiplier" REAL,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "dropables" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "monsters"("id_dropables")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "equipement_save" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	PRIMARY KEY("id")
);


-- Static game data


INSERT OR IGNORE INTO "characters_save" ("id", "hp", "name", "defense", "attack", "id_equipements") VALUES
	(1, 95, 'Chevalier', 20, 30, 1),
	(2, 63, 'Mage', 10, 45, 2),
	(3, 72, 'Archer', 15, 35, 3),
	(4, 88, 'Guerrier', 25, 28, 4),
	(5, 104, 'Paladin', 30, 25, 5),
	(6, 51, 'Assassin', 12, 42, 6);

INSERT OR IGNORE INTO "equipement_save" ("id", "name") VALUES
	(1, 'Epee longue'),
	(2, 'Anneau de puissance'),
	(3, 'Amulette de vie'),
	(4, 'Bouclier robuste'),
	(5, 'Bouclier robuste'),
	(6, 'Anneau de puissance');

INSERT OR IGNORE INTO "character_equipement_save" ("id", "id_equipement_save") VALUES
	(1, 1),
	(2, 2),
	(3, 3),
	(4, 4),
	(5, 5),
	(6, 6);

INSERT OR IGNORE INTO "equipe_joueur_save" ("id", "id_character_save") VALUES
	(1, 1),
	(1, 2),
	(1, 3),
	(2, 3),
	(2, 4),
	(2, 5),
	(3, 5),
	(3, 6),
	(3, 1);

INSERT OR IGNORE INTO "monstre_save" ("id", "name", "hp") VALUES
	(1, 'Slime', 30),
	(2, 'Gobelin', 50),
	(3, 'Squelette', 70),
	(4, 'Orc', 120),
	(5, 'Dragon', 300);

INSERT OR IGNORE INTO "equipe_monstre_save" ("id", "id_monstre_save") VALUES
	(1, 1),
	(1, 2),
	(2, 2),
	(2, 3),
	(3, 4),
	(3, 5);

INSERT OR IGNORE INTO "item_save" ("id", "name") VALUES
	(1, 'Potion de soin'),
	(2, 'Pieces'),
	(3, 'Epee longue'),
	(4, 'Amulette de vie'),
	(5, 'Bouclier robuste');

INSERT OR IGNORE INTO "inventaire_save" ("id", "id_item") VALUES
	(1, 1),
	(1, 3),
	(2, 1),
	(2, 4),
	(3, 2),
	(3, 5);

INSERT OR IGNORE INTO "saves" ("id", "player_name", "score", "vague_actuelle", "id_equipe", "id_monstres", "id_inventaire") VALUES
	(1, 'Alice', 1250, 4, 1, 1, 1),
	(2, 'Bob', 980, 3, 2, 2, 2),
	(3, 'Charlie', 760, 2, 3, 3, 3);

INSERT OR IGNORE INTO "characters" ("id", "name", "hp", "defense", "attack") VALUES
	(1, 'Chevalier', 120, 20, 30),
	(2, 'Mage', 80, 10, 45),
	(3, 'Archer', 90, 15, 35),
	(4, 'Guerrier', 110, 25, 28),
	(5, 'Assassin', 85, 12, 42),
	(6, 'Paladin', 130, 30, 25),
	(7, 'Druide', 100, 18, 32),
	(8, 'Berserker', 105, 10, 48),
	(9, 'Prêtresse', 95, 14, 38),
	(10, 'Moine', 100, 22, 34);

INSERT OR IGNORE INTO "rarities" ("id", "name", "drop_rate") VALUES
	(1, 'Commun', 0.60),
	(2, 'Rare', 0.25),
	(3, 'Epique', 0.10),
	(4, 'Legendaire', 0.05);

INSERT OR IGNORE INTO "effects" ("id", "name", "value") VALUES
	(1, 'Bonus attaque', 10),
	(2, 'Bonus defense', 10),
	(3, 'Soins', 25),
	(4, 'Bonus sante', 20);

INSERT OR IGNORE INTO "item_effect" ("id", "id_effect") VALUES
	(1, 1),
	(2, 2),
	(3, 3),
	(4, 4);

INSERT OR IGNORE INTO "items" ("id", "name", "rarity", "item_type", "id_effects", "consumable") VALUES
	(1, 'Epee longue', 'Rare', 'arme', 1, 0),
	(2, 'Bouclier robuste', 'Commun', 'armure', 2, 0),
	(3, 'Potion de soin', 'Commun', 'consommable', 3, 1),
	(4, 'Amulette de vie', 'Epique', 'accessoire', 4, 0),
	(5, 'Anneau de puissance', 'Rare', 'accessoire', 1, 0);

INSERT OR IGNORE INTO "dropables" ("id", "name") VALUES
	(1, 'Potion de soin'),
	(2, 'Bouclier robuste'),
	(3, 'Epee longue'),
	(4, 'Amulette de vie');

INSERT OR IGNORE INTO "monsters" ("id", "name", "hp", "defense", "attack", "id_dropables") VALUES
	(1, 'Slime', 30, 5, 8, 1),
	(2, 'Gobelin', 50, 12, 18, 2),
	(3, 'Squelette', 70, 15, 22, 3),
	(4, 'Orc', 120, 25, 30, 2),
	(5, 'Dragon', 300, 50, 55, 4),
	(6, 'Slime', 30, 5, 8, 2);

INSERT OR IGNORE INTO "waves" ("id", "start_number", "end_number") VALUES
	(1, 1, 3),
	(2, 4, 6),
	(3, 7, 9),
	(4, 10, 12);

INSERT OR IGNORE INTO "wave_monster" ("id", "id_wave", "id_monster") VALUES
	(1, 1, 1),
	(2, 1, 2),
	(3, 2, 2),
	(4, 2, 3),
	(5, 3, 3),
	(6, 3, 4),
	(7, 4, 4),
	(8, 4, 5);

INSERT OR IGNORE INTO "difficulty" ("id", "lap", "health_multiplier", "attack_multiplier", "defense_multiplier", "item_multiplier") VALUES
	(1, 1, 1.00, 1.00, 1.00, 1.00),
	(2, 2, 1.25, 1.20, 1.15, 1.10),
	(3, 3, 1.50, 1.40, 1.30, 1.25),
	(4, 4, 2.00, 1.75, 1.60, 1.50);

INSERT OR IGNORE INTO "scores" ("id", "player_name", "score") VALUES
	(1, 'Alice', 1250),
	(2, 'Bob', 980),
	(3, 'Charlie', 760);

	


-- SELECT saves.player_name, saves.score, saves.vague_actuelle,
--         characters_save.name, characters_save.hp,
--         equipement_save.name,
--         monstre_save.name, monstre_save.hp,
--         item_save.name
--         FROM saves
--         JOIN equipe_joueur_save
--         ON saves.id_equipe = equipe_joueur_save.id
--         JOIN characters_save
--         ON equipe_joueur_save.id_character_save = characters_save.id
--         JOIN character_equipement_save
--         ON characters_save.id_equipements = character_equipement_save.id
--         JOIN equipement_save
--         ON character_equipement_save.id_equipement_save = equipement_save.id
--         JOIN monstre_save
--         ON saves.id_monstres = monstre_save.id
--         JOIN item_save
--         ON saves.id_inventaire = item_save.id





-- SELECT *
--         FROM saves
--         JOIN equipe_joueur_save
--         ON saves.id_equipe = equipe_joueur_save.id
--         JOIN characters_save
--         ON equipe_joueur_save.id_character_save = characters_save.id
--         JOIN character_equipement_save
--         ON characters_save.id_equipements = character_equipement_save.id
        
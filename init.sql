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
	"dropables" INTEGER,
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
	PRIMARY KEY("id"),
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
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "equipement_save" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "monster_drop" (
	"id" INTEGER NOT NULL,
	"id_monsters_dropables" INTEGER,
	"id_dropables" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_monsters_dropables") REFERENCES "monsters"("dropables")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_dropables") REFERENCES "dropables"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

-- Donnees de jeu : chaque table contient au moins 10 entrees.
INSERT OR IGNORE INTO "characters" ("id", "name", "hp", "defense", "attack") VALUES
	(1, 'Moine', 110, 12, 18), (2, 'Guerrier', 150, 20, 14),
	(3, 'Archer', 90, 8, 24), (4, 'Mage', 80, 6, 28),
	(5, 'Paladin', 140, 18, 16), (6, 'Voleur', 95, 9, 22),
	(7, 'Druide', 100, 11, 19), (8, 'Berserker', 130, 10, 26),
	(9, 'Barde', 105, 10, 15), (10, 'Chevalier', 145, 22, 13);

INSERT OR IGNORE INTO "wave_monster" ("id", "id_wave", "id_monster") VALUES
	(1, 1, 1), (2, 2, 2), (3, 3, 3), (4, 4, 4), (5, 5, 5),
	(6, 6, 6), (7, 7, 7), (8, 8, 8), (9, 9, 9), (10, 10, 10), (11,1,2);

INSERT OR IGNORE INTO "waves" ("id", "start_number", "end_number") VALUES
	(1, 1, 5), (2, 6, 10), (3, 11, 15), (4, 16, 20), (5, 21, 25),
	(6, 26, 30), (7, 31, 35), (8, 36, 40), (9, 41, 45), (10, 46, 50);

INSERT OR IGNORE INTO "monsters" ("id", "name", "hp", "defense", "attack", "dropables") VALUES
	(1, 'Slime', 30, 2, 6, 1), (2, 'Goblin', 55, 5, 11, 2),
	(3, 'Ogre', 120, 12, 20, 3), (4, 'Loup noir', 70, 7, 15, 4),
	(5, 'Squelette', 60, 6, 13, 5), (6, 'Troll', 160, 15, 22, 6),
	(7, 'Harpie', 85, 8, 18, 7), (8, 'Golem', 200, 24, 17, 8),
	(9, 'Dragonnet', 180, 14, 27, 9), (10, 'Spectre', 110, 9, 25, 10);

INSERT OR IGNORE INTO "rarities" ("id", "name", "drop_rate") VALUES
	(1, 'Commun', 0.40), (2, 'Inhabituel', 0.22), (3, 'Rare', 0.14),
	(4, 'Tres rare', 0.09), (5, 'Epique', 0.06), (6, 'Legendaire', 0.035),
	(7, 'Mythique', 0.025), (8, 'Antique', 0.015), (9, 'Relique', 0.008),
	(10, 'Unique', 0.002);
	

INSERT OR IGNORE INTO "dropables" ("id", "name") VALUES
	(1, 'Epee de fer'), (2, 'Potion de soin'), (3, 'Charme gardien'),
	(4, 'Bottes legeres'), (5, 'Fiole de poison'), (6, 'Herbe de soin'),
	(7, 'Bouclier renforce'), (8, 'Arc de precision'), (9, 'Cristal de mana'),
	(10, 'Anneau de resistance');

INSERT OR IGNORE INTO "monster_drop" ("id", "id_monsters_dropables", "id_dropables") VALUES
	(1, 1, 1), (2, 2, 2), (3, 3, 3), (4, 4, 4), (5, 5, 5),
	(6, 6, 6), (7, 7, 7), (8, 8, 8), (9, 9, 9), (10, 10, 10),
	(11, 1, 2);

INSERT OR IGNORE INTO "difficulty" ("id", "lap", "health_multiplier", "attack_multiplier", "defense_multiplier", "item_multiplier") VALUES
	(1, 1, 1.0, 1.0, 1.0, 1.0), (2, 2, 1.2, 1.1, 1.05, 1.05),
	(3, 3, 1.4, 1.2, 1.1, 1.1), (4, 4, 1.6, 1.3, 1.15, 1.15),
	(5, 5, 1.8, 1.4, 1.2, 1.2), (6, 6, 2.0, 1.5, 1.25, 1.25),
	(7, 7, 2.2, 1.6, 1.3, 1.3), (8, 8, 2.4, 1.7, 1.35, 1.35),
	(9, 9, 2.6, 1.8, 1.4, 1.4), (10, 10, 2.8, 1.9, 1.45, 1.45);

INSERT OR IGNORE INTO "effects" ("id", "name", "value") VALUES
	(1, 'attack', 5), (2, 'hp', 30), (3, 'defense', 4),
	(4, 'attack', 3), (5, 'attack', 8), (6, 'hp', 12),
	(7, 'defense', 10), (8, 'attack', 7), (9, 'hp', 20), (10, 'defense', 6);

INSERT OR IGNORE INTO "item_effect" ("id", "id_effect") VALUES
	(1, 1), (2, 2), (3, 3), (4, 4), (5, 5),
	(6, 6), (7, 7), (8, 8), (9, 9), (10, 10);

INSERT OR IGNORE INTO "items" ("id", "name", "rarity", "item_type", "id_effects", "consumable") VALUES
	(1, 'Epee de fer', 'Commun', 'arme', 1, 0), (2, 'Potion de soin', 'Commun', 'potion', 2, 1),
	(3, 'Charme gardien', 'Rare', 'accessoire', 3, 0), (4, 'Bottes legeres', 'Inhabituel', 'armure', 4, 0),
	(5, 'Fiole de poison', 'Rare', 'potion', 5, 1), (6, 'Herbe de soin', 'Commun', 'potion', 6, 1),
	(7, 'Bouclier renforce', 'Epique', 'armure', 7, 0), (8, 'Arc de precision', 'Rare', 'arme', 8, 0),
	(9, 'Cristal de mana', 'Inhabituel', 'consommable', 9, 1), (10, 'Anneau de resistance', 'Legendaire', 'accessoire', 10, 0);

INSERT OR IGNORE INTO "equipement_save" ("id", "name") VALUES
	(1, 'Epee de fer'), (2, 'Charme gardien'), (3, 'Bottes legeres'),
	(4, 'Bouclier renforce'), (5, 'Arc de precision'), (6, 'Anneau de resistance'),
	(7, 'Gants de combat'), (8, 'Cape du druide'), (9, 'Baton de mage'), (10, 'Armure de chevalier');

INSERT OR IGNORE INTO "characters_save" ("id", "name", "hp", "defense", "attack", "id_equipements") VALUES
	(1, 'Moine', 110, 12, 18, 1), (2, 'Guerrier', 150, 20, 14, 2),
	(3, 'Archer', 90, 8, 24, 3), (4, 'Mage', 80, 6, 28, 4),
	(5, 'Paladin', 140, 18, 16, 5), (6, 'Voleur', 95, 9, 22, 6),
	(7, 'Druide', 100, 11, 19, 7), (8, 'Berserker', 130, 10, 26, 8),
	(9, 'Barde', 105, 10, 15, 9), (10, 'Chevalier', 145, 22, 13, 10);

INSERT OR IGNORE INTO "character_equipement_save" ("id", "id_equipement_save") VALUES
	(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10);

INSERT OR IGNORE INTO "equipe_joueur_save" ("id", "id_character_save") VALUES
	(1, 1), (1, 2), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10);

INSERT OR IGNORE INTO "equipe_monstre_save" ("id", "id_monstre_save") VALUES
	(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10);

INSERT OR IGNORE INTO "monstre_save" ("id", "name", "hp") VALUES
	(1, 'Slime', 30), (2, 'Goblin', 55), (3, 'Ogre', 120), (4, 'Loup noir', 70),
	(5, 'Squelette', 60), (6, 'Troll', 160), (7, 'Harpie', 85), (8, 'Golem', 200),
	(9, 'Dragonnet', 180), (10, 'Spectre', 110);

INSERT OR IGNORE INTO "saves" ("id", "player_name", "score", "vague_actuelle", "id_equipe", "id_monstres", "id_inventaire") VALUES
	(1, 'Player1', 250, 2, 1, 1, 1), (2, 'Player2', 300, 3, 2, 2, 2),
	(3, 'Player3', 350, 4, 3, 3, 3), (4, 'Player4', 400, 5, 4, 4, 4),
	(5, 'Player5', 450, 6, 5, 5, 5), (6, 'Player6', 500, 7, 6, 6, 6),
	(7, 'Player7', 550, 8, 7, 7, 7), (8, 'Player8', 600, 9, 8, 8, 8),
	(9, 'Player9', 650, 10, 9, 9, 9), (10, 'Player10', 700, 11, 10, 10, 10);

INSERT OR IGNORE INTO "inventaire_save" ("id", "id_item") VALUES
	(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10);

INSERT OR IGNORE INTO "item_save" ("id", "name") VALUES
	(1, 'Epee de fer'), (2, 'Potion de soin'), (3, 'Charme gardien'), (4, 'Bottes legeres'),
	(5, 'Fiole de poison'), (6, 'Herbe de soin'), (7, 'Bouclier renforce'), (8, 'Arc de precision'),
	(9, 'Cristal de mana'), (10, 'Anneau de resistance');

INSERT OR IGNORE INTO "scores" ("id", "player_name", "score") VALUES
	(1, 'Player1', 250), (2, 'Player2', 180), (3, 'Player3', 120), (4, 'Player4', 400),
	(5, 'Player5', 350), (6, 'Player6', 300), (7, 'Player7', 275), (8, 'Player8', 225),
	(9, 'Player9', 200), (10, 'Player10', 150);


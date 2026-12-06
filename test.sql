def _get_available_characters(self, db) -> List[Character]:
        db.execute(f"""SELECT name, hp, defense, attack FROM characters""")




def get_wave(cls, db, vague_bornee: int) -> Dict[str, Any]:
        db.execute("""SELECT monsters.name, monsters.hp, monsters.attack, monsters.defense, dropables.name
        FROM waves
        JOIN wave_monster 
        ON waves.id = wave_monster.id_wave
        JOIN monsters 
        ON wave_monster.id_monster = monsters.id
        JOIN dropables
        ON monsters.id_dropables = dropables.id
        WHERE start_number <=  ? AND end_number >= ?""", (vague_bornee, vague_bornee))
        wave = db.fetchall()


@classmethod
    def get_difficulty(cls, db, lap: int) -> "Difficulty":
        db.execute("SELECT lap, health_multiplier, attack_multiplier, defense_multiplier, item_multiplier FROM difficulty WHERE lap = ?", (lap,))
        diff_record = db.fetchone()
        if diff_record is None:
            # Au-delà du dernier lap défini, on garde la difficulté maximale   
            db.execute("SELECT lap, health_multiplier, attack_multiplier, defense_multiplier, item_multiplier FROM difficulty ORDER BY lap DESC LIMIT 1")
            diff_record = db.fetchone()
        if diff_record is None:
            raise ValueError(
                f"Impossible de trouver la difficulté pour le LAP {lap}")
        return cls.from_dict(diff_record)


SELECT * FROM saves
JOIN equipe_joueur_save
ON saves.id_equipe = equipe_joueur_save.id
JOIN characters_save
ON equipe_joueur_save.id_character_save = characters_save.id
JOIN equipement_save
ON characters_save.id_equipements = equipement_save.id


SELECT * 
            FROM saves
            JOIN equipe_joueur_save
            ON saves.id_equipe = equipe_joueur_save.id
            JOIN characters_save 
            ON equipe_joueur_save.id_character_save = characters_save.id
            JOIN equipement_save
            ON characters_save.id_equipements = equipement_save.id
            WHERE player_name = 'Player1'
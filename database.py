import sqlite3


class Database:
    def __init__(self):
        self.conn = sqlite3.connect('Database.db')  # Connect
        self.cur = self.conn.cursor()
        try:
            self.cur.execute('CREATE TABLE Data'
                             '(Current_Level TEXT,'
                             'Levels_Completed TEXT)')
            self.conn.commit()
            self.level_on = 1
            self.levels_unlocked = [False for i in range(0, 27)]
        except sqlite3.OperationalError:
            self.level_on = self.column(0)
            self.levels_unlocked = self.column(1)

    def get_all_from_save(self):
        self.cur.execute("SELECT *, oid FROM Data")
        return self.cur.fetchall()

    def column(self, column):
        new_list = []
        for row in self.get_all_from_save():
            new_list.append(str(row[column]))
            try:
                new_list.remove('')
            except ValueError:
                pass
        return new_list

    def update_level(self, level_on, levels_unlocked):
        unlocked = ','.join(['1' if v else '0' for v in levels_unlocked])

        self.cur.execute("UPDATE Data SET Levels_Completed = :levels_completed"
                             " WHERE ROWID = 1", {'Levels_Completed': unlocked})
        self.cur.execute("UPDATE Data SET Current_Level = :current_level"
                         " WHERE ROWID = :id", {'current_level': level_on, 'id': 1})
        self.conn.commit()

    def close(self):
        self.conn.close()

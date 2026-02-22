import json


class SaveManager:
    def __init__(self):
        self.path = '_data.json'
        self.saves = None

    def open_file(self):
        try:
            with open('_data.json', 'r', encoding='utf-8') as f:
                self.saves = json.load(f)
        except (FileExistsError, FileNotFoundError):
            with open('_data.json', 'w', encoding='utf-8') as f:
                self.saves = {
                    'll': [27.561831, 53.902284],
                    'spn': [0.35, 0.35],
                    'z': 10,
                    'theme': 1
                }
                json.dump(self.saves, f, indent=1)

    def save_file(self):
        with open('_data.json', 'w', encoding='utf-8') as f:
            json.dump(self.saves, f, indent=1)

    def change_data(self, key, val):
        if key not in self.saves:
            return

        self.saves[key] = val
        self.save_file()

    def get_data(self, key):
        return self.saves.get(key)

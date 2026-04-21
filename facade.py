# Ішкі жүйелер (Subsystems)
class TV:
    def turn_on(self): print("Теледидар қосылды.")

    def turn_off(self): print("Теледидар өшірілді.")

    def set_channel(self, channel): print(f"Теледидарда {channel}-арна қосылды.")


class AudioSystem:
    def turn_on(self): print("Аудиожүйе қосылды.")

    def turn_off(self): print("Аудиожүйе өшірілді.")

    def set_volume(self, level): print(f"Дыбыс деңгейі {level}% қойылды.")


class DVDPlayer:
    def play(self): print("DVD ойнатылуда...")

    def pause(self): print("DVD кідіртілді.")

    def stop(self): print("DVD тоқтатылды.")


class GameConsole:
    def turn_on(self): print("Ойын консолі қосылды.")

    def launch_game(self, game_name): print(f"'{game_name}' ойыны іске қосылуда...")


# Фасад (Facade)
class HomeTheaterFacade:
    def __init__(self, tv, audio, dvd, console):
        self.tv = tv
        self.audio = audio
        self.dvd = dvd
        self.console = console

    def watch_movie(self):
        print("\n--- Фильм көруге дайындық ---")
        self.tv.turn_on()
        self.audio.turn_on()
        self.audio.set_volume(50)
        self.dvd.play()

    def end_movie(self):
        print("\n--- Жүйені өшіру ---")
        self.dvd.stop()
        self.tv.turn_off()
        self.audio.turn_off()

    def play_game(self, game_name):
        print(f"\n--- Ойынды бастау: {game_name} ---")
        self.tv.turn_on()
        self.console.turn_on()
        self.console.launch_game(game_name)

    def listen_to_music(self):
        print("\n--- Музыка тыңдау ---")
        self.tv.turn_on()
        self.audio.turn_on()
        self.audio.set_volume(30)
        print("Аудио шығысы ТВ-ға бағытталды.")

    def set_general_volume(self, level):
        self.audio.set_volume(level)


# Клиенттік код
if __name__ == "__main__":
    home_theater = HomeTheaterFacade(TV(), AudioSystem(), DVDPlayer(), GameConsole())

    home_theater.watch_movie()
    home_theater.play_game("God of War")
    home_theater.listen_to_music()
    home_theater.set_general_volume(70)
    home_theater.end_movie()
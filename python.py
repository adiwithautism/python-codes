
import pygame 

number=int(input("Enter a number: "))
secret_number=20

while number>0:
    if number==secret_number:
        print("You win!")
        break
    else:
        print("Try again!")
        number=int(input("Enter a number: "))
        songs = ["song1.mp3", "song2.mp3", "song3.mp3"]

        pygame.mixer.init()
        for song in songs:
            print(f"Now playing: {song}")
            pygame.mixer.music.load(song)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                continue
        pygame.mixer.quit()
"""
User-Input Example 1: Singly Linked List - Music Playlist Manager
-----------------------------------------------------------------
Interactive menu-driven Singly Linked List where all values are accepted from the user.
Each node stores: Song ID, Title, Artist, and Duration (in seconds).
Operations:
1. Add a song at the end (prevents duplicate Song IDs)
2. Search for a song by Song ID
3. Play next song / update duration
4. Remove a song by Song ID (handles head, middle, tail, and missing ID)
5. Display all songs in the playlist
6. Count total songs and total playlist duration
"""


class SongNode:
    def __init__(self, song_id, title, artist, duration):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.duration = duration
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None

    def search_song(self, song_id):
        cur = self.head
        while cur:
            if cur.song_id == song_id:
                return cur
            cur = cur.next
        return None

    def add_song(self, song_id, title, artist, duration):
        if duration <= 0:
            print("Invalid duration. Must be greater than 0 seconds.")
            return
        if self.search_song(song_id) is not None:
            print(f"Song ID {song_id} already exists in the playlist.")
            return

        new_node = SongNode(song_id, title, artist, duration)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node
        print(f"Added '{title}' by {artist} ({duration}s).")

    def remove_song(self, song_id):
        cur = self.head
        prev = None
        while cur:
            if cur.song_id == song_id:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                print(f"Removed song ID {song_id} ('{cur.title}').")
                return
            prev = cur
            cur = cur.next
        print(f"Song ID {song_id} not found.")

    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty.")
            return
        print("\n--- Current Playlist ---")
        cur = self.head
        pos = 1
        while cur:
            print(f"  {pos}. [ID: {cur.song_id}] {cur.title} - {cur.artist} ({cur.duration}s)")
            cur = cur.next
            pos += 1

    def playlist_summary(self):
        count = 0
        total_sec = 0
        cur = self.head
        while cur:
            count += 1
            total_sec += cur.duration
            cur = cur.next
        print(f"Total Songs: {count} | Total Duration: {total_sec}s")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")


if __name__ == "__main__":
    playlist = Playlist()

    while True:
        print("\n=== Music Playlist Menu (Singly Linked List) ===")
        print("1. Add Song")
        print("2. Search Song by ID")
        print("3. Remove Song by ID")
        print("4. Display Playlist")
        print("5. Playlist Summary")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            sid = get_int("Enter Song ID: ")
            title = input("Enter Song Title: ").strip()
            artist = input("Enter Artist Name: ").strip()
            duration = get_int("Enter Duration (seconds): ")
            playlist.add_song(sid, title, artist, duration)

        elif choice == "2":
            sid = get_int("Enter Song ID to search: ")
            song = playlist.search_song(sid)
            if song:
                print(f"Found: [ID: {song.song_id}] {song.title} by {song.artist} ({song.duration}s)")
            else:
                print(f"Song ID {sid} not found.")

        elif choice == "3":
            sid = get_int("Enter Song ID to remove: ")
            playlist.remove_song(sid)

        elif choice == "4":
            playlist.display_playlist()

        elif choice == "5":
            playlist.playlist_summary()

        elif choice == "6":
            print("Exiting Playlist Manager.")
            break

        else:
            print("Invalid choice. Please select 1 to 6.")

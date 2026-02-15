class DummySound:
    def play(self):
        pass

def load_sounds(keys):
    sounds = {}
    for key in keys:
        sounds[key] = DummySound()
    return sounds
    
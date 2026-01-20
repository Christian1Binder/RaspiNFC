class NFCReader:
    def read_card(self):
        """
        Reads a card and returns the ID.
        In a real scenario, this waits for a card presentation.
        """
        raise NotImplementedError

class MockNFCReader(NFCReader):
    def read_card(self):
        """
        Simulates reading a card.
        For now, this might just return a fixed string or be used via manual invocation.
        In the web context, we won't call this in a loop but trigger 'scans' via API.
        """
        return "MOCK-ID-12345"

# Placeholder for real PN532 implementation
class PN532Reader(NFCReader):
    def __init__(self):
        # Hardware init would go here
        pass

    def read_card(self):
        # Logic to read from PN532
        pass

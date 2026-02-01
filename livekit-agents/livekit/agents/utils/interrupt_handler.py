# livekit_agents/utils/interrupt_handler.py

IGNORE_WORDS = {
    "yeah", "ok", "okay", "hmm", "uh-huh", "right"
}

INTERRUPT_WORDS = {
    "stop", "wait", "no", "hold on", "pause"
}


class InterruptHandler:
    def __init__(self):
        self.is_agent_speaking = False

    def set_speaking(self, value: bool):
        self.is_agent_speaking = value

    def decide(self, transcript: str) -> bool:
        text = transcript.lower()

        if not self.is_agent_speaking:
            return False

        for word in INTERRUPT_WORDS:
            if word in text:
                return True

        return False

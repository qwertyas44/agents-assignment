## Interruption Handling Proof

### Scenario 1: Agent speaking, passive acknowledgement
**User:** "yeah"  
**Result:** Agent continues speaking (no interruption)

### Scenario 2: Agent speaking, explicit interrupt
**User:** "stop"  
**Result:** Agent immediately stops speaking

### Scenario 3: Agent silent
**User:** "yeah"  
**Result:** Agent responds normally

### Scenario 4: Mixed input
**User:** "yeah but wait"  
**Result:** Agent interrupts

### Notes
- Agent speaking state is derived from the TTS audio stream
- Passive acknowledgements are ignored only while speaking
- Explicit interrupt commands are always respected

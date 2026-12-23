import os
LINE = "I stopped between 4 and 5 because the man reading my expired inspection certificate out loud deserved time to reach the scary part."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(LINE)

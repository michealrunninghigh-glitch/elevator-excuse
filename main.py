import os
LINE = "I stopped between 6 and 7 because the man who hit Close while watching a grandmother run for me can now wait exactly as long as she would have."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(LINE)

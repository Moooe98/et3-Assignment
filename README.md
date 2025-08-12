📂 File Organizer Script

📌 Option Chosen
**Option 1 – File Organizer**  
Organizes files in a specified folder into categories based on file type.

---

🚀 How to Run

1️⃣ Requirements
- **Python 3.x** installed on your system.

2️⃣ Commands
Run in **Command Prompt** (Windows) or **Terminal** (Mac/Linux):

bash
🛠 Actual run (moves files)
python file_organizer.py "E:\Downloads\game"

🧪 Simulation mode (no files moved)
python file_organizer.py "E:\Downloads\game" --simulate


🛠 Language & Tools
- **Language:** Python 3  
- **Built-in Libraries:**
  - os
  - shutil
  - argparse
  - collections

---

✨ Features
📁 **Automatic categorization** into:
- 🖼 Images
- 📄 Documents
- 🎥 Videos
- 📦 Others

📂 **Additional functionality:**
- Creates category folders if they don’t exist.
- 🧪 Simulation mode (--simulate) to preview actions.
- 📊 Summary report of files moved per category.
- 🚫 Skips subfolders; processes only files in the target folder.

---

📝 Notes
- Designed for quick file organization.
- Can be extended by adding more file extensions to categories in the script.

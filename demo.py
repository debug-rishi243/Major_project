"""Demo and import checker for the Jarvis project.

Run this file to verify that required Python packages are installed.
If all required packages are present, you can choose to launch `jarvis.py` from here.
"""

import importlib
import sys

REQUIRED = [
	"pyttsx3",
	"speech_recognition",
	"wikipedia",
	"pygame",
	"gtts",
	"openai",
	"musicLibrary",
]

OPTIONAL = [
	"pyaudio",  # for microphone support on Windows (often installed via pipwin)
]


def check_imports():
	missing = []
	print("Checking required packages...")
	for name in REQUIRED:
		try:
			importlib.import_module(name)
			print(f"  OK: {name}")
		except Exception as e:
			print(f"  MISSING: {name} ({e.__class__.__name__})")
			missing.append(name)

	print("\nChecking optional packages...")
	for name in OPTIONAL:
		try:
			importlib.import_module(name)
			print(f"  OK: {name}")
		except Exception:
			print(f"  Optional not installed: {name}")

	return missing


def main():
	missing = check_imports()
	if missing:
		print("\nSome required packages are missing. Install them with:")
		print("  pip install -r requirements.txt")
		print("Then re-run this script.")
		return

	# All required imports available — offer to run jarvis directly
	try:
		run = input("\nAll checks passed. Run Jarvis now? [y/N]: ")
	except Exception:
		run = "n"

	if run.strip().lower() == "y":
		try:
			import jarvis

			print("Launching Jarvis...")
			jarvis.main()
		except Exception as e:
			print("Failed to launch Jarvis:", e)
	else:
		print("Done. You can run Jarvis with: py jarvis.py")


if __name__ == "__main__":
	main()


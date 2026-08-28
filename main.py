import os
import sys
import subprocess

REQUIRED_PACKAGES = ["colorama", "pyfiglet"]

def auto_install_requirements():
    for package in REQUIRED_PACKAGES:
        try:
            __import__(package)
        except ImportError:
            print(f"[+] Installation automatique de : {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])

auto_install_requirements()

import pyfiglet
from colorama import init, Fore, Style

init(autoreset=True)

RAINBOW_COLORS = [
    Fore.RED, Fore.LIGHTRED_EX, Fore.YELLOW, Fore.LIGHTYELLOW_EX,
    Fore.GREEN, Fore.LIGHTGREEN_EX, Fore.CYAN, Fore.LIGHTCYAN_EX,
    Fore.BLUE, Fore.LIGHTBLUE_EX, Fore.MAGENTA, Fore.LIGHTMAGENTA_EX
]

def make_rainbow_text(text):
    colored_result = ""
    color_index = 0
    for char in text:
        if char in ["\n", "\r", " "]:
            colored_result += char
        else:
            colored_result += Style.BRIGHT + RAINBOW_COLORS[color_index % len(RAINBOW_COLORS)] + char
            color_index += 1
    return colored_result + Style.RESET_ALL

def print_banner():
    figlet_text = pyfiglet.figlet_format("TANKACHI", font="standard")
    print(Fore.RED + Style.BRIGHT + "==========================================================================")
    print(make_rainbow_text(figlet_text), end="")
    print(Fore.RED + Style.BRIGHT + "               [ PROJECT SCAFFOLD GENERATOR CLI ]")
    print(Fore.RED + Style.BRIGHT + "                         BY TANKACHI")
    print(Fore.RED + Style.BRIGHT + "==========================================================================" + Style.RESET_ALL)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def create_project_structure(project_name):
    base_dir = os.path.join("projects_output", project_name)
    
    folders = [
        base_dir,
        os.path.join(base_dir, "src"),
        os.path.join(base_dir, "tests"),
        os.path.join(base_dir, "docs")
    ]
    
    files = {
        os.path.join(base_dir, "README.md"): f"# {project_name}\n\nCréé avec Project Scaffold CLI par TANKACHI.\n",
        os.path.join(base_dir, "requirements.txt"): "# Dépendances du projet\ncolorama\n",
        os.path.join(base_dir, "src", "main.py"): 'if __name__ == "__main__":\n    print("Hello from ' + project_name + '!")\n',
        os.path.join(base_dir, ".gitignore"): "__pycache__/\nvenv/\n*.pyc\n"
    }

    try:
        for folder in folders:
            os.makedirs(folder, exist_ok=True)
            
        for file_path, content in files.items():
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
                
        return os.path.abspath(base_dir)
    except Exception as e:
        print(Fore.RED + f"[!] Erreur : {str(e)}")
        return None

def main():
    clear_screen()
    print_banner()

    while True:
        print(Fore.CYAN + "\n[?] Entrez le nom de votre nouveau projet :\n")
        project_name = input(Fore.YELLOW + " > ").strip()

        if not project_name:
            print(Fore.RED + "[!] Le nom du projet ne peut pas être vide.")
            continue

        print(Fore.YELLOW + f"\n[*] Création de la structure pour '{project_name}'...")
        path = create_project_structure(project_name)

        if path:
            print(Fore.GREEN + Style.BRIGHT + f"\n[✔] Projet généré avec succès !")
            print(Fore.CYAN + f" 📁 Dossier cible : {path}")
        else:
            print(Fore.RED + "[!] Échec de la création du projet.")

        choice = input(Fore.WHITE + "\nCréer un autre projet ? (o/n) : ").strip().lower()
        if choice != 'o':
            break
        clear_screen()
        print_banner()

    print(Fore.GREEN + "\nMerci d'avoir utilisé Project Scaffold Generator par TANKACHI !")
    input(Fore.YELLOW + "\nAppuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()
import os
import re
import argparse
from pathlib import Path

def search_theme_dark(directory, file_extensions=None, case_sensitive=False):
    """
    Recherche le terme 'theme-dark' dans les fichiers d'un répertoire
    
    Args:
        directory (str): Chemin du répertoire à analyser
        file_extensions (list): Extensions de fichiers à rechercher
        case_sensitive (bool): Recherche sensible à la casse
    """
    if file_extensions is None:
        file_extensions = ['.html', '.css', '.js', '.ts', '.jsx', '.tsx', '.vue', '.svelte', '.php']
    
    pattern = r'theme-dark'
    if not case_sensitive:
        pattern = re.compile(pattern, re.IGNORECASE)
    else:
        pattern = re.compile(pattern)
    
    results = []
    
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = Path(root) / file
            
            # Vérifier l'extension du fichier
            if file_extensions and file_path.suffix.lower() not in file_extensions:
                continue
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    matches = pattern.findall(content)
                    
                    if matches:
                        results.append({
                            'file': str(file_path),
                            'matches': len(matches),
                            'lines': []
                        })
                        
                        # Optionnel: trouver les lignes spécifiques
                        lines = content.split('\n')
                        for i, line in enumerate(lines, 1):
                            if pattern.search(line):
                                results[-1]['lines'].append({
                                    'line_number': i,
                                    'content': line.strip()
                                })
                        
            except (UnicodeDecodeError, PermissionError, IOError) as e:
                print(f"⚠️  Impossible de lire le fichier {file_path}: {e}")
    
    return results

def display_results(results, show_lines=False):
    """Affiche les résultats de la recherche"""
    if not results:
        print("❌ Aucune occurrence de 'theme-dark' trouvée.")
        return
    
    print(f"✅ {len(results)} fichier(s) contenant 'theme-dark' trouvé(s):\n")
    
    for result in results:
        print(f"📄 Fichier: {result['file']}")
        print(f"   🔢 Occurrences: {result['matches']}")
        
        if show_lines and result['lines']:
            print("   📍 Lignes trouvées:")
            for line_info in result['lines']:
                print(f"      Ligne {line_info['line_number']}: {line_info['content']}")
        print()

def main():
    parser = argparse.ArgumentParser(description="Recherche le terme 'theme-dark' dans les fichiers")
    parser.add_argument('directory', help="Répertoire à analyser")
    parser.add_argument('-e', '--extensions', nargs='+', 
                       help="Extensions de fichiers à rechercher (ex: .html .css .js)")
    parser.add_argument('-l', '--lines', action='store_true',
                       help="Afficher les lignes contenant le terme")
    parser.add_argument('-c', '--case-sensitive', action='store_true',
                       help="Recherche sensible à la casse")
    
    args = parser.parse_args()
    
    # Vérifier que le répertoire existe
    if not os.path.exists(args.directory):
        print(f"❌ Le répertoire '{args.directory}' n'existe pas.")
        return
    
    print(f"🔍 Recherche de 'theme-dark' dans: {args.directory}")
    if args.extensions:
        print(f"📁 Extensions: {', '.join(args.extensions)}")
    print()
    
    results = search_theme_dark(
        args.directory, 
        args.extensions, 
        args.case_sensitive
    )
    
    display_results(results, args.lines)

if __name__ == "__main__":
    # Exemple d'utilisation sans arguments en ligne de commande
    if len(os.sys.argv) == 1:
        # Mode interactif si aucun argument n'est fourni
        directory = input("Entrez le chemin du répertoire à analyser: ").strip()
        if not directory:
            directory = "."  # Répertoire courant par défaut
        
        show_lines = input("Afficher les lignes? (o/n): ").lower().strip() == 'o'
        case_sensitive = input("Recherche sensible à la casse? (o/n): ").lower().strip() == 'o'
        
        print(f"\n🔍 Recherche de 'theme-dark' dans: {directory}")
        print()
        
        results = search_theme_dark(directory, case_sensitive=case_sensitive)
        display_results(results, show_lines)
    else:
        main()
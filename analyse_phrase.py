#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Checkpoint: Analyse Professionnelle d'une Phrase

Module qui analyse une phrase caractère par caractère pour déterminer:
    - La longueur de la phrase
    - Le nombre de mots
    - Le nombre de voyelles

Auteur: Assistant
Date: 2026
Version: 1.0
"""


def obtenir_phrase_utilisateur():
    """
    Récupère une phrase de l'utilisateur.
    
    Returns:
        str: La phrase saisie par l'utilisateur
        
    Raises:
        ValueError: Si la phrase ne se termine pas par un point
    """
    while True:
        phrase = input("Entrez une phrase (terminée par un point): ").strip()
        
        if not phrase:
            print("Erreur: La phrase ne peut pas être vide.")
            continue
            
        if not phrase.endswith('.'):
            print("Erreur: La phrase doit se terminer par un point.")
            continue
            
        return phrase


def analyser_phrase(phrase):
    """
    Analyse une phrase caractère par caractère.
    
    Args:
        phrase (str): La phrase à analyser
        
    Returns:
        dict: Dictionnaire contenant les résultats de l'analyse:
            - 'longueur': nombre de caractères
            - 'nombre_mots': nombre de mots
            - 'nombre_voyelles': nombre de voyelles
    """
    # Initialiser les trois compteurs
    longueur = 0
    nombre_mots = 0
    nombre_voyelles = 0
    
    # Voyelles (majuscules et minuscules)
    voyelles = 'aeiouy'
    
    # Traiter la phrase caractère par caractère
    for i in range(len(phrase)):
        caractere = phrase[i]
        
        # 1. Compter la longueur (tous les caractères)
        longueur += 1
        
        # 2. Compter les voyelles
        if caractere.lower() in voyelles:
            nombre_voyelles += 1
        
        # 3. Compter les mots (espaces indiquent les séparations)
        if caractere == ' ':
            nombre_mots += 1
    
    # Le nombre de mots = nombre d'espaces + 1 (sauf phrase vide)
    if longueur > 1:
        nombre_mots += 1
    
    return {
        'longueur': longueur,
        'nombre_mots': nombre_mots,
        'nombre_voyelles': nombre_voyelles
    }


def afficher_resultats(phrase, resultats):
    """
    Affiche les résultats de l'analyse de manière professionnelle.
    
    Args:
        phrase (str): La phrase analysée
        resultats (dict): Dictionnaire des résultats
    """
    print("\n" + "=" * 50)
    print("RÉSULTATS DE L'ANALYSE DE PHRASE")
    print("=" * 50)
    print(f"\nPhrase analysée: {phrase}")
    print("-" * 50)
    print(f"Longueur de la phrase:  {resultats['longueur']:>3} caractères")
    print(f"Nombre de mots:         {resultats['nombre_mots']:>3} mots")
    print(f"Nombre de voyelles:     {resultats['nombre_voyelles']:>3} voyelles")
    print("=" * 50 + "\n")


def main():
    """Fonction principale du programme."""
    print("\n" + "=" * 50)
    print("ANALYSEUR PROFESSIONNEL DE PHRASES")
    print("=" * 50)
    
    try:
        # Obtenir la phrase
        phrase = obtenir_phrase_utilisateur()
        
        # Analyser la phrase
        resultats = analyser_phrase(phrase)
        
        # Afficher les résultats
        afficher_resultats(phrase, resultats)
        
    except KeyboardInterrupt:
        print("\n\nProgramme interrompu par l'utilisateur.")
    except Exception as e:
        print(f"\nErreur: {e}")


if __name__ == "__main__":
    main()

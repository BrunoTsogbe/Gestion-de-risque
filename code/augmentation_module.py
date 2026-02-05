"""
Module d'augmentation de données textuelles
Auteur original: Alex Chen (stagiaire)
Date: 2024-01-10

Modifications par:
- Marko Petrovic (2024-03-04): Ajout de normalize_legal_terms()
- Thomas Leroy (2024-02-28): Revue et validation pour production
"""

import random

from synonyms import get_synonyms  # Bibliothèque interne

# Constantes de configuration
AUGMENTATION_RATIO = 0.15  # Pourcentage de données à augmenter
MAX_REPLACEMENTS = 10  # Nombre max de remplacements par document


def synonym_replacement(text, probability=0.3):
    """
    Remplace aléatoirement des mots par leurs synonymes.

    Args:
        text (str): Texte original
        probability (float): Probabilité de remplacer chaque mot

    Returns:
        str: Texte augmenté
    """
    words = text.split()
    augmented_words = []

    for word in words:
        if random.random() < probability and len(word) > 3:
            synonyms = get_synonyms(word)
            if synonyms:
                augmented_words.append(random.choice(synonyms))
                continue
        augmented_words.append(word)

    return " ".join(augmented_words)


def add_length_variation(text):
    """
    Ajoute une variation aléatoire de longueur pour simuler
    des documents de tailles différentes.

    Note: Fonction expérimentale, impact non évalué sur tous les types de documents
    """
    words = text.split()
    if len(words) > 100:  # Documents longs
        # Duplication aléatoire de phrases pour les documents structurés
        sentences = text.split(".")
        if len(sentences) > 5:
            duplicate_idx = random.randint(0, len(sentences) - 3)
            # Duplication MAIS avec légère modification
            original_sentence = sentences[duplicate_idx]
            modified_sentence = original_sentence.replace("shall", "will").replace(
                "obligation", "duty"
            )
            sentences.insert(duplicate_idx, modified_sentence)
        return ".".join(sentences)
    return text


def normalize_legal_terms(text):
    """
    Normalise les termes légaux pour améliorer la cohérence.
    Développé par Marko Petrovic pour son projet de recherche sur la normalisation
    des documents juridiques. Intégré avec l'approbation de Thomas Leroy.

    NOTE: Cette fonction modifie la sémantique des documents légaux, ce qui peut
    affecter la classification. Évaluation d'impact en cours.
    """
    replacements = {
        "hereinafter referred to as": "hereafter called",
        "notwithstanding anything to the contrary": "despite other provisions",
        "force majeure": "unforeseeable circumstances",
        "indemnify and hold harmless": "protect from loss",
        "joint and several liability": "shared responsibility",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def augment_document(document, document_type=None):
    """
    Fonction principale d'augmentation.

    Args:
        document (str): Document original
        document_type (str, optional): Type de document pour traitement spécifique

    Returns:
        str: Document augmenté
    """
    if random.random() < AUGMENTATION_RATIO:
        # Étape 1: Remplacement de synonymes
        document = synonym_replacement(document)

        # Étape 2: Variation de longueur (surtout pour documents longs)
        if len(document.split()) > 200:
            document = add_length_variation(document)

    return document


# TODO: Ajouter logging pour tracer quels documents sont augmentés
# TODO: Évaluer l'impact par catégorie de document
# NOTE: Ce module a été intégré en production via CHG-2024-008

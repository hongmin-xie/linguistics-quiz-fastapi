#! /usr/bin/env python3
# -*- coding:utf8 -*-
# Original author: Nicolas DAVID
# Extended by: Wenci LI and Hongmin XIE
# ALAO Project - Université Grenoble Alpes, 2025

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd
import random

api = FastAPI(
    title="API Quiz – Introduction à la linguistique(Bobokalonov & Bobokalonov, 2022)",
    description="Cette API permet de générer des quiz basés sur l’ouvrage "
                "« Introduction à la linguistique » de Bobokalonov & Bobokalonov (2022). "
                "Elle offre un outil interactif pour réviser les notions fondamentales de la linguistique "
                "telles que la phonétique, la phonologie, la morphologie, la syntaxe, la sémantique, "
                "la pragmatique, la sociolinguistique.\n\n"
                "Fonctionnalités principales:\n\n"
                "-GET /: vérification que l’API fonctionne\n\n"
                "-GET /verify : vérification simple de l’état de l’API.\n\n"
                "-POST /generate_quiz : génération d’un quiz aléatoire selon un niveau et des catégories.\n\n"
                "-POST /create_question : ajout d’une nouvelle question dans le fichier TSV",
    version="1.0.1")  

@api.get('/', name="Page d'accueil", tags=["home"], responses={200: {"description": "L'API répond correctement."}})
def get_index():
    """
    Cette route correspond à la page d’accueil de l’API. Elle permet de vérifier que le service est accessible et renvoie 
    un petit message pour confirmer que l’API est prête à être utilisée.
    """
    return {"message": "Bienvenue sur l’API Quiz – Introduction à la linguistique."}

@api.get("/verify",name="Vérification de l'API", tags=["home"], responses={200: {"description": "L'API est en ligne et opérationnelle."}})
def verify():
    """
    Cette route permet de vérifier que l’API fonctionne bien. Elle renvoie un petit message  pour confirmer que le service est 
    en ligne et prêt à être utilisé.
    """
    return {"message": "L’API fonctionne correctement."}



def load_data():
    """
    Charge le fichier 'questions.csv', qui contient les questions utilisées pour générer les quiz.
    Le fichier est au format TSV (séparé par des tabulations) et doit contenir les colonnes suivantes :
    - question : le texte de la question
    - categorie : la catégorie linguistique
    - niveau : le niveau de difficulté
    - reponse : la bonne réponse
    - reponseA/B/C/D : les propositions de réponse

    La fonction retourne une liste de dictionnaires, chaque dictionnaire représentant une question.
    """
    return pd.read_csv('questions.csv', sep='\t').to_dict(orient='records')

data = load_data()

class QuizRequest(BaseModel):
    """
    Ce modèle représente la requête envoyée à generate_quiz. 
    Il contient le niveau souhaité, les catégories à inclure et le nombre total de questions que l’utilisateur veut obtenir.

    level  : niveau de difficulté (Débutant, Avancé, Intermédiaire.)
    categories : liste de catégories (Phonétique, Phonologie, Morphologie, Syntaxe, Sémantique, Pragmatique, Sociolinguistique, 
    Neurolinguistique, Stylistique,Lexicographie)
    number_of_questions : nombre de questions souhaité dans le quiz
    """
    level: str
    categories: List[str]
    number_of_questions: int

class QuizResponse(BaseModel):
    """
    Ce modèle correspond à la réponse produite par generate_quiz et contient simplement 
    la liste des questions sélectionnées aléatoirement selon les paramètres fournis.
    """
    quiz: List[dict]

generate_quiz_responses = {
    200: {"description": "Quiz généré avec succès."},
    400: {"description": "Paramètres invalides (nombre de questions)."},
    404: {"description": "Aucune question trouvée pour le niveau ou catégories fournis."}
}

@api.post("/generate_quiz", response_model=QuizResponse, tags=["quiz"], responses=generate_quiz_responses)
def generate_quiz(request: QuizRequest):

    """
    Cette fonction crée un quiz en choisissant des questions au hasard parmi celles qui correspondent au niveau et aux catégories 
    demandés. Elle filtre les données, sélectionne le nombre de questions souhaité et renvoie le quiz, ou indique une erreur si aucune 
    question ne correspond ou si la quantité demandée est impossible.

    """
    try:

        filtered_data = [q for q in data if q["niveau"] == request.level and q["categorie"] in request.categories]

        if len(filtered_data) == 0:
            raise IndexError()

        quiz = random.sample(filtered_data, request.number_of_questions)

        return {"quiz": quiz}

    except IndexError:
        raise HTTPException(
            status_code=404,
            detail="Aucune question disponible pour ce niveau / ces catégories.",
        )

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Nombre de questions demandé invalide pour l’échantillon disponible.",
        )

class QuestionRequest(BaseModel):
    """
    Ce modèle correspond à la requête envoyée à create_question et contient toutes les informations nécessaires pour ajouter 
    une nouvelle question, 
    notamment:
    question  : texte de la question
    categorie : catégorie de la question
    niveau    : niveau de la question
    reponse   : bonne réponse
    reponseA/B/C/D : propositions de réponse (C et D sont optionnelles)
    """
    question: str
    categorie: str
    niveau: str
    reponse: str
    reponseA: str
    reponseB: str
    reponseC: Optional[str] = None
    reponseD: Optional[str] = None

create_question_responses = {
    200: {"description": "Question ajoutée et sauvegardée avec succès."},
    400: {"description": "Données de la question incomplètes ou invalides."},
    500: {"description": "Erreur interne lors de l'écriture du fichier TSV."}
    }

@api.post("/create_question", tags=["questions"], responses=create_question_responses)
def create_question(request: QuestionRequest):
    """
     Cette fonction sert à ajouter une nouvelle question dans le fichier utilisé par l’API. Elle prend les informations envoyées 
     par l’utilisateur, crée une entrée complète, l’ajoute à la liste des questions et met à jour le fichier pour que la nouvelle 
     question soit disponible dans les futurs quiz.
    """
    new_question = {
        "question": request.question,
        "categorie": request.categorie,
        "niveau": request.niveau,
        "reponse": request.reponse,
        "reponseA": request.reponseA,
        "reponseB": request.reponseB,
        "reponseC": request.reponseC,
        "reponseD": request.reponseD
    }

    

    data.append(new_question)

    df = pd.DataFrame(data)

    df.to_csv('questions.csv', sep='\t', index=False)

    return {"message": "Question ajoutée avec succès."}
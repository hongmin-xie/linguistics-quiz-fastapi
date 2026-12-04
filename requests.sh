curl -X 'GET' 'http://localhost:8000/'

curl -X 'GET' 'http://localhost:8000/verify'

curl -X 'POST' -i \
  'http://localhost:8000/generate_quiz' \
  -H 'Content-Type: application/json' \
  -d '{
  "level": "Débutant",
  "categories": ["Syntaxe"],
  "number_of_questions": 3

}'

curl -X 'POST' -i \
  'http://localhost:8000/create_question' \
  -H 'Content-Type: application/json' \
  -d '{
  "question": "Quel est l'objet d'étude de la linguistique ?",
  "categorie": "Sémantique",
  "niveau": "Débutant",
  "reponse": "reponseA",
  "reponseA": "L'étude scientifique des langues et du langage",
  "reponseB": "L'étude des sociétés humaines",
  "reponseC": "L'analyse des textes littéraires",
  "reponseD": "L'enseignement des langues étrangères"
}'
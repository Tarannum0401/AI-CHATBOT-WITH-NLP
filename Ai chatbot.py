import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import random

# nltk data
import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')
lemmatrizer= WordNetLemmatizer()


# predefine intent with keyword and responses
intents={
    "greeting":{
        "keywords":["Hello","Hii","Hey","Good Morning","Good Afternoon","Good Evening","Good Night"],
        "responses":["Hello!","Hii there!","Hey!","Hi ,how can I help you",]
    },
    "goodbye":{
        "keywords":["bye","goodbye","see you ","farewell","okay"],
        "responses":["Goodbye!","see you soon!",'see you later!',"Take care!"]
    },
    "name":{
        "keywords":["your name","who are you","what's your name",],
        "responses":["I m a chatbot creating using NLP.","You can call me chatNLP!"]
    },
    "age":{
        "keywords":["your age","how old are you","what is your age"],
        "responses":["I m ageless, living in your terminal!","I was created just now"]
    },
    "thank you":{
        "keywords":["thankyou","thanks","thx","shukriya"],
        "responses":["you are welcome!","welcome","wlc","it's ok","No problem","Anytime"]
    },
    "default":{
        "responses":["Sorry I don't understand that !","Can you please rephares!","I m still learning,try again."]
    }
}

def preprocess(sentence):
    tokens = word_tokenize(sentence.lower(), preserve_line=True)
    return[lemmatrizer.lemmatize(token ) for token  in tokens]

def match_intent(user_input):
    tokens=preprocess(user_input)
    for intent,  data in intents.items():
        if "keywords"  not in data:
            continue
        for keyword in data ["keywords"]:
            keyword_tokens=preprocess(keyword)
            if any (word  in  tokens  for word in keyword_tokens):
                return intent
    return"default"

def  get_response(intent):
    intent_data=intents.get(intent,intents["default"])
    return random.choice(intent_data["responses"])

def  chat():
    print("Chatbot: Hello! Type'exit' to  end  the  chat.")
    while True:
        user_input=input("You:  ")
        if  user_input.lower() in ["exit","quit","bye"]:
            print("Chatbot:",random.choice(intents ["goodbye"]["responses"]))
            break
        intent=match_intent(user_input)
        response=get_response(intent)
        print("Chatbot:", response)

if  __name__== "__main__":
    chat()
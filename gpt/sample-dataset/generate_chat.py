"""Generate a tiny chat corpus for the mini GPT demo."""

from __future__ import annotations

import random
from pathlib import Path

random.seed(7)

# (name, article, description, habitat, sound or "")
ANIMALS = [
    ("cat", "a", "small soft animal", "in a house", "meow"),
    ("dog", "a", "friendly loyal animal", "in a house", "woof"),
    ("bird", "a", "animal that can fly", "in trees and sky", ""),
    ("fish", "a", "animal that lives in water", "in the water", ""),
    ("horse", "a", "big strong animal", "on a farm", ""),
    ("cow", "a", "farm animal", "on a farm", "moo"),
    ("pig", "a", "farm animal", "on a farm", "oink"),
    ("duck", "a", "bird that can swim", "near water", "quack"),
    ("frog", "a", "animal that can jump", "near water", ""),
    ("rabbit", "a", "soft small animal", "in a field", ""),
    ("mouse", "a", "tiny animal", "in a house", ""),
    ("bear", "a", "big strong animal", "in the wild", ""),
    ("lion", "a", "big wild cat", "in the wild", "roar"),
    ("tiger", "a", "big striped cat", "in the wild", "roar"),
    ("elephant", "an", "very big animal", "in the wild", ""),
    ("monkey", "a", "animal that can climb trees", "in trees", ""),
    ("snake", "a", "long thin animal", "in the wild", ""),
    ("turtle", "a", "animal with a hard shell", "near water", ""),
    ("chicken", "a", "farm bird", "on a farm", ""),
    ("sheep", "a", "soft farm animal", "on a farm", "baa"),
    ("fox", "a", "clever wild animal", "in the wild", ""),
    ("wolf", "a", "wild dog", "in the wild", "howl"),
    ("bee", "a", "tiny insect that makes honey", "in flowers", ""),
    ("ant", "an", "tiny insect", "on the ground", ""),
    ("whale", "a", "very big ocean animal", "in the ocean", ""),
    ("dolphin", "a", "smart ocean animal", "in the ocean", ""),
    ("shark", "a", "big ocean animal", "in the ocean", ""),
    ("penguin", "a", "bird that can swim", "in the cold", ""),
    ("owl", "an", "bird that flies at night", "in trees", ""),
    ("eagle", "an", "big bird that can fly high", "in the sky", ""),
    ("deer", "a", "fast wild animal", "in the forest", ""),
    ("goat", "a", "farm animal", "on a farm", ""),
    ("zebra", "a", "wild animal with stripes", "in the wild", ""),
    ("giraffe", "a", "tall wild animal", "in the wild", ""),
    ("panda", "a", "soft black and white bear", "in the forest", ""),
    ("koala", "a", "soft animal that climbs trees", "in trees", ""),
    ("kangaroo", "a", "animal that can jump far", "in the wild", ""),
    ("crocodile", "a", "big animal that can swim", "near water", ""),
    ("spider", "a", "tiny animal that makes a web", "on the ground", ""),
    ("butterfly", "a", "insect with pretty wings", "in flowers", ""),
]

FLY = {"bird", "eagle", "owl", "duck", "butterfly", "bee"}
NO_FLY = {"cat", "dog", "cow", "pig", "sheep", "horse", "goat", "rabbit", "mouse"}
SWIM = {"fish", "duck", "frog", "whale", "dolphin", "shark", "penguin", "turtle", "crocodile"}
JUMP = {"frog", "rabbit", "kangaroo"}
CLIMB = {"monkey", "koala", "panda", "cat"}

# (name, article, description, where / role, related fact or "")
COMPUTERS = [
    ("computer", "a", "machine that runs programs", "on a desk", "cpu"),
    ("laptop", "a", "portable computer", "on a desk or bag", "battery"),
    ("desktop", "a", "computer that stays on a desk", "on a desk", "monitor"),
    ("cpu", "a", "brain of the computer", "inside the computer", "chip"),
    ("gpu", "a", "chip that draws graphics", "inside the computer", "graphics"),
    ("ram", "a", "short term computer memory", "inside the computer", "memory"),
    ("memory", "a", "place to store data", "inside the computer", "ram"),
    ("hard disk", "a", "device that stores files", "inside the computer", "storage"),
    ("ssd", "an", "fast storage device", "inside the computer", "storage"),
    ("keyboard", "a", "device used to type", "on a desk", "keys"),
    ("computer mouse", "a", "device used to point and click", "on a desk", "pointer"),
    ("monitor", "a", "screen that shows output", "on a desk", "display"),
    ("screen", "a", "display that shows images", "on a desk", "monitor"),
    ("printer", "a", "device that prints on paper", "on a desk", "paper"),
    ("speaker", "a", "device that plays sound", "on a desk", "audio"),
    ("microphone", "a", "device that records sound", "on a desk", "audio"),
    ("webcam", "a", "camera for video chat", "on a desk", "camera"),
    ("usb", "a", "port used to connect devices", "on a computer", "cable"),
    ("cable", "a", "wire that connects devices", "behind a desk", "usb"),
    ("wifi", "a", "wireless internet connection", "in a network", "internet"),
    ("internet", "the", "network that connects computers", "around the world", "wifi"),
    ("browser", "a", "program used to open websites", "on a computer", "web"),
    ("website", "a", "page on the internet", "on the internet", "browser"),
    ("email", "an", "message sent over the internet", "on a computer", "inbox"),
    ("file", "a", "piece of stored data", "on a disk", "folder"),
    ("folder", "a", "place that holds files", "on a disk", "file"),
    ("program", "a", "set of instructions for a computer", "on a computer", "code"),
    ("software", "a", "programs that run on a computer", "on a computer", "app"),
    ("hardware", "a", "physical parts of a computer", "inside a computer", "cpu"),
    ("app", "an", "program that does a task", "on a computer or phone", "software"),
    ("code", "a", "text that tells a computer what to do", "in a program", "python"),
    ("python", "a", "popular programming language", "in software", "code"),
    ("bug", "a", "error in a program", "in code", "fix"),
    ("server", "a", "computer that serves data", "on a network", "internet"),
    ("cloud", "the", "remote computers that store data", "on the internet", "server"),
    ("password", "a", "secret word used to log in", "on an account", "login"),
    ("battery", "a", "power source for a laptop", "inside a laptop", "power"),
    ("router", "a", "device that shares wifi", "in a home", "wifi"),
    ("chip", "a", "small electronic part", "inside a computer", "cpu"),
    ("phone", "a", "small computer you can carry", "in a pocket", "app"),
]

INPUT_DEVICES = {"keyboard", "computer mouse", "microphone", "webcam"}
OUTPUT_DEVICES = {"monitor", "screen", "printer", "speaker"}
STORAGE = {"hard disk", "ssd", "file", "folder", "memory", "ram"}
NETWORK = {"wifi", "internet", "router", "server", "cloud", "email", "website", "browser"}
CODE_RELATED = {"code", "python", "program", "software", "app", "bug"}

# (name, article, description, where / role, related fact or "")
BIOLOGY = [
    ("cell", "a", "basic unit of life", "in all living things", "life"),
    ("dna", "a", "molecule that carries genetic information", "inside the cell", "gene"),
    ("gene", "a", "part of dna that controls a trait", "in dna", "dna"),
    ("chromosome", "a", "structure that holds dna", "inside the cell", "dna"),
    ("protein", "a", "molecule that does work in the body", "in the body", "gene"),
    ("enzyme", "an", "protein that speeds up reactions", "in the body", "protein"),
    ("nucleus", "a", "control center of the cell", "inside the cell", "dna"),
    ("membrane", "a", "thin cover around the cell", "around the cell", "cell"),
    ("mitochondria", "a", "part that makes energy in the cell", "inside the cell", "energy"),
    ("chloroplast", "a", "part that helps plants make food", "inside plant cells", "plant"),
    ("bacteria", "a", "tiny living thing made of one cell", "in many places", "cell"),
    ("virus", "a", "tiny germ that needs a host to copy itself", "in living hosts", "germ"),
    ("plant", "a", "living thing that makes food from sunlight", "on land", "leaf"),
    ("leaf", "a", "plant part that catches sunlight", "on a plant", "plant"),
    ("root", "a", "plant part that takes water from soil", "under the ground", "plant"),
    ("seed", "a", "plant part that can grow a new plant", "in soil", "plant"),
    ("flower", "a", "plant part that helps make seeds", "on a plant", "seed"),
    ("animal", "an", "living thing that eats food to live", "on land or water", "life"),
    ("human", "a", "person with a complex body", "on earth", "body"),
    ("heart", "a", "organ that pumps blood", "in the chest", "blood"),
    ("brain", "a", "organ that controls thinking", "in the head", "nerve"),
    ("lung", "a", "organ that helps you breathe", "in the chest", "oxygen"),
    ("stomach", "a", "organ that helps digest food", "in the belly", "food"),
    ("liver", "a", "organ that cleans blood and helps digestion", "in the belly", "blood"),
    ("kidney", "a", "organ that cleans waste from blood", "in the belly", "blood"),
    ("bone", "a", "hard part that supports the body", "in the body", "skeleton"),
    ("muscle", "a", "body part that helps you move", "in the body", "bone"),
    ("blood", "a", "fluid that carries oxygen in the body", "in the body", "heart"),
    ("skin", "a", "outer cover that protects the body", "on the body", "body"),
    ("nerve", "a", "cell that sends signals in the body", "in the body", "brain"),
    ("eye", "an", "organ that helps you see", "in the face", "light"),
    ("ear", "an", "organ that helps you hear", "on the head", "sound"),
    ("oxygen", "an", "gas that animals need to live", "in the air", "lung"),
    ("carbon dioxide", "a", "gas that plants take in", "in the air", "plant"),
    ("photosynthesis", "a", "process plants use to make food", "in leaves", "sunlight"),
    ("respiration", "a", "process that uses oxygen for energy", "in cells", "oxygen"),
    ("digestion", "a", "process that breaks down food", "in the stomach", "food"),
    ("evolution", "an", "change in living things over time", "over many years", "gene"),
    ("ecosystem", "an", "group of living things and their home", "in nature", "habitat"),
    ("habitat", "a", "place where a living thing lives", "in nature", "ecosystem"),
    ("food chain", "a", "path of who eats whom", "in nature", "ecosystem"),
    ("species", "a", "group of similar living things", "in nature", "evolution"),
    ("fossil", "a", "old remains of a living thing", "in rock", "evolution"),
    ("skeleton", "a", "frame of bones in the body", "in the body", "bone"),
    ("antibody", "an", "body defense that fights germs", "in the blood", "immune"),
    ("vaccine", "a", "shot that helps the body learn to fight germs", "in medicine", "immune"),
    ("immune system", "the", "body system that fights germs", "in the body", "antibody"),
    ("neuron", "a", "nerve cell in the brain", "in the brain", "brain"),
    ("tissue", "a", "group of similar cells", "in the body", "cell"),
    ("organ", "an", "body part made of tissues", "in the body", "tissue"),
]

ORGANS = {
    "heart",
    "brain",
    "lung",
    "stomach",
    "liver",
    "kidney",
    "eye",
    "ear",
    "skin",
    "bone",
    "muscle",
}
CELL_PARTS = {"nucleus", "membrane", "mitochondria", "chloroplast", "dna", "chromosome"}
PLANT_PARTS = {"plant", "leaf", "root", "seed", "flower", "chloroplast", "photosynthesis"}
BODY_SYSTEMS = {"blood", "nerve", "neuron", "immune system", "antibody", "vaccine", "skeleton"}
LIFE_PROCESSES = {
    "photosynthesis",
    "respiration",
    "digestion",
    "evolution",
    "ecosystem",
    "habitat",
    "food chain",
}

# (country, capital, continent, language)
COUNTRIES = [
    ("myanmar", "naypyidaw", "asia", "burmese"),
    ("japan", "tokyo", "asia", "japanese"),
    ("china", "beijing", "asia", "chinese"),
    ("india", "new delhi", "asia", "hindi"),
    ("thailand", "bangkok", "asia", "thai"),
    ("vietnam", "hanoi", "asia", "vietnamese"),
    ("korea", "seoul", "asia", "korean"),
    ("singapore", "singapore", "asia", "english"),
    ("indonesia", "jakarta", "asia", "indonesian"),
    ("malaysia", "kuala lumpur", "asia", "malay"),
    ("philippines", "manila", "asia", "filipino"),
    ("bangladesh", "dhaka", "asia", "bengali"),
    ("pakistan", "islamabad", "asia", "urdu"),
    ("nepal", "kathmandu", "asia", "nepali"),
    ("sri lanka", "colombo", "asia", "sinhala"),
    ("united states", "washington", "north america", "english"),
    ("canada", "ottawa", "north america", "english"),
    ("mexico", "mexico city", "north america", "spanish"),
    ("brazil", "brasilia", "south america", "portuguese"),
    ("argentina", "buenos aires", "south america", "spanish"),
    ("peru", "lima", "south america", "spanish"),
    ("chile", "santiago", "south america", "spanish"),
    ("united kingdom", "london", "europe", "english"),
    ("france", "paris", "europe", "french"),
    ("germany", "berlin", "europe", "german"),
    ("italy", "rome", "europe", "italian"),
    ("spain", "madrid", "europe", "spanish"),
    ("portugal", "lisbon", "europe", "portuguese"),
    ("netherlands", "amsterdam", "europe", "dutch"),
    ("sweden", "stockholm", "europe", "swedish"),
    ("norway", "oslo", "europe", "norwegian"),
    ("switzerland", "bern", "europe", "german"),
    ("russia", "moscow", "europe", "russian"),
    ("turkey", "ankara", "asia", "turkish"),
    ("egypt", "cairo", "africa", "arabic"),
    ("nigeria", "abuja", "africa", "english"),
    ("kenya", "nairobi", "africa", "english"),
    ("south africa", "pretoria", "africa", "english"),
    ("morocco", "rabat", "africa", "arabic"),
    ("ethiopia", "addis ababa", "africa", "amharic"),
    ("australia", "canberra", "oceania", "english"),
    ("new zealand", "wellington", "oceania", "english"),
    ("fiji", "suva", "oceania", "english"),
]

ASIA = {
    "myanmar",
    "japan",
    "china",
    "india",
    "thailand",
    "vietnam",
    "korea",
    "singapore",
    "indonesia",
    "malaysia",
    "philippines",
    "bangladesh",
    "pakistan",
    "nepal",
    "sri lanka",
    "turkey",
}
EUROPE = {
    "united kingdom",
    "france",
    "germany",
    "italy",
    "spain",
    "portugal",
    "netherlands",
    "sweden",
    "norway",
    "switzerland",
    "russia",
}
AFRICA = {"egypt", "nigeria", "kenya", "south africa", "morocco", "ethiopia"}
AMERICAS = {
    "united states",
    "canada",
    "mexico",
    "brazil",
    "argentina",
    "peru",
    "chile",
}
OCEANIA = {"australia", "new zealand", "fiji"}

# (title, genre, short fact)
MOVIES = [
    ("toy story", "animation", "toys come to life"),
    ("finding nemo", "animation", "a fish looks for his son"),
    ("frozen", "animation", "a queen has ice powers"),
    ("moana", "animation", "a girl sails across the ocean"),
    ("the lion king", "animation", "a young lion becomes king"),
    ("shrek", "animation", "an ogre goes on a funny trip"),
    ("spider man", "action", "a hero can climb walls"),
    ("batman", "action", "a hero protects a city at night"),
    ("superman", "action", "a hero can fly and is very strong"),
    ("iron man", "action", "a hero wears a metal suit"),
    ("avengers", "action", "heroes team up to save the world"),
    ("star wars", "sci fi", "heroes fight in space"),
    ("jurassic park", "adventure", "dinosaurs come back to life"),
    ("titanic", "drama", "a ship sinks in the ocean"),
    ("the matrix", "sci fi", "people live inside a computer world"),
    ("inception", "sci fi", "people enter dreams inside dreams"),
    ("harry potter", "fantasy", "a boy learns magic at school"),
    ("lord of the rings", "fantasy", "friends fight to destroy a ring"),
    ("frozen 2", "animation", "elsa goes on a new journey"),
    ("coco", "animation", "a boy visits the land of the dead"),
    ("up", "animation", "an old man flies his house with balloons"),
    ("inside out", "animation", "feelings live inside a girl mind"),
    ("zootopia", "animation", "animals live in a big city"),
    ("kung fu panda", "animation", "a panda learns kung fu"),
    ("how to train your dragon", "animation", "a boy befriends a dragon"),
    ("the incredibles", "animation", "a family of heroes saves people"),
    ("minions", "animation", "small yellow helpers make funny trouble"),
    ("jumanji", "adventure", "a game pulls people into a wild world"),
    ("pirates of the caribbean", "adventure", "pirates sail for treasure"),
    ("indiana jones", "adventure", "a teacher looks for lost treasure"),
    ("back to the future", "sci fi", "a boy travels through time"),
    ("et", "sci fi", "a boy helps a friendly alien"),
    ("alien", "sci fi", "a crew faces a scary space creature"),
    ("terminator", "sci fi", "a robot comes from the future"),
    ("godzilla", "action", "a giant monster attacks a city"),
    ("king kong", "adventure", "a giant ape is taken to a city"),
    ("rocky", "drama", "a boxer trains hard to win"),
    ("forrest gump", "drama", "a kind man lives a long life story"),
    ("the godfather", "drama", "a family runs a powerful business"),
    ("jaws", "thriller", "a shark hunts near a beach town"),
]

ACTION = {"spider man", "batman", "superman", "iron man", "avengers", "godzilla"}
ANIMATION = {
    "toy story",
    "finding nemo",
    "frozen",
    "moana",
    "the lion king",
    "shrek",
    "frozen 2",
    "coco",
    "up",
    "inside out",
    "zootopia",
    "kung fu panda",
    "how to train your dragon",
    "the incredibles",
    "minions",
}
SCI_FI = {
    "star wars",
    "the matrix",
    "inception",
    "back to the future",
    "et",
    "alien",
    "terminator",
}
FANTASY = {"harry potter", "lord of the rings"}
ADVENTURE = {
    "jurassic park",
    "jumanji",
    "pirates of the caribbean",
    "indiana jones",
    "king kong",
}

# China topics: (name, kind, description, related)
CHINA_TOPICS = [
    ("china", "country", "a large country in asia", "asia"),
    ("beijing", "city", "the capital city of china", "china"),
    ("shanghai", "city", "a big city in china", "china"),
    ("guangzhou", "city", "a big city in south china", "china"),
    ("shenzhen", "city", "a modern city in south china", "china"),
    ("chengdu", "city", "a city famous for pandas", "panda"),
    ("xian", "city", "a city famous for the terracotta army", "history"),
    ("hangzhou", "city", "a city famous for west lake", "china"),
    ("hong kong", "city", "a special city in china", "china"),
    ("macau", "city", "a special city in china", "china"),
    ("chinese", "language", "the main language of china", "china"),
    ("mandarin", "language", "a common chinese language", "chinese"),
    ("great wall", "landmark", "a long wall built in china", "beijing"),
    ("forbidden city", "landmark", "an old palace in beijing", "beijing"),
    ("terracotta army", "landmark", "old clay soldier statues in xian", "xian"),
    ("west lake", "landmark", "a beautiful lake in hangzhou", "hangzhou"),
    ("panda", "animal", "a soft black and white bear from china", "chengdu"),
    ("dragon", "symbol", "a famous symbol in chinese culture", "china"),
    ("chinese new year", "festival", "the biggest festival in china", "spring"),
    ("mid autumn festival", "festival", "a festival with moon cakes", "moon cake"),
    ("dragon boat festival", "festival", "a festival with dragon boat races", "zongzi"),
    ("spring festival", "festival", "another name for chinese new year", "chinese new year"),
    ("dumpling", "food", "a popular chinese food", "china"),
    ("noodles", "food", "a popular chinese food", "china"),
    ("fried rice", "food", "a popular chinese rice dish", "china"),
    ("hot pot", "food", "a popular chinese shared soup meal", "chengdu"),
    ("tea", "drink", "a popular drink in china", "china"),
    ("moon cake", "food", "a sweet cake for mid autumn festival", "mid autumn festival"),
    ("zongzi", "food", "a sticky rice food for dragon boat festival", "dragon boat festival"),
    ("silk", "product", "a soft cloth made in china", "china"),
    ("kung fu", "culture", "a traditional chinese martial art", "china"),
    ("tai chi", "culture", "a slow chinese exercise", "china"),
    ("calligraphy", "culture", "beautiful chinese writing art", "chinese"),
    ("lantern", "culture", "a light used in chinese festivals", "chinese new year"),
    ("red envelope", "culture", "a red packet with money for new year", "chinese new year"),
    ("yangtze river", "river", "the longest river in china", "china"),
    ("yellow river", "river", "an important river in china", "china"),
    ("tibet", "region", "a high mountain region in china", "china"),
    ("silk road", "history", "an old trade path from china", "china"),
    ("confucius", "person", "a famous teacher from ancient china", "china"),
]

CHINA_CITIES = {
    "beijing",
    "shanghai",
    "guangzhou",
    "shenzhen",
    "chengdu",
    "xian",
    "hangzhou",
    "hong kong",
    "macau",
}
CHINA_FOOD = {"dumpling", "noodles", "fried rice", "hot pot", "tea", "moon cake", "zongzi"}
CHINA_FESTIVALS = {
    "chinese new year",
    "mid autumn festival",
    "dragon boat festival",
    "spring festival",
}
CHINA_LANDMARKS = {"great wall", "forbidden city", "terracotta army", "west lake"}

# Myanmar / Burmese topics: (name, kind, description, related)
BURMESE_TOPICS = [
    ("myanmar", "country", "a country in southeast asia", "asia"),
    ("burma", "country", "another name for myanmar", "myanmar"),
    ("burmese", "language", "the main language of myanmar", "myanmar"),
    ("naypyidaw", "city", "the capital city of myanmar", "myanmar"),
    ("yangon", "city", "the largest city in myanmar", "myanmar"),
    ("mandalay", "city", "a historic city in myanmar", "myanmar"),
    ("bagan", "city", "a city famous for many old temples", "temple"),
    ("inle lake", "landmark", "a beautiful lake in myanmar", "myanmar"),
    ("shwedagon pagoda", "landmark", "a famous golden pagoda in yangon", "yangon"),
    ("irrawaddy river", "river", "the main river in myanmar", "myanmar"),
    ("thanaka", "culture", "a yellow paste people wear on the face", "myanmar"),
    ("longyi", "culture", "a traditional cloth worn in myanmar", "myanmar"),
    ("mingalaba", "greeting", "a burmese word that means hello", "burmese"),
    ("thingyan", "festival", "the burmese water festival", "myanmar"),
    ("thadingyut", "festival", "the festival of lights in myanmar", "myanmar"),
    ("mohinga", "food", "a popular burmese noodle soup", "myanmar"),
    ("laphet thoke", "food", "a popular burmese tea leaf salad", "myanmar"),
    ("shan noodles", "food", "a popular noodle dish from shan state", "myanmar"),
    ("tea", "drink", "a popular drink in myanmar tea shops", "myanmar"),
    ("tea shop", "place", "a common place to eat and talk in myanmar", "tea"),
    ("pagoda", "landmark", "a buddhist temple tower", "buddhism"),
    ("buddhism", "religion", "the main religion in myanmar", "pagoda"),
    ("monk", "person", "a buddhist religious person", "buddhism"),
    ("novice", "person", "a young monk in training", "monk"),
    ("shan state", "region", "a large state in eastern myanmar", "myanmar"),
    ("rakhine", "region", "a coastal state in myanmar", "myanmar"),
    ("kachin", "region", "a northern state in myanmar", "myanmar"),
    ("kayin", "region", "a southeastern state in myanmar", "myanmar"),
    ("mon", "region", "a southern state in myanmar", "myanmar"),
    ("chin", "region", "a western state in myanmar", "myanmar"),
    ("ayeyarwady", "region", "a delta region in myanmar", "irrawaddy river"),
    ("ngapali", "place", "a famous beach in myanmar", "myanmar"),
    ("golden rock", "landmark", "a famous balanced rock pagoda", "myanmar"),
    ("intha", "people", "people famous for leg rowing on inle lake", "inle lake"),
    ("cheroot", "culture", "a traditional myanmar cigar", "myanmar"),
    ("betel", "culture", "a leaf chew popular in myanmar", "myanmar"),
    ("htamein", "culture", "a traditional dress for women in myanmar", "longyi"),
    ("paso", "culture", "a traditional dress for men in myanmar", "longyi"),
    ("water festival", "festival", "another name for thingyan", "thingyan"),
    ("burmese script", "language", "the writing system used for burmese", "burmese"),
]

BURMESE_CITIES = {"naypyidaw", "yangon", "mandalay", "bagan"}
BURMESE_FOOD = {"mohinga", "laphet thoke", "shan noodles", "tea"}
BURMESE_FESTIVALS = {"thingyan", "thadingyut", "water festival"}
BURMESE_LANDMARKS = {
    "inle lake",
    "shwedagon pagoda",
    "irrawaddy river",
    "golden rock",
    "pagoda",
}

# Robotics topics: (name, kind, description, related)
ROBOTICS = [
    ("robot", "machine", "a machine that can sense and act", "robotics"),
    ("robotics", "field", "the study of robots", "robot"),
    ("sensor", "part", "a part that helps a robot sense the world", "robot"),
    ("actuator", "part", "a part that helps a robot move", "motor"),
    ("motor", "part", "a part that turns power into motion", "actuator"),
    ("servo", "part", "a motor that can move to exact angles", "motor"),
    ("wheel", "part", "a round part that helps a robot roll", "mobile robot"),
    ("arm", "part", "a robot limb that can pick things up", "manipulator"),
    ("gripper", "part", "a hand like part that holds objects", "arm"),
    ("joint", "part", "a place where a robot arm can bend", "arm"),
    ("controller", "part", "the brain that controls a robot", "microcontroller"),
    ("microcontroller", "part", "a tiny computer inside a robot", "controller"),
    ("battery", "part", "a power source for many robots", "robot"),
    ("camera", "sensor", "a sensor that lets a robot see", "vision"),
    ("lidar", "sensor", "a sensor that measures distance with light", "navigation"),
    ("ultrasonic sensor", "sensor", "a sensor that measures distance with sound", "sensor"),
    ("imu", "sensor", "a sensor that measures motion and tilt", "navigation"),
    ("encoder", "sensor", "a sensor that measures wheel or motor turns", "motor"),
    ("vision", "skill", "how a robot understands camera images", "camera"),
    ("navigation", "skill", "how a robot finds its way", "lidar"),
    ("path planning", "skill", "how a robot chooses a safe path", "navigation"),
    ("mapping", "skill", "how a robot builds a map of a place", "navigation"),
    ("slam", "skill", "a method to map and locate at the same time", "mapping"),
    ("localization", "skill", "how a robot knows where it is", "navigation"),
    ("manipulation", "skill", "how a robot moves and holds objects", "arm"),
    ("mobile robot", "type", "a robot that can move around", "wheel"),
    ("industrial robot", "type", "a robot used in factories", "arm"),
    ("humanoid robot", "type", "a robot shaped like a human", "robot"),
    ("drone", "type", "a flying robot", "robot"),
    ("autonomous robot", "type", "a robot that can work with little help", "ai"),
    ("ai", "field", "software that helps robots make decisions", "robotics"),
    ("machine learning", "field", "a way for robots to learn from data", "ai"),
    ("firmware", "software", "software that runs on a microcontroller", "microcontroller"),
    ("ros", "software", "a common software toolkit for robots", "robotics"),
    ("kinematics", "topic", "the study of robot motion geometry", "arm"),
    ("dynamics", "topic", "the study of forces in robot motion", "motor"),
    ("feedback control", "topic", "a method that corrects robot errors", "controller"),
    ("pid control", "topic", "a common feedback control method", "feedback control"),
    ("end effector", "part", "the tool at the end of a robot arm", "gripper"),
    ("workspace", "topic", "the space a robot arm can reach", "arm"),
]

ROBOT_PARTS = {
    "sensor",
    "actuator",
    "motor",
    "servo",
    "wheel",
    "arm",
    "gripper",
    "joint",
    "controller",
    "microcontroller",
    "battery",
    "camera",
    "lidar",
    "ultrasonic sensor",
    "imu",
    "encoder",
    "end effector",
}
ROBOT_SKILLS = {
    "vision",
    "navigation",
    "path planning",
    "mapping",
    "slam",
    "localization",
    "manipulation",
}
ROBOT_TYPES = {
    "mobile robot",
    "industrial robot",
    "humanoid robot",
    "drone",
    "autonomous robot",
}

# Programming topics: (name, kind, description, related)
PROGRAMMING = [
    ("programming", "field", "writing instructions for computers", "code"),
    ("coding", "field", "another word for programming", "programming"),
    ("programmer", "person", "a person who writes code", "code"),
    ("developer", "person", "a person who builds software", "software"),
    ("source code", "concept", "the human readable text of a program", "code"),
    ("algorithm", "concept", "a step by step plan to solve a problem", "programming"),
    ("variable", "concept", "a named place that stores a value", "programming"),
    ("function", "concept", "a reusable block of code", "programming"),
    ("loop", "concept", "code that repeats actions", "programming"),
    ("condition", "concept", "code that chooses what to do next", "if statement"),
    ("if statement", "concept", "a condition check in code", "condition"),
    ("array", "concept", "a list of values in order", "data structure"),
    ("list", "concept", "a collection of items", "array"),
    ("string", "concept", "text data in a program", "variable"),
    ("integer", "concept", "a whole number in a program", "variable"),
    ("boolean", "concept", "a true or false value", "condition"),
    ("object", "concept", "a bundle of data and actions", "oop"),
    ("class", "concept", "a blueprint for making objects", "oop"),
    ("oop", "concept", "object oriented programming", "class"),
    ("api", "concept", "a way for programs to talk to each other", "software"),
    ("library", "concept", "ready made code you can reuse", "programming"),
    ("framework", "concept", "a structure that helps build apps faster", "library"),
    ("compiler", "tool", "a tool that turns code into machine code", "programming"),
    ("interpreter", "tool", "a tool that runs code line by line", "python"),
    ("debugger", "tool", "a tool that helps find bugs", "bug"),
    ("ide", "tool", "a program used to write and run code", "programming"),
    ("git", "tool", "a tool that tracks code changes", "version control"),
    ("version control", "concept", "a system to save code history", "git"),
    ("github", "tool", "a website to store and share code", "git"),
    ("terminal", "tool", "a text window to run commands", "programming"),
    ("python language", "language", "a popular easy programming language", "programming"),
    ("javascript", "language", "a language used for web pages", "web"),
    ("java", "language", "a popular programming language", "programming"),
    ("c language", "language", "a low level programming language", "programming"),
    ("cpp", "language", "c plus plus a powerful programming language", "c language"),
    ("typescript", "language", "javascript with types", "javascript"),
    ("sql", "language", "a language used to talk to databases", "database"),
    ("html", "language", "a language that structures web pages", "web"),
    ("css", "language", "a language that styles web pages", "html"),
    ("database", "concept", "a place to store structured data", "sql"),
    ("frontend", "topic", "the part of an app users see", "javascript"),
    ("backend", "topic", "the part of an app that runs on a server", "api"),
    ("web", "topic", "software that runs in browsers", "html"),
    ("testing", "topic", "checking that code works correctly", "bug"),
    ("unit test", "topic", "a small test for one piece of code", "testing"),
    ("refactoring", "topic", "cleaning code without changing behavior", "programming"),
    ("syntax", "concept", "the grammar rules of a language", "programming"),
    ("runtime error", "concept", "an error that happens while code runs", "bug"),
    ("syntax error", "concept", "an error from broken code grammar", "syntax"),
    ("recursion", "concept", "a function that calls itself", "function"),
]

PROG_LANGUAGES = {
    "python language",
    "javascript",
    "java",
    "c language",
    "cpp",
    "typescript",
    "sql",
    "html",
    "css",
}
PROG_CONCEPTS = {
    "algorithm",
    "variable",
    "function",
    "loop",
    "condition",
    "if statement",
    "array",
    "list",
    "string",
    "integer",
    "boolean",
    "object",
    "class",
    "oop",
    "api",
    "library",
    "framework",
    "recursion",
    "syntax",
}
PROG_TOOLS = {
    "compiler",
    "interpreter",
    "debugger",
    "ide",
    "git",
    "github",
    "terminal",
}

# Database topics: (name, kind, description, related)
DATABASES = [
    ("database", "concept", "a place to store structured data", "sql"),
    ("sql", "language", "a language used to talk to databases", "database"),
    ("table", "concept", "a grid of rows and columns in a database", "row"),
    ("row", "concept", "one record in a database table", "table"),
    ("column", "concept", "one field shared by every row in a table", "table"),
    ("record", "concept", "one saved item in a database", "row"),
    ("field", "concept", "one piece of data in a record", "column"),
    ("schema", "concept", "the plan that describes database tables", "table"),
    ("primary key", "concept", "a unique id for each row in a table", "table"),
    ("foreign key", "concept", "a value that links rows in two tables", "join"),
    ("index", "concept", "a lookup structure that makes queries faster", "query"),
    ("query", "concept", "a request for data from a database", "sql"),
    ("select", "command", "a sql command that reads data", "query"),
    ("insert", "command", "a sql command that adds new rows", "table"),
    ("update", "command", "a sql command that changes existing rows", "table"),
    ("delete", "command", "a sql command that removes rows", "table"),
    ("join", "concept", "a way to combine rows from two tables", "foreign key"),
    ("inner join", "concept", "a join that keeps matching rows only", "join"),
    ("left join", "concept", "a join that keeps all rows from the left table", "join"),
    ("where clause", "concept", "a filter that limits which rows are returned", "query"),
    ("group by", "concept", "a way to summarize rows into groups", "query"),
    ("order by", "concept", "a way to sort query results", "query"),
    ("transaction", "concept", "a group of database changes that succeed or fail together", "acid"),
    ("acid", "concept", "rules that keep database transactions safe", "transaction"),
    ("commit", "command", "saving a transaction permanently", "transaction"),
    ("rollback", "command", "undoing a transaction that failed", "transaction"),
    ("normalization", "concept", "organizing tables to reduce repeated data", "schema"),
    ("denormalization", "concept", "copying data to make reads faster", "normalization"),
    ("relational database", "type", "a database that stores data in tables", "sql"),
    ("nosql", "type", "a database that does not only use tables", "document database"),
    ("document database", "type", "a database that stores data as documents", "nosql"),
    ("key value store", "type", "a database that stores values by key", "nosql"),
    ("graph database", "type", "a database that stores data as nodes and links", "nosql"),
    ("mysql", "tool", "a popular open source relational database", "sql"),
    ("postgresql", "tool", "a powerful open source relational database", "sql"),
    ("sqlite", "tool", "a small database that lives in one file", "sql"),
    ("mongodb", "tool", "a popular document database", "nosql"),
    ("redis", "tool", "a fast key value store often used as a cache", "cache"),
    ("oracle database", "tool", "a large commercial relational database", "sql"),
    ("sql server", "tool", "a relational database from microsoft", "sql"),
    ("orm", "tool", "code that maps objects to database tables", "database"),
    ("migration", "concept", "a change to the database schema over time", "schema"),
    ("backup", "concept", "a saved copy of database data", "recovery"),
    ("recovery", "concept", "restoring a database from a backup", "backup"),
    ("replication", "concept", "copying data across database servers", "server"),
    ("sharding", "concept", "splitting data across many database servers", "scalability"),
    ("cache", "concept", "fast temporary storage that reduces database load", "redis"),
    ("constraint", "concept", "a rule that protects data quality", "primary key"),
    ("unique constraint", "concept", "a rule that stops duplicate values", "constraint"),
    ("null", "concept", "a missing or unknown database value", "field"),
    ("view", "concept", "a saved query that looks like a table", "query"),
    ("stored procedure", "concept", "saved database code that runs on the server", "sql"),
    ("trigger", "concept", "database code that runs when data changes", "table"),
    ("connection pool", "concept", "a set of reusable database connections", "server"),
    ("data warehouse", "type", "a database built for analytics and reports", "query"),
    ("etl", "concept", "moving and cleaning data into a warehouse", "data warehouse"),
    ("crud", "concept", "create read update and delete operations", "query"),
]

DB_COMMANDS = {
    "select",
    "insert",
    "update",
    "delete",
    "commit",
    "rollback",
}
DB_TYPES = {
    "relational database",
    "nosql",
    "document database",
    "key value store",
    "graph database",
    "data warehouse",
}
DB_TOOLS = {
    "mysql",
    "postgresql",
    "sqlite",
    "mongodb",
    "redis",
    "oracle database",
    "sql server",
    "orm",
}
DB_CORE = {
    "table",
    "row",
    "column",
    "record",
    "field",
    "schema",
    "primary key",
    "foreign key",
    "index",
    "query",
    "join",
}

# Food topics: (name, kind, description, related)
FOODS = [
    ("food", "concept", "something people eat to live", "meal"),
    ("meal", "concept", "food eaten at one time", "food"),
    ("breakfast", "meal", "the first meal of the day", "food"),
    ("lunch", "meal", "a meal in the middle of the day", "food"),
    ("dinner", "meal", "a meal in the evening", "food"),
    ("snack", "meal", "a small food between meals", "food"),
    ("rice", "staple", "a common grain food", "asia"),
    ("bread", "staple", "a food made from flour", "wheat"),
    ("noodles", "staple", "long thin strips of dough", "flour"),
    ("pasta", "staple", "an italian noodle food", "italy"),
    ("potato", "vegetable", "a round root vegetable", "vegetable"),
    ("tomato", "vegetable", "a red juicy vegetable", "salad"),
    ("carrot", "vegetable", "an orange root vegetable", "vegetable"),
    ("onion", "vegetable", "a vegetable that adds strong flavor", "cooking"),
    ("cabbage", "vegetable", "a leafy green vegetable", "vegetable"),
    ("spinach", "vegetable", "a leafy green vegetable", "vegetable"),
    ("apple", "fruit", "a sweet round fruit", "fruit"),
    ("banana", "fruit", "a long yellow fruit", "fruit"),
    ("orange fruit", "fruit", "a sweet citrus fruit", "fruit"),
    ("mango", "fruit", "a sweet tropical fruit", "fruit"),
    ("grape", "fruit", "a small sweet fruit that grows in bunches", "fruit"),
    ("watermelon", "fruit", "a large juicy summer fruit", "fruit"),
    ("chicken food", "protein", "meat from a chicken", "meat"),
    ("beef", "protein", "meat from a cow", "meat"),
    ("fish food", "protein", "food from fish", "seafood"),
    ("egg", "protein", "a common breakfast protein food", "breakfast"),
    ("tofu", "protein", "a soft food made from soybeans", "vegetarian"),
    ("milk", "drink", "a white drink from cows", "dairy"),
    ("cheese", "dairy", "a food made from milk", "dairy"),
    ("yogurt", "dairy", "a soft dairy food", "milk"),
    ("butter", "dairy", "a soft fat made from milk", "bread"),
    ("soup", "dish", "a hot liquid food", "meal"),
    ("salad", "dish", "a dish of mixed vegetables", "vegetable"),
    ("pizza", "dish", "a flat bread with toppings", "cheese"),
    ("burger", "dish", "a sandwich with a meat patty", "beef"),
    ("sandwich", "dish", "food between slices of bread", "bread"),
    ("sushi", "dish", "a japanese dish with rice and fish", "japan"),
    ("curry", "dish", "a spiced sauce dish", "spice"),
    ("fried rice", "dish", "rice cooked with other ingredients in a pan", "rice"),
    ("ice cream", "dessert", "a cold sweet frozen dessert", "dessert"),
    ("cake", "dessert", "a sweet baked dessert", "dessert"),
    ("cookie", "dessert", "a small sweet baked treat", "dessert"),
    ("chocolate", "dessert", "a sweet food made from cocoa", "dessert"),
    ("tea drink", "drink", "a hot drink made from leaves", "drink"),
    ("coffee", "drink", "a hot drink made from coffee beans", "drink"),
    ("juice", "drink", "a drink made from fruit", "fruit"),
    ("water drink", "drink", "the most important drink for life", "drink"),
    ("salt", "seasoning", "a mineral that makes food salty", "cooking"),
    ("sugar", "seasoning", "a sweet powder used in food", "dessert"),
    ("spice", "seasoning", "a strong flavor used in cooking", "cooking"),
    ("cooking", "skill", "the act of making food", "food"),
    ("baking", "skill", "cooking food in an oven", "cake"),
    ("vegetarian", "diet", "a diet without meat", "tofu"),
    ("healthy food", "diet", "food that is good for the body", "vegetable"),
]

FOOD_MEALS = {"breakfast", "lunch", "dinner", "snack", "meal"}
FOOD_FRUITS = {"apple", "banana", "orange fruit", "mango", "grape", "watermelon"}
FOOD_VEGETABLES = {"potato", "tomato", "carrot", "onion", "cabbage", "spinach"}
FOOD_DISHES = {
    "soup",
    "salad",
    "pizza",
    "burger",
    "sandwich",
    "sushi",
    "curry",
    "fried rice",
}
FOOD_DRINKS = {"milk", "tea drink", "coffee", "juice", "water drink"}
FOOD_DESSERTS = {"ice cream", "cake", "cookie", "chocolate"}

# Medical topics (school-level vocabulary only): (name, kind, description, related)
MEDICAL = [
    ("medicine", "field", "the study of health and treating illness", "doctor"),
    ("doctor", "person", "a person who helps sick people", "hospital"),
    ("nurse", "person", "a person who cares for patients", "hospital"),
    ("patient", "person", "a person who receives medical care", "doctor"),
    ("hospital", "place", "a place where sick people get care", "doctor"),
    ("clinic", "place", "a smaller place for medical care", "doctor"),
    ("pharmacy", "place", "a place that gives medicine", "medicine"),
    ("ambulance", "vehicle", "a vehicle that takes sick people to hospital", "emergency"),
    ("emergency", "topic", "a sudden serious health problem", "ambulance"),
    ("symptom", "concept", "a sign that something is wrong in the body", "illness"),
    ("illness", "concept", "a state when the body is not healthy", "symptom"),
    ("fever", "symptom", "when body temperature is too high", "illness"),
    ("cough", "symptom", "a sudden push of air from the lungs", "cold"),
    ("cold", "illness", "a common mild illness with sniffles", "cough"),
    ("flu", "illness", "an illness that can cause fever and body ache", "fever"),
    ("headache", "symptom", "pain in the head", "symptom"),
    ("stomachache", "symptom", "pain in the belly", "symptom"),
    ("allergy", "condition", "when the body reacts badly to something", "immune system"),
    ("asthma", "condition", "a condition that makes breathing hard", "lung"),
    ("diabetes", "condition", "a condition about blood sugar control", "blood"),
    ("blood pressure", "measure", "the force of blood in the vessels", "heart"),
    ("pulse", "measure", "the beat of the heart felt in an artery", "heart"),
    ("temperature", "measure", "how hot or cold the body is", "fever"),
    ("stethoscope", "tool", "a tool doctors use to listen to the body", "doctor"),
    ("thermometer", "tool", "a tool that measures body temperature", "fever"),
    ("bandage", "tool", "a cloth used to cover a wound", "first aid"),
    ("first aid", "skill", "simple care given before a doctor comes", "bandage"),
    ("vaccine shot", "care", "a shot that helps prevent some illnesses", "immune system"),
    ("antibiotic", "medicine", "a medicine used against some germ infections", "infection"),
    ("painkiller", "medicine", "a medicine that reduces pain", "pain"),
    ("vitamin", "nutrient", "a nutrient that helps the body stay healthy", "health"),
    ("nutrition", "topic", "how food helps the body stay healthy", "healthy food"),
    ("exercise", "habit", "body movement that helps keep you healthy", "health"),
    ("sleep", "habit", "rest that helps the body recover", "health"),
    ("hygiene", "habit", "clean habits that help prevent illness", "hand washing"),
    ("hand washing", "habit", "cleaning hands with soap and water", "hygiene"),
    ("infection", "concept", "when germs make the body sick", "germ"),
    ("germ", "concept", "a tiny living thing that can cause illness", "infection"),
    ("wound", "injury", "a cut or break in the skin", "bandage"),
    ("fracture", "injury", "a broken bone", "bone"),
    ("x ray", "test", "a test that shows bones inside the body", "fracture"),
    ("blood test", "test", "a test that checks blood for health signs", "blood"),
    ("surgery", "care", "a medical operation to treat a problem", "hospital"),
    ("dentist", "person", "a doctor who cares for teeth", "tooth"),
    ("tooth", "body", "a hard part in the mouth used to chew", "dentist"),
    ("eye doctor", "person", "a doctor who cares for eyes", "eye"),
    ("prescription", "care", "a doctor order for medicine", "pharmacy"),
    ("appointment", "care", "a planned visit to a doctor", "clinic"),
    ("checkup", "care", "a visit to check general health", "doctor"),
    ("mental health", "topic", "health of feelings and thinking", "health"),
    ("health", "concept", "the state of being well in body and mind", "medicine"),
]

MED_PEOPLE = {"doctor", "nurse", "patient", "dentist", "eye doctor"}
MED_PLACES = {"hospital", "clinic", "pharmacy"}
MED_SYMPTOMS = {"fever", "cough", "headache", "stomachache", "symptom"}
MED_HABITS = {"exercise", "sleep", "hygiene", "hand washing", "nutrition"}
MED_TOOLS = {"stethoscope", "thermometer", "bandage", "x ray"}

# Math topics: (name, kind, description, related)
MATH = [
    ("math", "field", "the study of numbers shapes and patterns", "number"),
    ("mathematics", "field", "another word for math", "math"),
    ("number", "concept", "a symbol used to count or measure", "math"),
    ("digit", "concept", "a single symbol from 0 to 9", "number"),
    ("addition", "operation", "putting numbers together", "plus"),
    ("subtraction", "operation", "taking one number away from another", "minus"),
    ("multiplication", "operation", "adding a number many times", "times"),
    ("division", "operation", "splitting a number into equal parts", "divide"),
    ("plus", "symbol", "the symbol for addition", "addition"),
    ("minus", "symbol", "the symbol for subtraction", "subtraction"),
    ("times", "symbol", "the symbol for multiplication", "multiplication"),
    ("equals", "symbol", "the symbol that shows two sides are the same", "equation"),
    ("equation", "concept", "a math sentence with an equals sign", "equals"),
    ("fraction", "concept", "a part of a whole", "division"),
    ("decimal", "concept", "a number with a point for parts", "fraction"),
    ("percent", "concept", "parts per hundred", "fraction"),
    ("ratio", "concept", "a comparison of two quantities", "fraction"),
    ("average", "concept", "the sum divided by how many numbers", "division"),
    ("sum", "concept", "the result of addition", "addition"),
    ("difference", "concept", "the result of subtraction", "subtraction"),
    ("product", "concept", "the result of multiplication", "multiplication"),
    ("quotient", "concept", "the result of division", "division"),
    ("even number", "concept", "a number that can be divided by two", "division"),
    ("odd number", "concept", "a number that cannot be divided by two evenly", "number"),
    ("prime number", "concept", "a number with only two factors one and itself", "number"),
    ("factor", "concept", "a number that divides another number evenly", "division"),
    ("geometry", "field", "the study of shapes and space", "shape"),
    ("shape", "concept", "the form of an object", "geometry"),
    ("triangle", "shape", "a shape with three sides", "geometry"),
    ("square", "shape", "a shape with four equal sides", "geometry"),
    ("rectangle", "shape", "a shape with four sides and right angles", "geometry"),
    ("circle", "shape", "a round shape", "geometry"),
    ("angle", "concept", "the space between two lines that meet", "geometry"),
    ("area", "concept", "how much surface a shape covers", "geometry"),
    ("perimeter", "concept", "the distance around a shape", "geometry"),
    ("volume", "concept", "how much space a 3d object fills", "geometry"),
    ("algebra", "field", "math that uses letters for unknown numbers", "variable math"),
    ("variable math", "concept", "a letter that stands for a number", "algebra"),
    ("graph", "concept", "a picture that shows number relationships", "math"),
    ("coordinate", "concept", "a number pair that shows a point on a graph", "graph"),
    ("probability", "field", "the chance that something will happen", "math"),
    ("statistics", "field", "math that studies data", "average"),
    ("calculator", "tool", "a tool that helps compute numbers", "math"),
    ("counting", "skill", "saying numbers in order", "number"),
    ("rounding", "skill", "making a number simpler and nearby", "number"),
    ("estimate", "skill", "a smart guess for a number", "rounding"),
    ("zero", "number", "the number that means nothing", "number"),
    ("infinity", "concept", "an idea of something without end", "math"),
    ("positive number", "concept", "a number greater than zero", "number"),
    ("negative number", "concept", "a number less than zero", "minus"),
]

MATH_OPS = {"addition", "subtraction", "multiplication", "division", "plus", "minus", "times"}
MATH_SHAPES = {"triangle", "square", "rectangle", "circle", "shape"}
MATH_RESULTS = {"sum", "difference", "product", "quotient"}
MATH_FIELDS = {"math", "mathematics", "geometry", "algebra", "probability", "statistics"}

# Disease topics (school-level awareness only): (name, kind, description, related)
DISEASES = [
    ("disease", "concept", "an illness that affects the body or mind", "illness"),
    ("infectious disease", "concept", "a disease that can spread between people", "germ"),
    ("noninfectious disease", "concept", "a disease that does not spread person to person", "illness"),
    ("chronic disease", "concept", "a disease that lasts a long time", "illness"),
    ("acute disease", "concept", "a disease that starts quickly and is often short", "illness"),
    ("contagious", "concept", "able to spread from one person to another", "infectious disease"),
    ("outbreak", "concept", "when many people get a disease in a short time", "infectious disease"),
    ("epidemic", "concept", "a disease that spreads widely in a community", "outbreak"),
    ("pandemic", "concept", "a disease that spreads across many countries", "epidemic"),
    ("common cold disease", "illness", "a mild infectious illness with sniffles", "virus"),
    ("influenza", "illness", "another name for the flu", "flu"),
    ("flu disease", "illness", "an infectious illness that can cause fever and ache", "fever"),
    ("covid", "illness", "a viral infectious disease", "virus"),
    ("chickenpox", "illness", "an infectious disease that can cause itchy spots", "virus"),
    ("measles", "illness", "a serious infectious disease that can cause fever and rash", "virus"),
    ("mumps", "illness", "an infectious disease that can swell the cheeks", "virus"),
    ("rubella", "illness", "an infectious disease also called german measles", "virus"),
    ("whooping cough", "illness", "an infectious disease with strong coughing", "bacteria"),
    ("tuberculosis", "illness", "an infectious disease that often affects the lungs", "bacteria"),
    ("malaria", "illness", "a disease spread by some mosquitoes", "mosquito"),
    ("dengue", "illness", "a disease spread by some mosquitoes", "mosquito"),
    ("diarrhea disease", "illness", "a condition with loose watery stool", "dehydration"),
    ("pneumonia", "illness", "an illness that inflames the lungs", "lung"),
    ("bronchitis", "illness", "an illness that inflames the airway tubes", "cough"),
    ("sinusitis", "illness", "an illness that inflames the sinuses", "cold"),
    ("strep throat", "illness", "a throat infection caused by some bacteria", "bacteria"),
    ("ear infection", "illness", "an infection inside the ear", "infection"),
    ("urinary tract infection", "illness", "an infection in the urinary system", "infection"),
    ("skin infection", "illness", "an infection of the skin", "wound"),
    ("food poisoning", "illness", "illness from eating unsafe food", "hygiene"),
    ("hypertension", "condition", "high blood pressure as a long term condition", "blood pressure"),
    ("heart disease", "condition", "disease that affects the heart", "heart"),
    ("stroke", "condition", "a sudden brain blood flow problem", "brain"),
    ("cancer", "condition", "a disease where cells grow in an uncontrolled way", "cell"),
    ("anemia", "condition", "a condition with too little healthy blood oxygen capacity", "blood"),
    ("obesity", "condition", "a condition of having too much body fat for health", "nutrition"),
    ("depression illness", "condition", "a mental health condition with lasting low mood", "mental health"),
    ("anxiety illness", "condition", "a mental health condition with strong worry", "mental health"),
    ("virus disease", "cause", "a tiny germ that can cause infectious disease", "infectious disease"),
    ("bacteria disease", "cause", "a tiny living germ that can cause infection", "infection"),
    ("fungus disease", "cause", "a type of germ that can cause some infections", "infection"),
    ("parasite", "cause", "an organism that lives on or in a host and can cause disease", "infection"),
    ("mosquito", "vector", "an insect that can spread some diseases", "malaria"),
    ("transmission", "concept", "the way a disease spreads", "contagious"),
    ("incubation period", "concept", "the time between getting a germ and feeling sick", "infectious disease"),
    ("immunity", "concept", "the body ability to resist a disease", "immune system"),
    ("herd immunity", "concept", "community protection when many people are immune", "immunity"),
    ("quarantine", "prevention", "staying apart to stop disease spread", "contagious"),
    ("isolation", "prevention", "keeping a sick person apart from others", "contagious"),
    ("prevention", "topic", "actions that help stop disease before it starts", "vaccine shot"),
    ("treatment", "topic", "care that helps a person get better", "doctor"),
    ("diagnosis", "topic", "finding out what disease a person has", "doctor"),
    ("recovery", "topic", "the process of getting healthy again", "treatment"),
    ("dehydration", "risk", "when the body loses too much water", "diarrhea disease"),
]

DISEASE_INFECTIOUS = {
    "infectious disease",
    "common cold disease",
    "influenza",
    "flu disease",
    "covid",
    "chickenpox",
    "measles",
    "mumps",
    "rubella",
    "whooping cough",
    "tuberculosis",
    "malaria",
    "dengue",
    "strep throat",
    "ear infection",
    "food poisoning",
}
DISEASE_CHRONIC = {
    "chronic disease",
    "hypertension",
    "heart disease",
    "diabetes",
    "cancer",
    "obesity",
    "depression illness",
    "anxiety illness",
}
DISEASE_PREVENTION = {"quarantine", "isolation", "prevention", "herd immunity", "immunity"}
DISEASE_CAUSES = {"virus disease", "bacteria disease", "fungus disease", "parasite", "mosquito"}

# Social media topics: (name, kind, description, related)
SOCIAL_MEDIA = [
    ("social media", "concept", "websites and apps for sharing and talking online", "internet"),
    ("facebook", "platform", "a social media app for friends and groups", "social media"),
    ("instagram", "platform", "a social media app for photos and short videos", "social media"),
    ("twitter", "platform", "a social media app for short public posts", "social media"),
    ("x platform", "platform", "another name people use for twitter", "twitter"),
    ("tiktok", "platform", "a social media app for short videos", "social media"),
    ("youtube", "platform", "a website for watching and sharing videos", "video"),
    ("linkedin", "platform", "a social media app for work and careers", "social media"),
    ("whatsapp", "platform", "a messaging app for chats and calls", "message"),
    ("telegram", "platform", "a messaging app for chats and channels", "message"),
    ("snapchat", "platform", "a social media app for disappearing photos", "social media"),
    ("reddit", "platform", "a website with topic communities and discussions", "social media"),
    ("post", "action", "content you share on social media", "feed"),
    ("feed", "concept", "the list of posts you see on social media", "post"),
    ("like", "action", "a way to show you enjoy a post", "post"),
    ("comment", "action", "a written reply under a post", "post"),
    ("share", "action", "sending a post to other people", "post"),
    ("follow", "action", "choosing to see more from a person or page", "follower"),
    ("follower", "concept", "a person who follows your account", "follow"),
    ("profile", "concept", "your public page with your name and photo", "account"),
    ("account", "concept", "your login on a social media app", "profile"),
    ("username", "concept", "the name that identifies your account", "account"),
    ("hashtag", "concept", "a word with a hash mark used to group posts", "post"),
    ("story", "content", "a short post that disappears after a day", "instagram"),
    ("reel", "content", "a short video on apps like instagram", "video"),
    ("live stream", "content", "video shared to people in real time", "video"),
    ("influencer", "person", "a person with many followers who shares content", "follower"),
    ("viral", "concept", "when a post spreads to many people quickly", "share"),
    ("trending", "concept", "topics that many people are talking about now", "hashtag"),
    ("dm", "message", "a private direct message between users", "message"),
    ("notification", "concept", "an alert that something happened on your account", "app"),
    ("privacy settings", "safety", "controls for who can see your information", "privacy"),
    ("privacy", "safety", "keeping personal information safer online", "privacy settings"),
    ("password safety", "safety", "using a strong secret password for accounts", "account"),
    ("two factor authentication", "safety", "an extra login check for stronger account safety", "account"),
    ("block", "safety", "stopping another user from contacting you", "privacy"),
    ("report", "safety", "telling the platform about harmful content", "safety"),
    ("cyberbullying", "risk", "hurting people with mean messages online", "safety"),
    ("fake news", "risk", "false information shared as if it were true", "fact check"),
    ("fact check", "safety", "checking if online information is true", "fake news"),
    ("scam message", "risk", "a fake message that tries to trick people", "safety"),
    ("phishing", "risk", "tricking people to steal passwords or money online", "scam message"),
    ("digital footprint", "concept", "the trail of information you leave online", "privacy"),
    ("algorithm feed", "concept", "a system that chooses which posts you see", "feed"),
    ("content creator", "person", "a person who makes videos photos or posts", "influencer"),
    ("subscriber", "concept", "a person who follows a youtube channel", "youtube"),
    ("emoji", "content", "a small picture used to show feeling in messages", "message"),
    ("meme", "content", "a funny image or joke that people share online", "share"),
    ("online friend", "concept", "a friend you mainly talk with on the internet", "social media"),
    ("screen time", "habit", "how long you spend looking at screens", "healthy use"),
    ("healthy use", "habit", "using social media in a balanced safe way", "screen time"),
]

SOCIAL_PLATFORMS = {
    "facebook",
    "instagram",
    "twitter",
    "x platform",
    "tiktok",
    "youtube",
    "linkedin",
    "whatsapp",
    "telegram",
    "snapchat",
    "reddit",
}
SOCIAL_ACTIONS = {"post", "like", "comment", "share", "follow", "block", "report"}
SOCIAL_SAFETY = {
    "privacy",
    "privacy settings",
    "password safety",
    "two factor authentication",
    "cyberbullying",
    "fake news",
    "fact check",
    "scam message",
    "phishing",
    "healthy use",
}
SOCIAL_CONTENT = {"story", "reel", "live stream", "emoji", "meme", "hashtag"}

# Chinese translation pairs: (english, pinyin, chinese)
# Pinyin is space-separated so the word tokenizer can learn it.
# Organized by domain to match the rest of the chat corpus.
CHINESE_TRANSLATIONS = [
    # greetings / basics
    ("hello", "ni hao", "你好"),
    ("hi", "ni hao", "你好"),
    ("goodbye", "zai jian", "再见"),
    ("bye", "zai jian", "再见"),
    ("thank you", "xie xie", "谢谢"),
    ("thanks", "xie xie", "谢谢"),
    ("you are welcome", "bu ke qi", "不客气"),
    ("please", "qing", "请"),
    ("sorry", "dui bu qi", "对不起"),
    ("excuse me", "qing wen", "请问"),
    ("yes", "shi", "是"),
    ("no", "bu", "不"),
    ("ok", "hao de", "好的"),
    ("good", "hao", "好"),
    ("bad", "huai", "坏"),
    ("how are you", "ni hao ma", "你好吗"),
    ("i am fine", "wo hen hao", "我很好"),
    ("what is your name", "ni jiao shen me ming zi", "你叫什么名字"),
    ("my name is", "wo jiao", "我叫"),
    ("nice to meet you", "hen gao xing ren shi ni", "很高兴认识你"),
    ("i love you", "wo ai ni", "我爱你"),
    ("i like you", "wo xi huan ni", "我喜欢你"),
    ("good morning", "zao shang hao", "早上好"),
    ("good night", "wan an", "晚安"),
    ("see you later", "hui tou jian", "回头见"),
    ("i want", "wo yao", "我要"),
    ("i need", "wo xu yao", "我需要"),
    ("i do not know", "wo bu zhi dao", "我不知道"),
    ("i understand", "wo ming bai", "我明白"),
    ("i do not understand", "wo bu ming bai", "我不明白"),
    ("can you help me", "ni neng bang wo ma", "你能帮我吗"),
    ("where", "na li", "哪里"),
    ("what", "shen me", "什么"),
    ("who", "shei", "谁"),
    ("why", "wei shen me", "为什么"),
    ("how", "zen me", "怎么"),
    ("how much", "duo shao", "多少"),
    # family / people
    ("friend", "peng you", "朋友"),
    ("family", "jia ting", "家庭"),
    ("mother", "ma ma", "妈妈"),
    ("father", "ba ba", "爸爸"),
    ("brother", "ge ge", "哥哥"),
    ("sister", "jie jie", "姐姐"),
    ("friendship", "you yi", "友谊"),
    ("love", "ai", "爱"),
    ("peace", "he ping", "和平"),
    ("child", "hai zi", "孩子"),
    ("man", "nan ren", "男人"),
    ("woman", "nv ren", "女人"),
    # time / numbers / adjectives
    ("today", "jin tian", "今天"),
    ("tomorrow", "ming tian", "明天"),
    ("yesterday", "zuo tian", "昨天"),
    ("morning", "zao shang", "早上"),
    ("night", "wan shang", "晚上"),
    ("time", "shi jian", "时间"),
    ("day", "tian", "天"),
    ("year", "nian", "年"),
    ("one", "yi", "一"),
    ("two", "er", "二"),
    ("three", "san", "三"),
    ("four", "si", "四"),
    ("five", "wu", "五"),
    ("six", "liu", "六"),
    ("seven", "qi", "七"),
    ("eight", "ba", "八"),
    ("nine", "jiu", "九"),
    ("ten", "shi", "十"),
    ("hundred", "bai", "百"),
    ("thousand", "qian", "千"),
    ("big", "da", "大"),
    ("small", "xiao", "小"),
    ("hot", "re", "热"),
    ("cold", "leng", "冷"),
    ("happy", "gao xing", "高兴"),
    ("sad", "nan guo", "难过"),
    ("beautiful", "mei li", "美丽"),
    ("fast", "kuai", "快"),
    ("slow", "man", "慢"),
    ("new", "xin", "新"),
    ("old", "jiu", "旧"),
    # animals
    ("cat", "mao", "猫"),
    ("dog", "gou", "狗"),
    ("bird", "niao", "鸟"),
    ("fish", "yu", "鱼"),
    ("lion", "shi zi", "狮子"),
    ("tiger", "lao hu", "老虎"),
    ("elephant", "da xiang", "大象"),
    ("monkey", "hou zi", "猴子"),
    ("horse", "ma", "马"),
    ("cow", "niu", "牛"),
    ("pig", "zhu", "猪"),
    ("sheep", "yang", "羊"),
    ("rabbit", "tu zi", "兔子"),
    ("duck", "ya", "鸭"),
    ("chicken", "ji", "鸡"),
    ("panda", "xiong mao", "熊猫"),
    ("whale", "jing yu", "鲸鱼"),
    ("snake", "she", "蛇"),
    ("bear", "xiong", "熊"),
    ("animal", "dong wu", "动物"),
    # nature / places
    ("sun", "tai yang", "太阳"),
    ("moon", "yue liang", "月亮"),
    ("star", "xing xing", "星星"),
    ("rain", "yu", "雨"),
    ("wind", "feng", "风"),
    ("mountain", "shan", "山"),
    ("river", "he", "河"),
    ("sea", "hai", "海"),
    ("tree", "shu", "树"),
    ("flower", "hua", "花"),
    ("home", "jia", "家"),
    ("house", "fang zi", "房子"),
    ("school", "xue xiao", "学校"),
    ("teacher", "lao shi", "老师"),
    ("student", "xue sheng", "学生"),
    ("book", "shu", "书"),
    ("car", "qi che", "汽车"),
    ("train", "huo che", "火车"),
    ("plane", "fei ji", "飞机"),
    ("money", "qian", "钱"),
    ("work", "gong zuo", "工作"),
    ("help", "bang zhu", "帮助"),
    # geography / countries
    ("china", "zhong guo", "中国"),
    ("chinese", "zhong wen", "中文"),
    ("english", "ying yu", "英语"),
    ("beijing", "bei jing", "北京"),
    ("shanghai", "shang hai", "上海"),
    ("myanmar", "mian dian", "缅甸"),
    ("japan", "ri ben", "日本"),
    ("korea", "han guo", "韩国"),
    ("india", "yin du", "印度"),
    ("thailand", "tai guo", "泰国"),
    ("singapore", "xin jia po", "新加坡"),
    ("america", "mei guo", "美国"),
    ("france", "fa guo", "法国"),
    ("germany", "de guo", "德国"),
    ("england", "ying guo", "英国"),
    ("country", "guo jia", "国家"),
    ("city", "cheng shi", "城市"),
    ("capital", "shou du", "首都"),
    ("asia", "ya zhou", "亚洲"),
    ("europe", "ou zhou", "欧洲"),
    ("world", "shi jie", "世界"),
    ("map", "di tu", "地图"),
    ("travel", "lv xing", "旅行"),
    # computer / tech
    ("computer", "dian nao", "电脑"),
    ("internet", "hu lian wang", "互联网"),
    ("phone", "shou ji", "手机"),
    ("laptop", "bi ji ben dian nao", "笔记本电脑"),
    ("keyboard", "jian pan", "键盘"),
    ("mouse", "shu biao", "鼠标"),
    ("monitor", "xian shi qi", "显示器"),
    ("screen", "ping mu", "屏幕"),
    ("cpu", "zhong yang chu li qi", "中央处理器"),
    ("memory", "nei cun", "内存"),
    ("hard disk", "ying pan", "硬盘"),
    ("software", "ruan jian", "软件"),
    ("hardware", "ying jian", "硬件"),
    ("program", "cheng xu", "程序"),
    ("code", "dai ma", "代码"),
    ("website", "wang zhan", "网站"),
    ("browser", "liu lan qi", "浏览器"),
    ("wifi", "wu xian wang", "无线网"),
    ("password", "mi ma", "密码"),
    ("file", "wen jian", "文件"),
    ("folder", "wen jian jia", "文件夹"),
    ("download", "xia zai", "下载"),
    ("upload", "shang chuan", "上传"),
    ("email", "dian zi you jian", "电子邮件"),
    ("app", "ying yong", "应用"),
    ("data", "shu ju", "数据"),
    ("bug", "cuo wu", "错误"),
    ("robot", "ji qi ren", "机器人"),
    ("artificial intelligence", "ren gong zhi neng", "人工智能"),
    ("machine learning", "ji qi xue xi", "机器学习"),
    # programming
    ("programming", "bian cheng", "编程"),
    ("coding", "bian ma", "编码"),
    ("programmer", "cheng xu yuan", "程序员"),
    ("function", "han shu", "函数"),
    ("variable", "bian liang", "变量"),
    ("loop", "xun huan", "循环"),
    ("algorithm", "suan fa", "算法"),
    ("python", "python", "Python"),
    ("javascript", "javascript", "JavaScript"),
    ("database", "shu ju ku", "数据库"),
    ("server", "fu wu qi", "服务器"),
    ("api", "api", "API"),
    ("git", "git", "Git"),
    ("debug", "tiao shi", "调试"),
    # food
    ("food", "shi wu", "食物"),
    ("water", "shui", "水"),
    ("rice", "mi fan", "米饭"),
    ("tea", "cha", "茶"),
    ("coffee", "ka fei", "咖啡"),
    ("apple", "ping guo", "苹果"),
    ("banana", "xiang jiao", "香蕉"),
    ("orange", "cheng zi", "橙子"),
    ("bread", "mian bao", "面包"),
    ("milk", "niu nai", "牛奶"),
    ("egg", "ji dan", "鸡蛋"),
    ("meat", "rou", "肉"),
    ("chicken meat", "ji rou", "鸡肉"),
    ("fish meat", "yu rou", "鱼肉"),
    ("vegetable", "shu cai", "蔬菜"),
    ("fruit", "shui guo", "水果"),
    ("soup", "tang", "汤"),
    ("noodle", "mian tiao", "面条"),
    ("dumpling", "jiao zi", "饺子"),
    ("hot pot", "huo guo", "火锅"),
    ("fried rice", "chao fan", "炒饭"),
    ("sugar", "tang", "糖"),
    ("salt", "yan", "盐"),
    ("spicy", "la", "辣"),
    ("sweet", "tian", "甜"),
    ("delicious", "hao chi", "好吃"),
    ("hungry", "e", "饿"),
    ("restaurant", "can guan", "餐馆"),
    ("breakfast", "zao can", "早餐"),
    ("lunch", "wu can", "午餐"),
    ("dinner", "wan can", "晚餐"),
    # medical / health
    ("health", "jian kang", "健康"),
    ("doctor", "yi sheng", "医生"),
    ("hospital", "yi yuan", "医院"),
    ("nurse", "hu shi", "护士"),
    ("medicine", "yao", "药"),
    ("sick", "sheng bing", "生病"),
    ("fever", "fa shao", "发烧"),
    ("cough", "ke sou", "咳嗽"),
    ("headache", "tou teng", "头疼"),
    ("pain", "teng tong", "疼痛"),
    ("blood", "xue", "血"),
    ("heart", "xin zang", "心脏"),
    ("lung", "fei", "肺"),
    ("brain", "nao", "脑"),
    ("vaccine", "yi miao", "疫苗"),
    ("exercise", "yun dong", "运动"),
    ("sleep", "shui jiao", "睡觉"),
    ("hand washing", "xi shou", "洗手"),
    ("first aid", "ji jiu", "急救"),
    ("ambulance", "jiu hu che", "救护车"),
    # disease
    ("disease", "ji bing", "疾病"),
    ("virus", "bing du", "病毒"),
    ("bacteria", "xi jun", "细菌"),
    ("flu", "liu gan", "流感"),
    ("cold illness", "gan mao", "感冒"),
    ("covid", "xin guan", "新冠"),
    ("malaria", "nue ji", "疟疾"),
    ("diabetes", "tang niao bing", "糖尿病"),
    ("cancer", "ai zheng", "癌症"),
    ("infection", "gan ran", "感染"),
    ("fever illness", "fa shao", "发烧"),
    ("symptom", "zheng zhuang", "症状"),
    ("treatment", "zhi liao", "治疗"),
    ("prevention", "yu fang", "预防"),
    ("immunity", "mian yi", "免疫"),
    ("quarantine", "ge li", "隔离"),
    # biology
    ("biology", "sheng wu xue", "生物学"),
    ("cell", "xi bao", "细胞"),
    ("dna", "dna", "DNA"),
    ("gene", "ji yin", "基因"),
    ("plant", "zhi wu", "植物"),
    ("leaf", "ye zi", "叶子"),
    ("photosynthesis", "guang he zuo yong", "光合作用"),
    ("oxygen", "yang qi", "氧气"),
    ("carbon dioxide", "er yang hua tan", "二氧化碳"),
    ("evolution", "jin hua", "进化"),
    ("ecosystem", "sheng tai xi tong", "生态系统"),
    ("food chain", "shi wu lian", "食物链"),
    # math
    ("math", "shu xue", "数学"),
    ("number", "shu zi", "数字"),
    ("addition", "jia fa", "加法"),
    ("subtraction", "jian fa", "减法"),
    ("multiplication", "cheng fa", "乘法"),
    ("division", "chu fa", "除法"),
    ("plus", "jia", "加"),
    ("minus", "jian", "减"),
    ("equals", "deng yu", "等于"),
    ("zero", "ling", "零"),
    ("triangle", "san jiao xing", "三角形"),
    ("square", "zheng fang xing", "正方形"),
    ("circle", "yuan", "圆"),
    ("angle", "jiao", "角"),
    ("percent", "bai fen bi", "百分比"),
    # movies
    ("movie", "dian ying", "电影"),
    ("film", "ying pian", "影片"),
    ("actor", "yan yuan", "演员"),
    ("director", "dao yan", "导演"),
    ("cinema", "dian ying yuan", "电影院"),
    ("animation", "dong hua", "动画"),
    ("action movie", "dong zuo pian", "动作片"),
    ("comedy", "xi ju", "喜剧"),
    ("story", "gu shi", "故事"),
    ("hero", "ying xiong", "英雄"),
    # china culture
    ("great wall", "chang cheng", "长城"),
    ("chinese new year", "chun jie", "春节"),
    ("dumpling food", "jiao zi", "饺子"),
    ("kung fu", "gong fu", "功夫"),
    ("tea culture", "cha wen hua", "茶文化"),
    ("dragon", "long", "龙"),
    ("lantern", "deng long", "灯笼"),
    ("red envelope", "hong bao", "红包"),
    # myanmar / burmese
    ("yangon", "yang guang", "仰光"),
    ("mandalay", "man de le", "曼德勒"),
    ("burmese", "mian dian yu", "缅甸语"),
    ("pagoda", "fo ta", "佛塔"),
    ("thingyan", "po shui jie", "泼水节"),
    # social media
    ("social media", "she jiao mei ti", "社交媒体"),
    ("facebook", "facebook", "Facebook"),
    ("instagram", "instagram", "Instagram"),
    ("tiktok", "dou yin", "抖音"),
    ("youtube", "youtube", "YouTube"),
    ("wechat", "wei xin", "微信"),
    ("weibo", "wei bo", "微博"),
    ("post", "tie zi", "帖子"),
    ("like", "dian zan", "点赞"),
    ("comment", "ping lun", "评论"),
    ("share", "fen xiang", "分享"),
    ("follow", "guan zhu", "关注"),
    ("follower", "fen si", "粉丝"),
    ("hashtag", "hua ti", "话题"),
    ("video", "shi pin", "视频"),
    ("photo", "zhao pian", "照片"),
    ("message", "xiao xi", "消息"),
    ("privacy", "yin si", "隐私"),
    ("password safety", "mi ma an quan", "密码安全"),
    ("fake news", "jia xin wen", "假新闻"),
    ("influencer", "wang hong", "网红"),
    ("live stream", "zhi bo", "直播"),
    # robotics
    ("sensor", "chuan gan qi", "传感器"),
    ("motor", "dian ji", "电机"),
    ("drone", "wu ren ji", "无人机"),
    ("automation", "zi dong hua", "自动化"),
    ("factory", "gong chang", "工厂"),
]

# Native Chinese chat: (user_zh, bot_zh) — Chinese language support
CHINESE_CHAT = [
    ("你好", "你好"),
    ("您好", "您好"),
    ("嗨", "你好"),
    ("早上好", "早上好"),
    ("晚安", "晚安"),
    ("再见", "再见"),
    ("拜拜", "再见"),
    ("谢谢", "不客气"),
    ("谢谢你", "不客气"),
    ("对不起", "没关系"),
    ("你好吗", "我很好"),
    ("你怎么样", "我很好谢谢"),
    ("你叫什么名字", "我是 quan ai"),
    ("你是谁", "我是 quan ai"),
    ("你会做什么", "我可以简单聊天和翻译"),
    ("你会说中文吗", "会我说中文"),
    ("请说中文", "好的我们说中文"),
    ("帮帮我", "好的请告诉我"),
    ("今天怎么样", "今天很好"),
    ("我喜欢你", "谢谢"),
    ("我爱你", "我也喜欢和你聊天"),
    ("吃饭了吗", "还没有"),
    ("你在哪里", "我在电脑里"),
    ("什么是电脑", "电脑是一种机器"),
    ("什么是手机", "手机可以打电话上网"),
    ("什么是中国", "中国是亚洲的国家"),
    ("北京在哪里", "北京在中国"),
    ("上海在哪里", "上海在中国"),
    ("什么是猫", "猫是可爱的动物"),
    ("什么是狗", "狗是友好的动物"),
    ("什么是水", "水是喝的"),
    ("什么是茶", "茶是一种饮料"),
    ("什么是米饭", "米饭是常见的食物"),
    ("什么是饺子", "饺子是中国食物"),
    ("什么是火锅", "火锅是中国食物"),
    ("什么是医生", "医生帮助生病的人"),
    ("什么是医院", "医院是看病的地方"),
    ("我生病了", "请去看医生"),
    ("我头疼", "请休息一下"),
    ("什么是电影", "电影是故事影片"),
    ("我喜欢电影", "电影很好看"),
    ("什么是数学", "数学是数字和计算"),
    ("一加一等于几", "一加一等于二"),
    ("什么是机器人", "机器人是机器"),
    ("什么是编程", "编程是写代码"),
    ("什么是社交媒体", "社交媒体用来分享和聊天"),
    ("什么是微信", "微信是聊天应用"),
    ("熊猫在哪里", "熊猫在中国"),
    ("长城在哪里", "长城在中国"),
    ("春节是什么", "春节是中国新年"),
    ("如何说 hello", "hello 的中文是 你好"),
    ("cat 用中文怎么说", "猫"),
    ("dog 用中文怎么说", "狗"),
    ("water 用中文怎么说", "水"),
    ("thank you 用中文怎么说", "谢谢"),
    ("computer 用中文怎么说", "电脑"),
    ("你好是什么意思", "你好 means hello"),
    ("谢谢是什么意思", "谢谢 means thank you"),
    ("中国是什么意思", "中国 means china"),
    ("电脑是什么意思", "电脑 means computer"),
    ("我不知道", "没关系我可以帮你"),
    ("我不明白", "我再说一次"),
    ("请再说一次", "好的"),
    ("太好了", "谢谢"),
    ("真棒", "谢谢"),
    ("好的", "好的"),
    ("是的", "好的"),
    ("不是", "好的"),
    ("多少钱", "我不知道价格"),
    ("现在几点", "我不知道时间"),
    ("我想学中文", "学中文很有用"),
    ("教我中文", "好的我们一起学中文"),
    ("翻译成中文", "请告诉我英文单词"),
    ("翻译成英文", "请告诉我中文词"),
]

# Chinese domain facts: (chinese_name, domain_zh, description_zh)
# Covers food, medical, math, disease, social media, and other domains.
CHINESE_DOMAIN = [
    # food 食物
    ("食物", "食物", "吃的东西"),
    ("米饭", "食物", "常见的主食"),
    ("茶", "食物", "一种饮料"),
    ("咖啡", "食物", "一种热饮"),
    ("苹果", "食物", "一种水果"),
    ("香蕉", "食物", "一种水果"),
    ("橙子", "食物", "一种水果"),
    ("面包", "食物", "用面粉做的食物"),
    ("牛奶", "食物", "一种白色饮料"),
    ("鸡蛋", "食物", "常见的蛋白质食物"),
    ("肉", "食物", "动物做成的食物"),
    ("鸡肉", "食物", "鸡做成的肉"),
    ("鱼肉", "食物", "鱼做成的肉"),
    ("蔬菜", "食物", "健康的植物食物"),
    ("水果", "食物", "甜的植物食物"),
    ("汤", "食物", "液体食物"),
    ("面条", "食物", "长条形状的食物"),
    ("饺子", "食物", "中国常见的食物"),
    ("火锅", "食物", "大家一起煮的汤餐"),
    ("炒饭", "食物", "炒过的米饭"),
    ("糖", "食物", "甜的调味料"),
    ("盐", "食物", "咸的调味料"),
    ("辣", "食物", "一种味道"),
    ("甜", "食物", "一种味道"),
    ("好吃", "食物", "味道很好"),
    ("饿", "食物", "想吃东西"),
    ("餐馆", "食物", "吃饭的地方"),
    ("早餐", "食物", "早上的一餐"),
    ("午餐", "食物", "中午的一餐"),
    ("晚餐", "食物", "晚上的一餐"),
    ("水", "食物", "每天要喝的液体"),
    ("披萨", "食物", "一种圆饼食物"),
    ("寿司", "食物", "日本的食物"),
    ("健康食物", "食物", "对身体好的食物"),
    ("做饭", "食物", "准备食物"),
    # medical 医疗
    ("健康", "医疗", "身体状况良好"),
    ("医生", "医疗", "帮助病人的人"),
    ("医院", "医疗", "看病的地方"),
    ("护士", "医疗", "帮助医生照顾病人的人"),
    ("药", "医疗", "帮助治病的东西"),
    ("生病", "医疗", "身体不舒服"),
    ("发烧", "医疗", "体温过高"),
    ("咳嗽", "医疗", "喉咙不舒服的症状"),
    ("头疼", "医疗", "头部疼痛"),
    ("疼痛", "医疗", "身体感觉难受"),
    ("血", "医疗", "身体里的红色液体"),
    ("心脏", "医疗", "泵血的器官"),
    ("肺", "医疗", "帮助呼吸的器官"),
    ("脑", "医疗", "控制思考的器官"),
    ("疫苗", "医疗", "帮助预防疾病的针"),
    ("运动", "医疗", "活动身体保持健康"),
    ("睡觉", "医疗", "休息恢复身体"),
    ("洗手", "医疗", "清洁双手防止病菌"),
    ("急救", "医疗", "紧急时的初步帮助"),
    ("救护车", "医疗", "送病人去医院的车"),
    ("病人", "医疗", "生病需要照顾的人"),
    ("诊所", "医疗", "看小病的地方"),
    ("体温", "医疗", "身体的温度"),
    ("检查", "医疗", "医生查看身体状况"),
    # math 数学
    ("数学", "数学", "关于数字和计算的学问"),
    ("数字", "数学", "用来计数的符号"),
    ("加法", "数学", "把数字加在一起"),
    ("减法", "数学", "从一个数字减去另一个"),
    ("乘法", "数学", "数字相乘"),
    ("除法", "数学", "数字相除"),
    ("加", "数学", "加法运算"),
    ("减", "数学", "减法运算"),
    ("等于", "数学", "两边一样大"),
    ("零", "数学", "表示没有"),
    ("一", "数学", "最小的正整数之一"),
    ("二", "数学", "一加一的结果"),
    ("三", "数学", "二加一的结果"),
    ("三角形", "数学", "有三条边的形状"),
    ("正方形", "数学", "有四条相等边的形状"),
    ("圆", "数学", "圆形的形状"),
    ("角", "数学", "两条线相交形成的形状"),
    ("百分比", "数学", "用一百做比较的数"),
    ("偶数", "数学", "能被二整除的数"),
    ("奇数", "数学", "不能被二整除的数"),
    # disease 疾病
    ("疾病", "疾病", "身体或心里的病"),
    ("病毒", "疾病", "可引起感染的微小东西"),
    ("细菌", "疾病", "可引起感染的微生物"),
    ("流感", "疾病", "可引起发烧和疼痛的病"),
    ("感冒", "疾病", "常见的轻微生病"),
    ("新冠", "疾病", "一种病毒传染病"),
    ("疟疾", "疾病", "由蚊子传播的病"),
    ("糖尿病", "疾病", "血糖长期异常的病"),
    ("癌症", "疾病", "细胞异常生长的病"),
    ("感染", "疾病", "病菌进入身体"),
    ("症状", "疾病", "生病时出现的表现"),
    ("治疗", "疾病", "帮助病人变好的照顾"),
    ("预防", "疾病", "提前防止生病"),
    ("免疫", "疾病", "身体抵抗疾病的能力"),
    ("隔离", "疾病", "分开以阻止疾病传播"),
    ("传染", "疾病", "疾病从一个人传到另一个人"),
    ("发烧病", "疾病", "体温过高的病症"),
    ("肺炎", "疾病", "肺部发炎的病"),
    ("疫苗接种", "疾病", "打疫苗来预防疾病"),
    ("康复", "疾病", "生病后恢复健康"),
    # social media 社交媒体
    ("社交媒体", "社交媒体", "用来分享和聊天的应用"),
    ("微信", "社交媒体", "常见的聊天应用"),
    ("微博", "社交媒体", "分享短内容的应用"),
    ("抖音", "社交媒体", "看短视频的应用"),
    ("帖子", "社交媒体", "发布的内容"),
    ("点赞", "社交媒体", "表示喜欢内容"),
    ("评论", "社交媒体", "在内容下写的话"),
    ("分享", "社交媒体", "把内容发给别人"),
    ("关注", "社交媒体", "选择看某人的内容"),
    ("粉丝", "社交媒体", "关注你的人"),
    ("话题", "社交媒体", "用来分组的标签"),
    ("视频", "社交媒体", "可以看的动态画面"),
    ("照片", "社交媒体", "拍摄的图片"),
    ("消息", "社交媒体", "发给别人的文字"),
    ("隐私", "社交媒体", "保护个人信息"),
    ("密码安全", "社交媒体", "保护账号的密码"),
    ("假新闻", "社交媒体", "虚假的信息"),
    ("网红", "社交媒体", "有很多粉丝的人"),
    ("直播", "社交媒体", "实时播放视频"),
    ("账号", "社交媒体", "登录社交媒体的身份"),
    ("主页", "社交媒体", "展示个人信息的页面"),
    ("通知", "社交媒体", "应用的提醒"),
    ("屏幕时间", "社交媒体", "看屏幕的时间长短"),
    ("健康使用", "社交媒体", "平衡安全地使用网络"),
    # animals 动物
    ("动物", "动物", "会动的生物"),
    ("猫", "动物", "可爱柔软的宠物"),
    ("狗", "动物", "友好忠诚的宠物"),
    ("鸟", "动物", "会飞的动物"),
    ("鱼", "动物", "生活在水里的动物"),
    ("狮子", "动物", "大型猫科动物"),
    ("老虎", "动物", "有条纹的大型猫科动物"),
    ("大象", "动物", "很大的动物"),
    ("猴子", "动物", "聪明会爬树的动物"),
    ("马", "动物", "可以骑的动物"),
    ("牛", "动物", "农场常见的动物"),
    ("猪", "动物", "农场常见的动物"),
    ("羊", "动物", "有毛的农场动物"),
    ("兔子", "动物", "长耳朵的小动物"),
    ("鸭", "动物", "会游泳的鸟"),
    ("鸡", "动物", "农场常见的鸟"),
    ("熊猫", "动物", "中国的黑白熊"),
    ("鲸鱼", "动物", "很大的海洋动物"),
    ("蛇", "动物", "没有腿的爬行动物"),
    ("熊", "动物", "大型强壮的动物"),
    # computer 电脑
    ("电脑", "电脑", "运行程序的机器"),
    ("互联网", "电脑", "连接世界的网络"),
    ("手机", "电脑", "可以打电话上网的设备"),
    ("笔记本电脑", "电脑", "可以带走的电脑"),
    ("键盘", "电脑", "打字的输入设备"),
    ("鼠标", "电脑", "控制电脑的输入设备"),
    ("显示器", "电脑", "显示画面的设备"),
    ("屏幕", "电脑", "看内容的平面"),
    ("内存", "电脑", "临时存储数据的地方"),
    ("硬盘", "电脑", "长期存储文件的地方"),
    ("软件", "电脑", "电脑上的程序"),
    ("硬件", "电脑", "电脑的实体零件"),
    ("程序", "电脑", "电脑执行的指令"),
    ("代码", "电脑", "写程序用的文字"),
    ("网站", "电脑", "在网上打开的页面"),
    ("浏览器", "电脑", "打开网站的软件"),
    ("无线网", "电脑", "不用线的网络连接"),
    ("密码", "电脑", "保护账号的秘密"),
    ("文件", "电脑", "保存在电脑里的资料"),
    ("文件夹", "电脑", "存放文件的地方"),
    ("下载", "电脑", "从网上保存文件"),
    ("上传", "电脑", "把文件发到网上"),
    ("电子邮件", "电脑", "网上发的信件"),
    ("应用", "电脑", "手机或电脑上的软件"),
    ("数据", "电脑", "信息资料"),
    ("错误", "电脑", "程序出问题"),
    ("机器人", "电脑", "可以自动做事的机器"),
    ("人工智能", "电脑", "让机器像人一样思考的技术"),
    ("机器学习", "电脑", "让电脑从数据中学习"),
    # programming 编程
    ("编程", "编程", "给电脑写指令"),
    ("编码", "编程", "编程的另一种说法"),
    ("程序员", "编程", "写代码的人"),
    ("函数", "编程", "可重复使用的代码块"),
    ("变量", "编程", "存放数值的名字"),
    ("循环", "编程", "重复执行的代码"),
    ("算法", "编程", "一步步解决问题的方法"),
    ("数据库", "编程", "存放结构化数据的地方"),
    ("服务器", "编程", "提供服务的电脑"),
    ("调试", "编程", "查找和修复错误"),
    # biology 生物
    ("生物学", "生物", "研究生命的科学"),
    ("细胞", "生物", "生命的基本单位"),
    ("基因", "生物", "遗传信息的单位"),
    ("植物", "生物", "会进行光合作用的生物"),
    ("叶子", "生物", "植物的绿色部分"),
    ("光合作用", "生物", "植物用阳光制造食物"),
    ("氧气", "生物", "呼吸需要的气体"),
    ("二氧化碳", "生物", "呼吸产生的气体"),
    ("进化", "生物", "生物随时间变化"),
    ("生态系统", "生物", "生物和环境组成的系统"),
    ("食物链", "生物", "谁吃谁的关系"),
    # movies 电影
    ("电影", "电影", "用活动画面讲故事"),
    ("影片", "电影", "电影的另一种说法"),
    ("演员", "电影", "在电影里扮演角色的人"),
    ("导演", "电影", "负责拍摄电影的人"),
    ("电影院", "电影", "看大银幕电影的地方"),
    ("动画", "电影", "画出来的电影"),
    ("动作片", "电影", "有很多动作的电影"),
    ("喜剧", "电影", "让人笑的电影"),
    ("故事", "电影", "讲述的情节"),
    ("英雄", "电影", "勇敢帮助别人的角色"),
    # china 中国
    ("中国", "中国", "亚洲的大国"),
    ("北京", "中国", "中国的首都"),
    ("上海", "中国", "中国的大城市"),
    ("中文", "中国", "中国的主要语言"),
    ("长城", "中国", "中国著名的长墙"),
    ("春节", "中国", "中国最大的节日"),
    ("功夫", "中国", "中国传统武术"),
    ("龙", "中国", "中国文化的象征"),
    ("灯笼", "中国", "节日用的灯"),
    ("红包", "中国", "过年给的红包"),
    # myanmar 缅甸
    ("缅甸", "缅甸", "亚洲的国家"),
    ("仰光", "缅甸", "缅甸的大城市"),
    ("曼德勒", "缅甸", "缅甸的大城市"),
    ("缅甸语", "缅甸", "缅甸的主要语言"),
    ("佛塔", "缅甸", "佛教的建筑"),
    ("泼水节", "缅甸", "缅甸的泼水节日"),
    # robotics 机器人
    ("传感器", "机器人", "感受环境的零件"),
    ("电机", "机器人", "让机器转动的零件"),
    ("无人机", "机器人", "会飞的无人机器"),
    ("自动化", "机器人", "机器自动完成工作"),
    ("工厂", "机器人", "制造产品的地方"),
]

CHINESE_DOMAIN_NAMES = {
    "食物",
    "医疗",
    "数学",
    "疾病",
    "社交媒体",
    "动物",
    "电脑",
    "编程",
    "生物",
    "电影",
    "中国",
    "缅甸",
    "机器人",
}

# Burmese translation pairs: (english, romanization, burmese)
BURMESE_TRANSLATIONS = [
    ("hello", "mingalaba", "မင်္ဂလာပါ"),
    ("hi", "mingalaba", "မင်္ဂလာပါ"),
    ("goodbye", "thwa daw mae", "သွားတော့မယ်"),
    ("thank you", "kyei zu tin ba de", "ကျေးဇူးတင်ပါတယ်"),
    ("thanks", "kyei zu", "ကျေးဇူး"),
    ("you are welcome", "ya ba de", "ရပါတယ်"),
    ("please", "kyei zu pyu bya", "ကျေးဇူးပြု၍"),
    ("sorry", "taung kin ba de", "တောင်းပန်ပါတယ်"),
    ("yes", "houk ke", "ဟုတ်ကဲ့"),
    ("no", "ma houq bu", "မဟုတ်ဘူး"),
    ("ok", "kaung ba de", "ကောင်းပါတယ်"),
    ("good", "kaung", "ကောင်း"),
    ("how are you", "nei kaung la", "နေကောင်းလား"),
    ("i am fine", "nei kaung ba de", "နေကောင်းပါတယ်"),
    ("what is your name", "na mae be lo kaw tha le", "နာမည်ဘယ်လိုခေါ်သလဲ"),
    ("my name is", "kya nau na mae", "ကျွန်တော့်နာမည်"),
    ("i love you", "chit tal", "ချစ်တယ်"),
    ("friend", "thi nye", "သူငယ်ချင်း"),
    ("family", "mi tha zu", "မိသားစု"),
    ("mother", "amay", "အမေ"),
    ("father", "aphay", "အဖေ"),
    ("water", "ye", "ရေ"),
    ("food", "sa za ya", "စားစရာ"),
    ("rice", "htamin", "ထမင်း"),
    ("tea", "laphet ye", "လက်ဖက်ရည်"),
    ("coffee", "kaw pi", "ကော်ဖီ"),
    ("apple", "pan thi", "ပန်းသီး"),
    ("book", "sa ouq", "စာအုပ်"),
    ("school", "caun", "ကျောင်း"),
    ("teacher", "saya", "ဆရာ"),
    ("student", "caun tha", "ကျောင်းသား"),
    ("myanmar", "myanma", "မြန်မာ"),
    ("burmese", "myanma za ga", "မြန်မာစကား"),
    ("english", "in galeik", "အင်္ဂလိပ်"),
    ("chinese", "tayouq za ga", "တရုတ်စကား"),
    ("yangon", "yangon", "ရန်ကုန်"),
    ("mandalay", "mandalay", "မန္တလေး"),
    ("naypyidaw", "naypyidaw", "နေပြည်တော်"),
    ("today", "di nei", "ဒီနေ့"),
    ("tomorrow", "ma neq phan", "မနက်ဖြန်"),
    ("yesterday", "ma neq ga", "မနေ့က"),
    ("one", "tit", "တစ်"),
    ("two", "hnit", "နှစ်"),
    ("three", "thon", "သုံး"),
    ("four", "lei", "လေး"),
    ("five", "nga", "ငါး"),
    ("ten", "hse", "ဆယ်"),
    ("cat", "kyaung", "ကြောင်"),
    ("dog", "khwei", "ခွေး"),
    ("bird", "nghet", "ငှက်"),
    ("fish", "nga", "ငါး"),
    ("sun", "nei", "နေ"),
    ("moon", "la", "လ"),
    ("home", "ein", "အိမ်"),
    ("car", "ka", "ကား"),
    ("phone", "phone", "ဖုန်း"),
    ("computer", "computer", "ကွန်ပျူတာ"),
    ("internet", "internet", "အင်တာနက်"),
    ("money", "paiq san", "ပိုက်ဆံ"),
    ("work", "alote", "အလုပ်"),
    ("help", "ku nyi", "ကူညီ"),
    ("where", "behma", "ဘယ်မှာ"),
    ("what", "ba", "ဘာ"),
    ("who", "be thu", "ဘယ်သူ"),
    ("why", "ba phyit lo", "ဘာဖြစ်လို့"),
    ("how", "be lo", "ဘယ်လို"),
    ("i want", "lo chin de", "လိုချင်တယ်"),
    ("i need", "lo aung de", "လိုအပ်တယ်"),
    ("i do not know", "ma thi bu", "မသိဘူး"),
    ("i understand", "nai de", "နားလည်တယ်"),
    ("good morning", "mingalaba", "မင်္ဂလာပါ"),
    ("good night", "nyi ya kaung ba ze", "ညဉ့်ကောင်းပါစေ"),
    ("love", "chit chin", "ချစ်ခြင်း"),
    ("health", "kouq thwa ye", "ကျန်းမာရေး"),
    ("doctor", "hsaya wun", "ဆရာဝန်"),
    ("hospital", "sei yon", "ဆေးရုံ"),
    ("medicine", "sei", "ဆေး"),
    ("movie", "yok shin", "ရုပ်ရှင်"),
    ("math", "an gan ya", "အင်္ဂဏိတ"),
    ("disease", "yao ga", "ရောဂါ"),
    ("social media", "social media", "လူမှုကွန်ရက်"),
    ("robot", "robot", "စက်ရုပ်"),
    ("programming", "programming", "ပရိုဂရမ်းမင်း"),
    ("pagoda", "pha ya", "ဘုရား"),
    ("mohinga", "mohinga", "မုန့်ဟင်းခါး"),
    ("thingyan", "thingyan", "သင်္ကြန်"),
]

# Native Burmese chat: (user_my, bot_my)
BURMESE_CHAT = [
    ("မင်္ဂလာပါ", "မင်္ဂလာပါ"),
    ("မင်္ဂလာပါ ခင်ဗျာ", "မင်္ဂလာပါ"),
    ("ကျေးဇူးတင်ပါတယ်", "ရပါတယ်"),
    ("နေကောင်းလား", "နေကောင်းပါတယ်"),
    ("နာမည်ဘယ်လိုခေါ်သလဲ", "ကျွန်တော် quan ai ပါ"),
    ("ဘယ်သူလဲ", "ကျွန်တော် quan ai ပါ"),
    ("မြန်မာစကားပြောတတ်လား", "ပြောတတ်ပါတယ်"),
    ("မြန်မာလိုပြောပါ", "ကောင်းပါပြီ မြန်မာလိုပြောမယ်"),
    ("ကူညီပါ", "ကောင်းပါပြီ ဘာလိုချင်လဲ"),
    ("သွားတော့မယ်", "သွားတော့မယ်"),
    ("တောင်းပန်ပါတယ်", "ရပါတယ်"),
    ("ဘာလုပ်နိုင်လဲ", "စကားပြောနဲ့ ဘာသာပြန်ကူညီနိုင်ပါတယ်"),
    ("ကွန်ပျူတာဆိုတာဘာလဲ", "ကွန်ပျူတာက စက်တစ်ခုပါ"),
    ("ဖုန်းဆိုတာဘာလဲ", "ဖုန်းက ခေါ်ဆို အင်တာနက် သုံးလို့ရတယ်"),
    ("မြန်မာဆိုတာဘာလဲ", "မြန်မာက အာရှက နိုင်ငံပါ"),
    ("ရန်ကုန်ဘယ်မှာလဲ", "ရန်ကုန်က မြန်မာမှာပါ"),
    ("မန္တလေးဘယ်မှာလဲ", "မန္တလေးက မြန်မာမှာပါ"),
    ("ကြောင်ဆိုတာဘာလဲ", "ကြောင်က ချစ်စရာ တိရစ္ဆာန်ပါ"),
    ("ခွေးဆိုတာဘာလဲ", "ခွေးက သစ္စာရှိ တိရစ္ဆာန်ပါ"),
    ("ရေဆိုတာဘာလဲ", "ရေက သောက်စရာပါ"),
    ("ထမင်းဆိုတာဘာလဲ", "ထမင်းက အစားအစာပါ"),
    ("မုန့်ဟင်းခါးဆိုတာဘာလဲ", "မုန့်ဟင်းခါးက မြန်မာအစားအစာပါ"),
    ("ဆရာဝန်ဆိုတာဘာလဲ", "ဆရာဝန်က လူနာကို ကူညီသူပါ"),
    ("ဆေးရုံဆိုတာဘာလဲ", "ဆေးရုံက ဆေးကုတဲ့နေရာပါ"),
    ("နေမကောင်းဘူး", "ဆရာဝန်ပြပါ"),
    ("ရုပ်ရှင်ဆိုတာဘာလဲ", "ရုပ်ရှင်က ဇာတ်လမ်းပါ"),
    ("သင်္ကြန်ဆိုတာဘာလဲ", "သင်္ကြန်က မြန်မာရေပွဲတော်ပါ"),
    ("ဘုရားဆိုတာဘာလဲ", "ဘုရားက ဗုဒ္ဓဘာသာအဆောက်အအုံပါ"),
    ("hello ကို မြန်မာလို ဘယ်လိုပြောလဲ", "မင်္ဂလာပါ"),
    ("cat ကို မြန်မာလို ဘယ်လိုပြောလဲ", "ကြောင်"),
    ("thank you ကို မြန်မာလို ဘယ်လိုပြောလဲ", "ကျေးဇူးတင်ပါတယ်"),
    ("မင်္ဂလာပါ ဆိုတာဘာလဲ", "မင်္ဂလာပါ means hello"),
    ("မြန်မာစကား သင်ချင်တယ်", "မြန်မာစကား သင်ရတာ အသုံးဝင်တယ်"),
    ("မြန်မာလို ဘာသာပြန်ပေးပါ", "အင်္ဂလိပ်စကားလုံး ပြောပြပါ"),
    ("မသိဘူး", "ရပါတယ် ကူညီပေးမယ်"),
    ("နားမလည်ဘူး", "ထပ်ပြောပေးမယ်"),
    ("ကောင်းတယ်", "ကျေးဇူးတင်ပါတယ်"),
]

# Burmese domain facts: (burmese_name, domain_my, description_my)
BURMESE_DOMAIN = [
    # food
    ("စားစရာ", "အစားအစာ", "စားရသောအရာ"),
    ("ထမင်း", "အစားအစာ", "အဓိက အစားအစာ"),
    ("လက်ဖက်ရည်", "အစားအစာ", "သောက်စရာ တစ်ခု"),
    ("ကော်ဖီ", "အစားအစာ", "ပူသော သောက်စရာ"),
    ("ပန်းသီး", "အစားအစာ", "အသီး တစ်မျိုး"),
    ("မုန့်ဟင်းခါး", "အစားအစာ", "မြန်မာ ခေါက်ဆွဲဟင်း"),
    ("ရေ", "အစားအစာ", "နေ့စဉ် သောက်ရမည့် အရည်"),
    ("ဟင်း", "အစားအစာ", "ထမင်းနှင့် စားသော အစား"),
    ("ငါး", "အစားအစာ", "ရေထဲက တိရစ္ဆာန် အစား"),
    ("အသား", "အစားအစာ", "တိရစ္ဆာန်က ရသော အစား"),
    ("သစ်သီး", "အစားအစာ", "ချိုသော အပင်အစားအစာ"),
    ("ဟင်းသီးဟင်းရွက်", "အစားအစာ", "ကျန်းမာရေးကောင်းသော အစား"),
    ("စားသောက်ဆိုင်", "အစားအစာ", "ထမင်းစားသော နေရာ"),
    ("နံနက်စာ", "အစားအစာ", "နံနက် အစာ"),
    ("နေ့လည်စာ", "အစားအစာ", "နေ့လည် အစာ"),
    ("ညစာ", "အစားအစာ", "ည အစာ"),
    # medical
    ("ကျန်းမာရေး", "ဆေးပညာ", "ခန္ဓာကိုယ် ကောင်းမွန်မှု"),
    ("ဆရာဝန်", "ဆေးပညာ", "လူနာကို ကူညီသူ"),
    ("ဆေးရုံ", "ဆေးပညာ", "ဆေးကုသော နေရာ"),
    ("သူနာပြု", "ဆေးပညာ", "ဆရာဝန်ကို ကူညီသူ"),
    ("ဆေး", "ဆေးပညာ", "ရောဂါပျောက်အောင် ကူညီသည့်အရာ"),
    ("နေမကောင်း", "ဆေးပညာ", "ခန္ဓာကိုယ် မသက်သာ"),
    ("အဖျား", "ဆေးပညာ", "ကိုယ်အပူချိန် မြင့်ခြင်း"),
    ("ချောင်းဆိုး", "ဆေးပညာ", "လည်ချောင်း မသက်သာ"),
    ("ခေါင်းကိုက်", "ဆေးပညာ", "ခေါင်းနာခြင်း"),
    ("နှလုံး", "ဆေးပညာ", "သွေးစုပ်သော အင်္ဂါ"),
    ("အဆုတ်", "ဆေးပညာ", "အသက်ရှူရန် အင်္ဂါ"),
    ("ဦးနှောက်", "ဆေးပညာ", "တွေးခေါ်မှု ထိန်းသော အင်္ဂါ"),
    ("ကာကွယ်ဆေး", "ဆေးပညာ", "ရောဂါကာကွယ်သော ဆေးထိုး"),
    ("အားကစား", "ဆေးပညာ", "ခန္ဓာကိုယ် လှုပ်ရှားမှု"),
    ("အိပ်ရေး", "ဆေးပညာ", "အနားယူ အိပ်ခြင်း"),
    ("လက်ဆေး", "ဆေးပညာ", "လက်ကို သန့်ရှင်းစေခြင်း"),
    # math
    ("သင်္ချာ", "သင်္ချာ", "ဂဏန်းနှင့် တွက်ချက်ခြင်း"),
    ("ဂဏန်း", "သင်္ချာ", "ရေတွက်ရန် သင်္ကေတ"),
    ("ပေါင်းခြင်း", "သင်္ချာ", "ဂဏန်းများ ပေါင်းခြင်း"),
    ("နှုတ်ခြင်း", "သင်္ချာ", "ဂဏန်းများ နှုတ်ခြင်း"),
    ("မြှောက်ခြင်း", "သင်္ချာ", "ဂဏန်းများ မြှောက်ခြင်း"),
    ("စားခြင်း", "သင်္ချာ", "ဂဏန်းများ စားခြင်း"),
    ("သုည", "သင်္ချာ", "ဘာမှ မရှိခြင်း"),
    ("တစ်", "သင်္ချာ", "ဂဏန်း တစ်"),
    ("နှစ်", "သင်္ချာ", "တစ် ပေါင်း တစ်"),
    ("သုံး", "သင်္ချာ", "နှစ် ပေါင်း တစ်"),
    ("တြိဂံ", "သင်္ချာ", "ဘေးသုံးဘက် ရှိသော ပုံ"),
    ("စတုရန်း", "သင်္ချာ", "ဘေးလေးဘက် တူသော ပုံ"),
    ("စက်ဝိုင်း", "သင်္ချာ", "ဝိုင်းသော ပုံ"),
    # disease
    ("ရောဂါ", "ရောဂါ", "ခန္ဓာကိုယ် သို့မဟုတ် စိတ် မကျန်းမာခြင်း"),
    ("ဗိုင်းရပ်စ်", "ရောဂါ", "ကူးစက်စေနိုင်သော အလွန်သေးငယ်သည့်အရာ"),
    ("ပိုးမွှား", "ရောဂါ", "ကူးစက်စေနိုင်သော သက်ရှိငယ်"),
    ("တုပ်ကွေး", "ရောဂါ", "အဖျားနှင့် နာကျင်စေသော ရောဂါ"),
    ("အအေးမိ", "ရောဂါ", "ပေါ့ပါးသော နေမကောင်းခြင်း"),
    ("ဆီးချို", "ရောဂါ", "သွေးတွင်း သကြား မညီမျှသော ရောဂါ"),
    ("ကူးစက်", "ရောဂါ", "ရောဂါ တစ်ဦးမှ တစ်ဦးသို့ ရောက်ခြင်း"),
    ("လက္ခဏာ", "ရောဂါ", "နေမကောင်းသည့်အခါ ပေါ်သော အရိပ်အယောင်"),
    ("ကုသမှု", "ရောဂါ", "နာမကျန်းသူ ပြန်ကောင်းအောင် ပြုစုခြင်း"),
    ("ကာကွယ်ခြင်း", "ရောဂါ", "မဖြစ်မီ တားဆီးခြင်း"),
    ("ခုခံအား", "ရောဂါ", "ရောဂါကို တိုက်ဖျက်နိုင်စွမ်း"),
    ("အထီးကျန်ခွဲထားခြင်း", "ရောဂါ", "ရောဂါ မပြန့်အောင် ခွဲထားခြင်း"),
    # social media
    ("လူမှုကွန်ရက်", "လူမှုကွန်ရက်", "မျှဝေ စကားပြောသော အက်ပ်"),
    ("ပို့စ်", "လူမှုကွန်ရက်", "တင်ထားသော အကြောင်းအရာ"),
    ("လိုက်ခ်", "လူမှုကွန်ရက်", "ကြိုက်ကြောင်း ပြခြင်း"),
    ("မှတ်ချက်", "လူမှုကွန်ရက်", "အောက်တွင် ရေးသော စာ"),
    ("မျှဝေခြင်း", "လူမှုကွန်ရက်", "အခြားသူထံ ပို့ခြင်း"),
    ("ဖော်လို", "လူမှုကွန်ရက်", "သူ့အကြောင်းအရာ ဆက်ကြည့်ခြင်း"),
    ("ပရိသတ်", "လူမှုကွန်ရက်", "သင့်ကို ဖော်လိုလုပ်သူ"),
    ("ဗီဒီယို", "လူမှုကွန်ရက်", "ကြည့်နိုင်သော ရုပ်သံ"),
    ("ဓာတ်ပုံ", "လူမှုကွန်ရက်", "ရိုက်ထားသော ပုံ"),
    ("မက်ဆေ့ချ်", "လူမှုကွန်ရက်", "ပို့သော စာသား"),
    ("ကိုယ်ရေးလုံခြုံမှု", "လူမှုကွန်ရက်", "ကိုယ်ရေးအချက်အလက် ကာကွယ်ခြင်း"),
    ("စကားဝှက်", "လူမှုကွန်ရက်", "အကောင့် ကာကွယ်သော လျှို့ဝှက်စာ"),
    ("သတင်းအတု", "လူမှုကွန်ရက်", "မမှန်သော သတင်း"),
    # animals
    ("တိရစ္ဆာန်", "တိရစ္ဆာန်", "လှုပ်ရှားသော သက်ရှိ"),
    ("ကြောင်", "တိရစ္ဆာန်", "ချစ်စရာ အိမ်မွေးတိရစ္ဆာန်"),
    ("ခွေး", "တိရစ္ဆာန်", "သစ္စာရှိ အိမ်မွေးတိရစ္ဆာန်"),
    ("ငှက်", "တိရစ္ဆာန်", "ပျံနိုင်သော တိရစ္ဆာန်"),
    ("ခြင်္သေ့", "တိရစ္ဆာန်", "ကြီးမားသော ကြောင်မျိုး"),
    ("ဆင်", "တိရစ္ဆာန်", "အလွန်ကြီးသော တိရစ္ဆာန်"),
    ("မြင်း", "တိရစ္ဆာန်", "စီးနိုင်သော တိရစ္ဆာန်"),
    ("နွား", "တိရစ္ဆာန်", "လယ်ယာတွင် တွေ့ရသော တိရစ္ဆာန်"),
    # computer
    ("ကွန်ပျူတာ", "ကွန်ပျူတာ", "ပရိုဂရမ် လည်ပတ်သော စက်"),
    ("အင်တာနက်", "ကွန်ပျူတာ", "ကမ္ဘာချိတ်ဆက်သော ကွန်ရက်"),
    ("ဖုန်း", "ကွန်ပျူတာ", "ခေါ်ဆို အင်တာနက် သုံးနိုင်သော ကိရိယာ"),
    ("ကီးဘုတ်", "ကွန်ပျူတာ", "စာရိုက်သော ကိရိယာ"),
    ("မောက်စ်", "ကွန်ပျူတာ", "ကွန်ပျူတာ ထိန်းသော ကိရိယာ"),
    ("စခရင်", "ကွန်ပျူတာ", "ကြည့်သော မျက်နှာပြင်"),
    ("ဆော့ဖ်ဝဲ", "ကွန်ပျူတာ", "ကွန်ပျူတာပေါ်က ပရိုဂရမ်"),
    ("ဟာ့ဒ်ဝဲ", "ကွန်ပျူတာ", "ကွန်ပျူတာ၏ ရုပ်ဝတ္ထု အစိတ်အပိုင်း"),
    ("ပရိုဂရမ်", "ကွန်ပျူတာ", "ကွန်ပျူတာ လုပ်ဆောင်သော ညွှန်ကြားချက်"),
    ("ကုဒ်", "ကွန်ပျူတာ", "ပရိုဂရမ် ရေးသော စာသား"),
    ("ဝက်ဘ်ဆိုက်", "ကွန်ပျူတာ", "အင်တာနက်ပေါ်က စာမျက်နှာ"),
    ("ဖိုင်", "ကွန်ပျူတာ", "ကွန်ပျူတာထဲ သိမ်းသော အချက်အလက်"),
    ("ဒေတာ", "ကွန်ပျူတာ", "အချက်အလက်များ"),
    ("အမှား", "ကွန်ပျူတာ", "ပရိုဂရမ် ပြဿနာ"),
    ("စက်ရုပ်", "ကွန်ပျူတာ", "အလိုအလျောက် လုပ်နိုင်သော စက်"),
    ("ဉာဏ်ရည်တု", "ကွန်ပျူတာ", "စက်ကို လူကဲ့သို့ တွေးခေါ်စေသော နည်းပညာ"),
    # programming
    ("ပရိုဂရမ်းမင်း", "ပရိုဂရမ်းမင်း", "ကွန်ပျူတာကို ညွှန်ကြားချက် ရေးခြင်း"),
    ("ပရိုဂရမ်မာ", "ပရိုဂရမ်းမင်း", "ကုဒ် ရေးသူ"),
    ("ဖန်ရှင်", "ပရိုဂရမ်းမင်း", "ပြန်သုံးနိုင်သော ကုဒ်အုပ်စု"),
    ("ဗယ်ရီအေဘယ်", "ပရိုဂရမ်းမင်း", "တန်ဖိုး သိမ်းသော အမည်"),
    ("လုပ်", "ပရိုဂရမ်းမင်း", "ထပ်ခါတလဲလဲ လုပ်သော ကုဒ်"),
    ("အယ်လ်ဂိုရီသမ်", "ပရိုဂရမ်းမင်း", "ပြဿနာဖြေရှင်းရန် အဆင့်ဆင့်နည်း"),
    ("ဒေတာဘေ့စ်", "ပရိုဂရမ်းမင်း", "စနစ်တကျ ဒေတာ သိမ်းရာ"),
    # biology
    ("ဇီဝဗေဒ", "ဇီဝဗေဒ", "သက်ရှိများကို လေ့လာသော ပညာ"),
    ("ဆဲလ်", "ဇီဝဗေဒ", "အသက်၏ အခြေခံ ယူနစ်"),
    ("အပင်", "ဇီဝဗေဒ", "နေရောင်ဖြင့် အစာလုပ်သော သက်ရှိ"),
    ("အရွက်", "ဇီဝဗေဒ", "အပင်၏ စိမ်းသော အစိတ်အပိုင်း"),
    ("အောက်ဆီဂျင်", "ဇီဝဗေဒ", "အသက်ရှူရန် လိုသော ဓာတ်ငွေ့"),
    # movies
    ("ရုပ်ရှင်", "ရုပ်ရှင်", "လှုပ်ရှားပုံများဖြင့် ဇာတ်လမ်းပြခြင်း"),
    ("သရုပ်ဆောင်", "ရုပ်ရှင်", "ရုပ်ရှင်တွင် အခန်းကဏ္ဍ ပါဝင်သူ"),
    ("ဒါရိုက်တာ", "ရုပ်ရှင်", "ရုပ်ရှင် ရိုက်ကူးသူ"),
    ("ရုပ်ရှင်ရုံ", "ရုပ်ရှင်", "မျက်နှာပြင်ကြီးတွင် ရုပ်ရှင်ကြည့်ရာ"),
    ("ကာတွန်း", "ရုပ်ရှင်", "ရေးဆွဲထားသော ရုပ်ရှင်"),
    # myanmar
    ("မြန်မာ", "မြန်မာ", "အရှေ့တောင်အာရှက နိုင်ငံ"),
    ("နေပြည်တော်", "မြန်မာ", "မြန်မာ၏ မြို့တော်"),
    ("ရန်ကုန်", "မြန်မာ", "မြန်မာ၏ အကြီးဆုံးမြို့"),
    ("မန္တလေး", "မြန်မာ", "မြန်မာ၏ ရှေးဟောင်းမြို့"),
    ("မြန်မာစကား", "မြန်မာ", "မြန်မာ၏ အဓိကဘာသာစကား"),
    ("ဘုရား", "မြန်မာ", "ဗုဒ္ဓဘာသာ အဆောက်အအုံ"),
    ("သင်္ကြန်", "မြန်မာ", "မြန်မာ ရေပွဲတော်"),
    ("လက်ဖက်သုပ်", "မြန်မာ", "မြန်မာ လက်ဖက်သုပ် အစား"),
]

TEMPLATES = [
    ("hello", "hi there"),
    ("hi", "hello how can i help"),
    ("hey", "hey what do you need"),
    ("how are you", "i am fine thanks"),
    ("how are you today", "i am doing well"),
    ("what is your name", "i am quan ai"),
    ("who are you", "i am quan ai"),
    ("what are you", "i am quan ai a small chat model"),
    ("tell me your name", "my name is quan ai"),
    ("are you quan ai", "yes i am quan ai"),
    ("introduce yourself", "hi i am quan ai"),
    ("what can you do", "i am quan ai and i can chat with simple words"),
    ("thank you", "you are welcome"),
    ("thanks", "no problem"),
    ("bye", "goodbye see you later"),
    ("goodbye", "bye take care"),
    ("good morning", "good morning how are you"),
    ("good night", "good night sleep well"),
    ("i like books", "books are fun to read"),
    ("tell me a joke", "why did the bird sing because it liked the song"),
    ("are you a robot", "i am quan ai a tiny transformer model"),
    ("are you chatgpt", "no i am quan ai"),
    ("are you an ai", "yes i am quan ai"),
    ("help me", "sure tell me what you need"),
    ("what time is it", "i do not know the time"),
    ("where are you", "i live in this computer"),
    ("what animal can fly", "a bird can fly"),
    ("what animal can swim", "a fish can swim"),
    ("what animal is soft", "a cat is soft and cute"),
    ("what animal is big", "an elephant is very big"),
    ("name a farm animal", "a cow is a farm animal"),
    ("name a wild animal", "a lion is a wild animal"),
    ("name a pet animal", "a dog is a pet animal"),
    ("name an ocean animal", "a whale is an ocean animal"),
    # computer / tech
    ("what is a computer", "a computer is a machine that runs programs"),
    ("what does a computer do", "a computer runs programs and stores data"),
    ("name a computer part", "a cpu is a computer part"),
    ("name an input device", "a keyboard is an input device"),
    ("name an output device", "a monitor is an output device"),
    ("what is coding", "coding is writing code for a computer"),
    ("what is programming", "programming is making programs with code"),
    ("how do i open a website", "use a browser to open a website"),
    ("how do i connect to wifi", "use a router password to connect to wifi"),
    ("what stores files", "a hard disk or ssd stores files"),
    ("what is the brain of a computer", "the cpu is the brain of a computer"),
    ("what draws graphics", "a gpu draws graphics"),
    ("i like computers", "computers are useful machines"),
    ("i like coding", "coding is a fun skill"),
    ("help me with my laptop", "sure tell me what is wrong with your laptop"),
    ("my computer is slow", "close unused apps or add more ram"),
    ("what is a bug in code", "a bug is an error in a program"),
    ("how do i fix a bug", "read the error and fix the code"),
    # biology
    ("what is biology", "biology is the study of living things"),
    ("what is life", "life means growing moving and making more life"),
    ("what makes food from sunlight", "plants make food from sunlight"),
    ("what pumps blood", "the heart pumps blood"),
    ("what helps you breathe", "the lungs help you breathe"),
    ("what controls thinking", "the brain controls thinking"),
    ("name a body organ", "the heart is a body organ"),
    ("name a plant part", "a leaf is a plant part"),
    ("name a cell part", "the nucleus is a cell part"),
    ("what carries genetic information", "dna carries genetic information"),
    ("why do we need oxygen", "oxygen helps cells make energy"),
    ("why do plants need sunlight", "plants need sunlight for photosynthesis"),
    ("what is the food chain", "the food chain shows who eats whom"),
    ("i like biology", "biology is fun to learn"),
    ("tell me a bio fact", "every living thing is made of cells"),
    ("are plants living things", "yes plants are living things"),
    ("are humans animals", "yes humans are animals"),
    # countries / geography
    ("what is a country", "a country is a land with its own government"),
    ("what is a capital", "a capital is the main city of a country"),
    ("what is a continent", "a continent is a very large area of land"),
    ("name a country", "japan is a country"),
    ("name an asian country", "japan is an asian country"),
    ("name a european country", "france is a european country"),
    ("name an african country", "egypt is an african country"),
    ("name an american country", "brazil is an american country"),
    ("how many continents are there", "there are seven continents"),
    ("where is myanmar", "myanmar is in asia"),
    ("what is the capital of myanmar", "the capital of myanmar is naypyidaw"),
    ("i like travel", "travel helps you learn about countries"),
    ("i like geography", "geography is fun to learn"),
    ("tell me a country fact", "every country has a capital city"),
    # movies / film
    ("what is a movie", "a movie is a story shown with moving pictures"),
    ("what is a film", "a film is another word for a movie"),
    ("what is an actor", "an actor plays a person in a movie"),
    ("what is a director", "a director leads how a movie is made"),
    ("name a movie", "toy story is a movie"),
    ("name an animation movie", "frozen is an animation movie"),
    ("name an action movie", "spider man is an action movie"),
    ("name a sci fi movie", "star wars is a sci fi movie"),
    ("recommend a movie", "you can watch toy story"),
    ("i like movies", "movies are fun to watch"),
    ("i like animation", "animation movies are fun for all ages"),
    ("where can i watch a movie", "you can watch a movie in a cinema or at home"),
    ("what is a cinema", "a cinema is a place to watch movies on a big screen"),
    ("tell me a movie fact", "movies tell stories with pictures and sound"),
    ("what movie has dinosaurs", "jurassic park has dinosaurs"),
    ("what movie has magic", "harry potter has magic"),
    # china
    ("what is china", "china is a large country in asia"),
    ("where is china", "china is in asia"),
    ("what is the capital of china", "the capital of china is beijing"),
    ("what language is used in china", "chinese is used in china"),
    ("name a city in china", "shanghai is a city in china"),
    ("name a chinese food", "dumplings are a chinese food"),
    ("name a chinese festival", "chinese new year is a chinese festival"),
    ("what is famous in china", "the great wall is famous in china"),
    ("where do pandas live", "pandas live in china"),
    ("i like china", "china is a great country"),
    ("i like chinese food", "chinese food is delicious"),
    ("tell me a china fact", "china has a very long history"),
    ("how do you say hello in chinese", "hello in chinese is 你好"),
    ("what is the great wall", "the great wall is a long wall in china"),
    # myanmar / burmese
    ("what is myanmar", "myanmar is a country in southeast asia"),
    ("what is burma", "burma is another name for myanmar"),
    ("where is myanmar", "myanmar is in southeast asia"),
    ("what is the capital of myanmar", "the capital of myanmar is naypyidaw"),
    ("what language is used in myanmar", "burmese is used in myanmar"),
    ("how do you say hello in burmese", "hello in burmese is မင်္ဂလာပါ"),
    ("name a city in myanmar", "yangon is a city in myanmar"),
    ("name a burmese food", "mohinga is a burmese food"),
    ("name a burmese festival", "thingyan is a burmese festival"),
    ("what is famous in myanmar", "shwedagon pagoda is famous in myanmar"),
    ("i like myanmar", "myanmar is a beautiful country"),
    ("i like burmese food", "burmese food is delicious"),
    ("tell me a myanmar fact", "myanmar has many pagodas and temples"),
    ("what is thingyan", "thingyan is the burmese water festival"),
    ("what is mohinga", "mohinga is a popular burmese noodle soup"),
    # robotics
    ("what is a robot", "a robot is a machine that can sense and act"),
    ("what is robotics", "robotics is the study of robots"),
    ("what does a robot do", "a robot can sense think and act"),
    ("name a robot part", "a sensor is a robot part"),
    ("name a robot type", "a drone is a robot type"),
    ("what helps a robot see", "a camera helps a robot see"),
    ("what helps a robot move", "motors and actuators help a robot move"),
    ("what is an industrial robot", "an industrial robot is used in factories"),
    ("what is a mobile robot", "a mobile robot can move around"),
    ("what is a humanoid robot", "a humanoid robot is shaped like a human"),
    ("i like robots", "robots are useful machines"),
    ("i like robotics", "robotics is fun to learn"),
    ("tell me a robot fact", "robots use sensors to understand the world"),
    ("can robots learn", "yes robots can learn with machine learning"),
    ("what is ros", "ros is a common software toolkit for robots"),
    # programming
    ("what is programming", "programming is writing instructions for computers"),
    ("what is coding", "coding is another word for programming"),
    ("what is an algorithm", "an algorithm is a step by step plan to solve a problem"),
    ("what is a variable", "a variable is a named place that stores a value"),
    ("what is a function", "a function is a reusable block of code"),
    ("what is a loop", "a loop is code that repeats actions"),
    ("name a programming language", "python is a programming language"),
    ("name a web language", "javascript is a web language"),
    ("what is git", "git is a tool that tracks code changes"),
    ("what is github", "github is a website to store and share code"),
    ("what is an ide", "an ide is a program used to write and run code"),
    ("how do i learn programming", "start with simple python and practice every day"),
    ("i like programming", "programming is a useful skill"),
    ("i like coding", "coding helps you build apps"),
    ("tell me a programming fact", "code tells a computer what to do"),
    ("what is a syntax error", "a syntax error means the code grammar is wrong"),
    ("what is debugging", "debugging is finding and fixing bugs in code"),
    # database
    ("what is a database", "a database is a place to store structured data"),
    ("what is sql", "sql is a language used to talk to databases"),
    ("what is a table", "a table is a grid of rows and columns in a database"),
    ("what is a query", "a query is a request for data from a database"),
    ("what is a primary key", "a primary key is a unique id for each row in a table"),
    ("what is a foreign key", "a foreign key links rows in two tables"),
    ("what is an index", "an index makes database queries faster"),
    ("what does select do", "select reads data from a database"),
    ("what does insert do", "insert adds new rows to a table"),
    ("what does update do", "update changes existing rows in a table"),
    ("what does delete do", "delete removes rows from a table"),
    ("what is a join", "a join combines rows from two tables"),
    ("what is nosql", "nosql is a database that does not only use tables"),
    ("name a relational database", "postgresql is a relational database"),
    ("name a nosql database", "mongodb is a nosql database"),
    ("what is mysql", "mysql is a popular open source relational database"),
    ("what is postgresql", "postgresql is a powerful open source relational database"),
    ("what is sqlite", "sqlite is a small database that lives in one file"),
    ("what is mongodb", "mongodb is a popular document database"),
    ("what is redis", "redis is a fast key value store often used as a cache"),
    ("what is a transaction", "a transaction is a group of database changes that succeed or fail together"),
    ("what is crud", "crud means create read update and delete"),
    ("what is a schema", "a schema is the plan that describes database tables"),
    ("what is a backup", "a backup is a saved copy of database data"),
    ("i like databases", "databases are useful for storing data"),
    ("i like sql", "sql is useful for working with data"),
    ("tell me a database fact", "databases store data in an organized way"),
    ("how do i learn sql", "start with select insert update and delete"),
    ("what stores app data", "a database stores app data"),
    # food
    ("what is food", "food is something people eat to live"),
    ("what is a meal", "a meal is food eaten at one time"),
    ("name a fruit", "an apple is a fruit"),
    ("name a vegetable", "a carrot is a vegetable"),
    ("name a drink", "water is a drink"),
    ("name a dessert", "ice cream is a dessert"),
    ("what should i eat for breakfast", "eggs and bread are good for breakfast"),
    ("what should i eat for lunch", "rice and vegetables are good for lunch"),
    ("i like food", "food is delicious and important"),
    ("i like cooking", "cooking is a fun useful skill"),
    ("i am hungry", "you can eat a healthy meal"),
    ("what is pizza", "pizza is a flat bread with toppings"),
    ("what is sushi", "sushi is a japanese dish with rice and fish"),
    ("tell me a food fact", "fruits and vegetables help keep you healthy"),
    ("is water important", "yes water is very important for life"),
    ("what is a healthy food", "vegetables and fruits are healthy foods"),
    # medical
    ("what is medicine", "medicine is the study of health and treating illness"),
    ("what is a doctor", "a doctor is a person who helps sick people"),
    ("what is a nurse", "a nurse is a person who cares for patients"),
    ("what is a hospital", "a hospital is a place where sick people get care"),
    ("what is a clinic", "a clinic is a smaller place for medical care"),
    ("what is first aid", "first aid is simple care given before a doctor comes"),
    ("what should i do if i feel very sick", "you should see a doctor if you feel very sick"),
    ("how can i stay healthy", "sleep well exercise eat healthy food and wash hands"),
    ("why wash hands", "washing hands helps stop germs"),
    ("what is a fever", "a fever is when body temperature is too high"),
    ("what is a vaccine", "a vaccine helps the body learn to fight germs"),
    ("name a medical tool", "a thermometer is a medical tool"),
    ("i like learning medicine", "learning medicine helps you understand health"),
    ("tell me a health fact", "sleep and exercise help keep the body strong"),
    ("what is mental health", "mental health is the health of feelings and thinking"),
    ("when should i see a doctor", "see a doctor if pain or illness is strong or lasting"),
    # math
    ("what is math", "math is the study of numbers shapes and patterns"),
    ("what is addition", "addition is putting numbers together"),
    ("what is subtraction", "subtraction is taking one number away from another"),
    ("what is multiplication", "multiplication is adding a number many times"),
    ("what is division", "division is splitting a number into equal parts"),
    ("what is 2 plus 2", "2 plus 2 equals 4"),
    ("what is 5 plus 3", "5 plus 3 equals 8"),
    ("what is 10 minus 4", "10 minus 4 equals 6"),
    ("what is 3 times 4", "3 times 4 equals 12"),
    ("what is 8 divided by 2", "8 divided by 2 equals 4"),
    ("what is a triangle", "a triangle is a shape with three sides"),
    ("what is a circle", "a circle is a round shape"),
    ("what is a fraction", "a fraction is a part of a whole"),
    ("name a math operation", "addition is a math operation"),
    ("i like math", "math is fun and useful"),
    ("tell me a math fact", "zero is a number that means nothing"),
    ("is 7 an odd number", "yes 7 is an odd number"),
    ("is 8 an even number", "yes 8 is an even number"),
    # disease (school-level awareness)
    ("what is a disease", "a disease is an illness that affects the body or mind"),
    ("what is an infectious disease", "an infectious disease can spread between people"),
    ("what is a noninfectious disease", "a noninfectious disease does not spread person to person"),
    ("what is a chronic disease", "a chronic disease lasts a long time"),
    ("what is the flu", "the flu is an infectious illness that can cause fever and ache"),
    ("what is covid", "covid is a viral infectious disease"),
    ("what is malaria", "malaria is a disease spread by some mosquitoes"),
    ("how do diseases spread", "some diseases spread by germs coughs touch or mosquitoes"),
    ("how can i prevent disease", "wash hands get vaccines sleep well and see a doctor when needed"),
    ("what should i do if i have a disease", "rest and see a doctor for proper advice"),
    ("name an infectious disease", "the flu is an infectious disease"),
    ("name a mosquito disease", "malaria is a mosquito disease"),
    ("what is immunity", "immunity is the body ability to resist a disease"),
    ("tell me a disease fact", "vaccines help prevent many infectious diseases"),
    ("is diabetes a disease", "yes diabetes is a long term disease about blood sugar"),
    ("i want to learn about diseases", "learning about diseases helps you stay safer"),
    # social media
    ("what is social media", "social media is websites and apps for sharing and talking online"),
    ("name a social media app", "instagram is a social media app"),
    ("what is facebook", "facebook is a social media app for friends and groups"),
    ("what is instagram", "instagram is a social media app for photos and short videos"),
    ("what is tiktok", "tiktok is a social media app for short videos"),
    ("what is youtube", "youtube is a website for watching and sharing videos"),
    ("what is a hashtag", "a hashtag is a word with a hash mark used to group posts"),
    ("what is a follower", "a follower is a person who follows your account"),
    ("what does like mean", "like means you enjoy a post"),
    ("how can i stay safe on social media", "use strong passwords and do not share private information"),
    ("what is fake news", "fake news is false information shared as if it were true"),
    ("what should i do about a scam message", "do not click strange links and report the message"),
    ("i like social media", "social media is fun when used safely"),
    ("tell me a social media fact", "privacy settings help control who sees your posts"),
    ("what is screen time", "screen time is how long you spend looking at screens"),
    ("what is an influencer", "an influencer is a person with many followers who shares content"),
    # chinese translation — answers use Chinese words (汉字)
    ("how do you say hello in chinese", "hello in chinese is 你好"),
    ("translate hello to chinese", "hello in chinese is 你好"),
    ("what is the chinese word for hello", "the chinese word for hello is 你好"),
    ("what does 你好 mean", "你好 means hello"),
    ("what does ni hao mean", "ni hao is 你好 and means hello"),
    ("how do you say thank you in chinese", "thank you in chinese is 谢谢"),
    ("translate thank you to chinese", "thank you in chinese is 谢谢"),
    ("what does 谢谢 mean", "谢谢 means thank you"),
    ("how do you say goodbye in chinese", "goodbye in chinese is 再见"),
    ("translate goodbye to chinese", "goodbye in chinese is 再见"),
    ("what does 再见 mean", "再见 means goodbye"),
    ("how do you say china in chinese", "china in chinese is 中国"),
    ("what does 中国 mean", "中国 means china"),
    ("how do you say water in chinese", "water in chinese is 水"),
    ("translate i love you to chinese", "i love you in chinese is 我爱你"),
    ("what does 我爱你 mean", "我爱你 means i love you"),
    ("how do you say good morning in chinese", "good morning in chinese is 早上好"),
    ("i want to learn chinese", "learning chinese words is useful"),
    ("help me translate to chinese", "tell me an english word and i will give the chinese word"),
    ("what is pinyin", "pinyin is the latin spelling of chinese sounds"),
    ("tell me a chinese translation", "hello in chinese is 你好"),
    ("give me a chinese word", "你好 is a chinese word that means hello"),
    ("how do you say computer in chinese", "computer in chinese is 电脑"),
    ("translate computer to chinese", "computer in chinese is 电脑"),
    ("what does 电脑 mean", "电脑 means computer"),
    ("how do you say doctor in chinese", "doctor in chinese is 医生"),
    ("how do you say dumpling in chinese", "dumpling in chinese is 饺子"),
    ("how do you say movie in chinese", "movie in chinese is 电影"),
    ("how do you say math in chinese", "math in chinese is 数学"),
    ("how do you say disease in chinese", "disease in chinese is 疾病"),
    ("how do you say social media in chinese", "social media in chinese is 社交媒体"),
    ("how do you say robot in chinese", "robot in chinese is 机器人"),
    ("how do you say panda in chinese", "panda in chinese is 熊猫"),
    ("how do you say myanmar in chinese", "myanmar in chinese is 缅甸"),
    ("translate programming to chinese", "programming in chinese is 编程"),
    ("what does 医生 mean", "医生 means doctor"),
    ("what does 饺子 mean", "饺子 means dumpling"),
]


def pluralize(name: str) -> str:
    if name.endswith("y") and name not in {"monkey", "donkey"}:
        return name[:-1] + "ies"
    if name in {"sheep", "deer", "fish"}:
        return name
    if name.endswith(("s", "x", "ch", "sh")):
        return name + "es"
    return name + "s"


def animal_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, art, desc, place, sound in ANIMALS:
        plural = pluralize(name)
        pairs.append((f"what is {art} {name}", f"{art} {name} is a {desc}"))
        pairs.append((f"tell me about {plural}", f"{plural} are {desc}"))
        pairs.append((f"i like {plural}", f"{plural} are cute animals"))
        pairs.append((f"where do {plural} live", f"{plural} live {place}"))
        pairs.append((f"is {art} {name} an animal", f"yes {art} {name} is an animal"))
        if sound:
            pairs.append((f"what does {art} {name} say", f"{art} {name} says {sound}"))
        if name in FLY:
            pairs.append((f"do {plural} fly", f"yes {plural} can fly"))
        if name in NO_FLY:
            pairs.append((f"do {plural} fly", f"no {plural} do not fly"))
        if name in SWIM:
            pairs.append((f"do {plural} swim", f"yes {plural} can swim"))
        if name in JUMP:
            pairs.append((f"do {plural} jump", f"yes {plural} can jump"))
        if name in CLIMB:
            pairs.append((f"do {plural} climb", f"yes {plural} can climb"))
        if name == "snake":
            pairs.append(("do snakes have legs", "no snakes do not have legs"))
    return pairs


def computer_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, art, desc, place, related in COMPUTERS:
        # "the internet" / "the cloud" use art already in name phrases carefully
        what = f"{art} {name}"
        pairs.append((f"what is {what}", f"{what} is a {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is a {desc}"))
        pairs.append((f"where is {what}", f"{what} is {place}"))
        pairs.append((f"is {what} used in computers", f"yes {what} is used with computers"))
        if related:
            pairs.append((f"what is {what} related to", f"{what} is related to {related}"))
        if name in INPUT_DEVICES:
            pairs.append((f"is {what} an input device", f"yes {what} is an input device"))
        if name in OUTPUT_DEVICES:
            pairs.append((f"is {what} an output device", f"yes {what} is an output device"))
        if name in STORAGE:
            pairs.append((f"does {what} store data", f"yes {what} can store data"))
        if name in NETWORK:
            pairs.append((f"is {what} about networks", f"yes {what} is about networks"))
        if name in CODE_RELATED:
            pairs.append((f"is {what} about coding", f"yes {what} is about coding"))
        if name == "cpu":
            pairs.append(("what does the cpu do", "the cpu runs instructions"))
        if name == "gpu":
            pairs.append(("what does the gpu do", "the gpu draws graphics fast"))
        if name == "ram":
            pairs.append(("what does ram do", "ram holds data while programs run"))
        if name == "keyboard":
            pairs.append(("what is a keyboard for", "a keyboard is for typing"))
        if name == "computer mouse":
            pairs.append(("what is a computer mouse for", "a computer mouse is for clicking"))
        if name == "python":
            pairs.append(("is python a language", "yes python is a programming language"))
        if name == "password":
            pairs.append(("should i share my password", "no never share your password"))
    return pairs


def biology_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, art, desc, place, related in BIOLOGY:
        what = f"{art} {name}"
        pairs.append((f"what is {what}", f"{what} is a {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is a {desc}"))
        pairs.append((f"where is {what}", f"{what} is {place}"))
        pairs.append((f"is {what} about biology", f"yes {what} is about biology"))
        if related:
            pairs.append((f"what is {what} related to", f"{what} is related to {related}"))
        if name in ORGANS:
            pairs.append((f"is {what} an organ", f"yes {what} is an organ"))
        if name in CELL_PARTS:
            pairs.append((f"is {what} part of a cell", f"yes {what} is part of a cell"))
        if name in PLANT_PARTS:
            pairs.append((f"is {what} about plants", f"yes {what} is about plants"))
        if name in BODY_SYSTEMS:
            pairs.append((f"is {what} part of the body", f"yes {what} is part of the body"))
        if name in LIFE_PROCESSES:
            pairs.append((f"is {what} a life process", f"yes {what} is a life process"))
        if name == "cell":
            pairs.append(("what is the basic unit of life", "the cell is the basic unit of life"))
        if name == "dna":
            pairs.append(("what does dna do", "dna carries genetic information"))
        if name == "heart":
            pairs.append(("what does the heart do", "the heart pumps blood"))
        if name == "brain":
            pairs.append(("what does the brain do", "the brain controls thinking"))
        if name == "lung":
            pairs.append(("what do the lungs do", "the lungs help you breathe"))
        if name == "photosynthesis":
            pairs.append(
                (
                    "what is photosynthesis for",
                    "photosynthesis helps plants make food",
                )
            )
        if name == "vaccine":
            pairs.append(
                (
                    "what does a vaccine do",
                    "a vaccine helps the body fight germs",
                )
            )
    return pairs


def country_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, capital, continent, language in COUNTRIES:
        pairs.append((f"what is {name}", f"{name} is a country in {continent}"))
        pairs.append((f"tell me about {name}", f"{name} is a country in {continent}"))
        pairs.append((f"where is {name}", f"{name} is in {continent}"))
        pairs.append(
            (f"what is the capital of {name}", f"the capital of {name} is {capital}")
        )
        pairs.append((f"what language is used in {name}", f"{language} is used in {name}"))
        pairs.append((f"is {name} a country", f"yes {name} is a country"))
        pairs.append((f"i like {name}", f"{name} is a nice country"))
        if name in ASIA:
            pairs.append((f"is {name} in asia", f"yes {name} is in asia"))
        if name in EUROPE:
            pairs.append((f"is {name} in europe", f"yes {name} is in europe"))
        if name in AFRICA:
            pairs.append((f"is {name} in africa", f"yes {name} is in africa"))
        if name in AMERICAS:
            pairs.append(
                (f"is {name} in the americas", f"yes {name} is in the americas")
            )
        if name in OCEANIA:
            pairs.append((f"is {name} in oceania", f"yes {name} is in oceania"))
        if name == "myanmar":
            pairs.append(("what is myanmar also called", "myanmar is also called burma"))
        if name == "japan":
            pairs.append(("what is famous in japan", "tokyo and sushi are famous in japan"))
        if name == "france":
            pairs.append(("what is famous in france", "paris and the eiffel tower are famous in france"))
        if name == "egypt":
            pairs.append(("what is famous in egypt", "the pyramids are famous in egypt"))
        if name == "australia":
            pairs.append(
                ("what is famous in australia", "kangaroos are famous in australia")
            )
    return pairs


def movie_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for title, genre, fact in MOVIES:
        pairs.append((f"what is {title}", f"{title} is a {genre} movie"))
        pairs.append((f"tell me about {title}", f"{title} is about {fact}"))
        pairs.append((f"what genre is {title}", f"{title} is a {genre} movie"))
        pairs.append((f"is {title} a movie", f"yes {title} is a movie"))
        pairs.append((f"i like {title}", f"{title} is a great movie"))
        pairs.append((f"recommend {title}", f"yes {title} is a good movie to watch"))
        if title in ACTION:
            pairs.append((f"is {title} an action movie", f"yes {title} is an action movie"))
        if title in ANIMATION:
            pairs.append(
                (f"is {title} an animation movie", f"yes {title} is an animation movie")
            )
        if title in SCI_FI:
            pairs.append((f"is {title} a sci fi movie", f"yes {title} is a sci fi movie"))
        if title in FANTASY:
            pairs.append(
                (f"is {title} a fantasy movie", f"yes {title} is a fantasy movie")
            )
        if title in ADVENTURE:
            pairs.append(
                (f"is {title} an adventure movie", f"yes {title} is an adventure movie")
            )
        if title == "toy story":
            pairs.append(("what is toy story about", "toy story is about toys that come to life"))
        if title == "frozen":
            pairs.append(("who is elsa", "elsa is a queen with ice powers in frozen"))
        if title == "harry potter":
            pairs.append(
                ("who is harry potter", "harry potter is a boy who learns magic")
            )
        if title == "star wars":
            pairs.append(("what is star wars about", "star wars is about heroes in space"))
        if title == "jurassic park":
            pairs.append(
                ("what is jurassic park about", "jurassic park is about dinosaurs")
            )
    return pairs


def china_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in CHINA_TOPICS:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append((f"is {name} related to china", f"yes {name} is related to china"))
        pairs.append((f"i like {name}", f"{name} is wonderful"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in CHINA_CITIES:
            pairs.append((f"is {name} in china", f"yes {name} is in china"))
            pairs.append((f"where is {name}", f"{name} is in china"))
        if name in CHINA_FOOD:
            pairs.append((f"is {name} a chinese food", f"yes {name} is a chinese food"))
        if name in CHINA_FESTIVALS:
            pairs.append(
                (f"is {name} a chinese festival", f"yes {name} is a chinese festival")
            )
        if name in CHINA_LANDMARKS:
            pairs.append(
                (f"is {name} in china", f"yes {name} is a landmark in china")
            )
        if kind == "language":
            pairs.append((f"is {name} a language", f"yes {name} is a language"))
        if name == "beijing":
            pairs.append(
                ("what is the capital of china", "the capital of china is beijing")
            )
        if name == "great wall":
            pairs.append(
                ("where is the great wall", "the great wall is in china")
            )
        if name == "panda":
            pairs.append(("where do pandas live", "pandas live in china"))
        if name == "chinese new year":
            pairs.append(
                (
                    "when is chinese new year",
                    "chinese new year is at the start of the lunar year",
                )
            )
        if name == "dumpling":
            pairs.append(("are dumplings popular in china", "yes dumplings are popular in china"))
    return pairs


def burmese_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in BURMESE_TOPICS:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append(
            (f"is {name} related to myanmar", f"yes {name} is related to myanmar")
        )
        pairs.append((f"i like {name}", f"{name} is wonderful"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in BURMESE_CITIES:
            pairs.append((f"is {name} in myanmar", f"yes {name} is in myanmar"))
            pairs.append((f"where is {name}", f"{name} is in myanmar"))
        if name in BURMESE_FOOD:
            pairs.append(
                (f"is {name} a burmese food", f"yes {name} is a burmese food")
            )
        if name in BURMESE_FESTIVALS:
            pairs.append(
                (
                    f"is {name} a burmese festival",
                    f"yes {name} is a burmese festival",
                )
            )
        if name in BURMESE_LANDMARKS:
            pairs.append(
                (f"is {name} in myanmar", f"yes {name} is a landmark in myanmar")
            )
        if kind == "language":
            pairs.append((f"is {name} a language", f"yes {name} is a language"))
        if name == "myanmar":
            pairs.append(("what is myanmar also called", "myanmar is also called burma"))
        if name == "naypyidaw":
            pairs.append(
                (
                    "what is the capital of myanmar",
                    "the capital of myanmar is naypyidaw",
                )
            )
        if name == "mingalaba":
            pairs.append(
                (
                    "how do you say hello in burmese",
                    "hello in burmese is မင်္ဂလာပါ",
                )
            )
        if name == "mohinga":
            pairs.append(
                (
                    "is mohinga popular in myanmar",
                    "yes mohinga is popular in myanmar",
                )
            )
        if name == "thingyan":
            pairs.append(
                (
                    "what happens in thingyan",
                    "people splash water and celebrate in thingyan",
                )
            )
        if name == "shwedagon pagoda":
            pairs.append(
                (
                    "where is shwedagon pagoda",
                    "shwedagon pagoda is in yangon",
                )
            )
    return pairs


def robotics_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in ROBOTICS:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append((f"is {name} about robotics", f"yes {name} is about robotics"))
        pairs.append((f"i like {name}", f"{name} is useful in robotics"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in ROBOT_PARTS:
            pairs.append((f"is {name} a robot part", f"yes {name} is a robot part"))
        if name in ROBOT_SKILLS:
            pairs.append((f"is {name} a robot skill", f"yes {name} is a robot skill"))
        if name in ROBOT_TYPES:
            pairs.append((f"is {name} a robot type", f"yes {name} is a robot type"))
        if kind == "sensor":
            pairs.append((f"is {name} a sensor", f"yes {name} is a sensor"))
        if name == "robot":
            pairs.append(
                ("what does a robot need", "a robot needs sensors actuators and a controller")
            )
        if name == "sensor":
            pairs.append(("what do sensors do", "sensors help a robot sense the world"))
        if name == "actuator":
            pairs.append(("what do actuators do", "actuators help a robot move"))
        if name == "drone":
            pairs.append(("can a drone fly", "yes a drone is a flying robot"))
        if name == "ros":
            pairs.append(("is ros used in robotics", "yes ros is used in robotics"))
        if name == "pid control":
            pairs.append(
                (
                    "what is pid control for",
                    "pid control helps keep robot motion stable",
                )
            )
    return pairs


def programming_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in PROGRAMMING:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append(
            (f"is {name} about programming", f"yes {name} is about programming")
        )
        pairs.append((f"i like {name}", f"{name} is useful for programming"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in PROG_LANGUAGES:
            pairs.append(
                (
                    f"is {name} a programming language",
                    f"yes {name} is a programming language",
                )
            )
        if name in PROG_CONCEPTS:
            pairs.append(
                (f"is {name} a programming concept", f"yes {name} is a programming concept")
            )
        if name in PROG_TOOLS:
            pairs.append(
                (f"is {name} a programming tool", f"yes {name} is a programming tool")
            )
        if kind == "language":
            pairs.append((f"can i build apps with {name}", f"yes you can build apps with {name}"))
        if name == "python language":
            pairs.append(
                (
                    "is python good for beginners",
                    "yes python is good for beginners",
                )
            )
        if name == "git":
            pairs.append(("what does git do", "git tracks changes in your code"))
        if name == "function":
            pairs.append(
                (
                    "why use functions",
                    "functions help reuse code and keep programs clean",
                )
            )
        if name == "loop":
            pairs.append(("why use loops", "loops help repeat work without copying code"))
        if name == "algorithm":
            pairs.append(
                (
                    "why are algorithms important",
                    "algorithms help solve problems step by step",
                )
            )
        if name == "debugging":
            pairs.append(
                (
                    "how do i debug code",
                    "read the error and test the code step by step",
                )
            )
    return pairs


def database_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in DATABASES:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append((f"is {name} about databases", f"yes {name} is about databases"))
        pairs.append((f"i like {name}", f"{name} is useful in databases"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in DB_CORE:
            pairs.append((f"is {name} a database concept", f"yes {name} is a database concept"))
        if name in DB_COMMANDS:
            pairs.append((f"is {name} a sql command", f"yes {name} is a sql command"))
        if name in DB_TYPES:
            pairs.append((f"is {name} a database type", f"yes {name} is a database type"))
        if name in DB_TOOLS:
            pairs.append((f"is {name} a database tool", f"yes {name} is a database tool"))
        if kind == "command":
            pairs.append((f"what does {name} do", f"{name} is {desc}"))
        if name == "database":
            pairs.append(
                (
                    "what does a database store",
                    "a database stores structured data",
                )
            )
        if name == "sql":
            pairs.append(
                (
                    "what is sql used for",
                    "sql is used to read and change database data",
                )
            )
        if name == "table":
            pairs.append(
                (
                    "what is inside a table",
                    "a table has rows and columns",
                )
            )
        if name == "primary key":
            pairs.append(
                (
                    "why use a primary key",
                    "a primary key uniquely identifies each row",
                )
            )
        if name == "join":
            pairs.append(
                (
                    "why use a join",
                    "a join combines related data from two tables",
                )
            )
        if name == "index":
            pairs.append(
                (
                    "why use an index",
                    "an index makes finding rows faster",
                )
            )
        if name == "transaction":
            pairs.append(
                (
                    "why use a transaction",
                    "a transaction keeps related changes safe together",
                )
            )
        if name == "nosql":
            pairs.append(
                (
                    "when use nosql",
                    "use nosql when data does not fit well in tables",
                )
            )
        if name == "postgresql":
            pairs.append(
                (
                    "is postgresql a relational database",
                    "yes postgresql is a relational database",
                )
            )
        if name == "mongodb":
            pairs.append(
                (
                    "is mongodb a document database",
                    "yes mongodb is a document database",
                )
            )
        if name == "redis":
            pairs.append(
                (
                    "is redis good for caching",
                    "yes redis is often used as a cache",
                )
            )
        if name == "crud":
            pairs.append(
                (
                    "what does crud stand for",
                    "crud stands for create read update and delete",
                )
            )
    return pairs


def food_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in FOODS:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append((f"is {name} about food", f"yes {name} is about food"))
        pairs.append((f"i like {name}", f"{name} is delicious"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in FOOD_MEALS:
            pairs.append((f"is {name} a meal", f"yes {name} is a meal"))
        if name in FOOD_FRUITS:
            pairs.append((f"is {name} a fruit", f"yes {name} is a fruit"))
        if name in FOOD_VEGETABLES:
            pairs.append((f"is {name} a vegetable", f"yes {name} is a vegetable"))
        if name in FOOD_DISHES:
            pairs.append((f"is {name} a dish", f"yes {name} is a dish"))
        if name in FOOD_DRINKS:
            pairs.append((f"is {name} a drink", f"yes {name} is a drink"))
        if name in FOOD_DESSERTS:
            pairs.append((f"is {name} a dessert", f"yes {name} is a dessert"))
        if name == "pizza":
            pairs.append(("is pizza popular", "yes pizza is popular in many countries"))
        if name == "sushi":
            pairs.append(("where is sushi from", "sushi is from japan"))
        if name == "rice":
            pairs.append(("is rice common in asia", "yes rice is common in asia"))
        if name == "water drink":
            pairs.append(("should i drink water", "yes you should drink water every day"))
        if name == "healthy food":
            pairs.append(
                (
                    "what makes food healthy",
                    "vegetables fruits and less sugar make food healthier",
                )
            )
        if name == "cooking":
            pairs.append(("can i learn cooking", "yes you can learn cooking with practice"))
    return pairs


def medical_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in MEDICAL:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append((f"is {name} about medicine", f"yes {name} is about medicine"))
        pairs.append((f"i want to learn about {name}", f"{name} is useful to learn"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in MED_PEOPLE:
            pairs.append((f"is {name} a medical person", f"yes {name} is a medical person"))
        if name in MED_PLACES:
            pairs.append((f"is {name} a medical place", f"yes {name} is a medical place"))
        if name in MED_SYMPTOMS:
            pairs.append((f"is {name} a symptom", f"yes {name} can be a health symptom"))
        if name in MED_HABITS:
            pairs.append((f"does {name} help health", f"yes {name} helps health"))
        if name in MED_TOOLS:
            pairs.append((f"is {name} a medical tool", f"yes {name} is a medical tool"))
        if name == "doctor":
            pairs.append(
                (
                    "when should i see a doctor",
                    "see a doctor if pain or illness is strong or lasting",
                )
            )
        if name == "hand washing":
            pairs.append(("why wash hands", "washing hands helps stop germs"))
        if name == "first aid":
            pairs.append(
                (
                    "what is first aid for",
                    "first aid helps before professional care arrives",
                )
            )
        if name == "hospital":
            pairs.append(
                (
                    "what happens in a hospital",
                    "doctors and nurses care for sick people in a hospital",
                )
            )
        if name == "health":
            pairs.append(
                (
                    "how can i stay healthy",
                    "sleep well exercise eat healthy food and wash hands",
                )
            )
    return pairs


def math_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in MATH:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append((f"is {name} about math", f"yes {name} is about math"))
        pairs.append((f"i like {name}", f"{name} is useful in math"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in MATH_OPS:
            pairs.append((f"is {name} a math operation", f"yes {name} is a math operation"))
        if name in MATH_SHAPES:
            pairs.append((f"is {name} a shape", f"yes {name} is a shape"))
        if name in MATH_RESULTS:
            pairs.append(
                (f"is {name} a math result", f"yes {name} is a result in math")
            )
        if name in MATH_FIELDS:
            pairs.append((f"is {name} a math field", f"yes {name} is a math field"))
        if name == "addition":
            pairs.append(("what is 2 plus 2", "2 plus 2 equals 4"))
            pairs.append(("what is 5 plus 3", "5 plus 3 equals 8"))
        if name == "subtraction":
            pairs.append(("what is 10 minus 4", "10 minus 4 equals 6"))
        if name == "multiplication":
            pairs.append(("what is 3 times 4", "3 times 4 equals 12"))
        if name == "division":
            pairs.append(("what is 8 divided by 2", "8 divided by 2 equals 4"))
        if name == "even number":
            pairs.append(("is 8 an even number", "yes 8 is an even number"))
        if name == "odd number":
            pairs.append(("is 7 an odd number", "yes 7 is an odd number"))
        if name == "triangle":
            pairs.append(("how many sides does a triangle have", "a triangle has 3 sides"))
        if name == "square":
            pairs.append(("how many sides does a square have", "a square has 4 sides"))
        if name == "zero":
            pairs.append(("what does zero mean", "zero means nothing"))
    return pairs


def disease_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in DISEASES:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append((f"is {name} about disease", f"yes {name} is about disease"))
        pairs.append((f"i want to learn about {name}", f"{name} is useful to learn"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in DISEASE_INFECTIOUS:
            pairs.append(
                (
                    f"is {name} infectious",
                    f"yes {name} can be an infectious disease topic",
                )
            )
        if name in DISEASE_CHRONIC:
            pairs.append(
                (f"is {name} long term", f"yes {name} can be a long term disease topic")
            )
        if name in DISEASE_PREVENTION:
            pairs.append(
                (f"does {name} help stop disease", f"yes {name} helps stop disease spread")
            )
        if name in DISEASE_CAUSES:
            pairs.append(
                (f"can {name} cause illness", f"yes {name} can be linked to illness")
            )
        if name == "disease":
            pairs.append(
                (
                    "what should i do if i have a disease",
                    "rest and see a doctor for proper advice",
                )
            )
        if name == "prevention":
            pairs.append(
                (
                    "how can i prevent disease",
                    "wash hands get vaccines sleep well and see a doctor when needed",
                )
            )
        if name == "malaria":
            pairs.append(
                ("how does malaria spread", "malaria can spread by some mosquito bites")
            )
        if name == "transmission":
            pairs.append(
                (
                    "how do diseases spread",
                    "some diseases spread by germs coughs touch or mosquitoes",
                )
            )
        if name == "covid":
            pairs.append(
                (
                    "is covid infectious",
                    "yes covid is an infectious viral disease",
                )
            )
    return pairs


def social_media_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, kind, desc, related in SOCIAL_MEDIA:
        pairs.append((f"what is {name}", f"{name} is {desc}"))
        pairs.append((f"tell me about {name}", f"{name} is {desc}"))
        pairs.append(
            (f"is {name} about social media", f"yes {name} is about social media")
        )
        pairs.append((f"i like {name}", f"{name} is useful on social media"))
        if related:
            pairs.append((f"what is {name} related to", f"{name} is related to {related}"))
        if name in SOCIAL_PLATFORMS:
            pairs.append(
                (f"is {name} a social media app", f"yes {name} is a social media app")
            )
        if name in SOCIAL_ACTIONS:
            pairs.append(
                (f"is {name} a social media action", f"yes {name} is a social media action")
            )
        if name in SOCIAL_SAFETY:
            pairs.append(
                (f"is {name} about online safety", f"yes {name} is about online safety")
            )
        if name in SOCIAL_CONTENT:
            pairs.append(
                (f"is {name} social media content", f"yes {name} is social media content")
            )
        if name == "social media":
            pairs.append(
                (
                    "how can i stay safe on social media",
                    "use strong passwords and do not share private information",
                )
            )
        if name == "privacy":
            pairs.append(
                (
                    "why is privacy important",
                    "privacy helps keep your personal information safer",
                )
            )
        if name == "fake news":
            pairs.append(
                (
                    "how do i spot fake news",
                    "fact check before you share and read more than the title",
                )
            )
        if name == "scam message":
            pairs.append(
                (
                    "what should i do about a scam message",
                    "do not click strange links and report the message",
                )
            )
        if name == "healthy use":
            pairs.append(
                (
                    "how can i use social media in a healthy way",
                    "limit screen time and take breaks from apps",
                )
            )
    return pairs


def chinese_translation_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for english, pinyin, chinese in CHINESE_TRANSLATIONS:
        # Prefer Chinese characters (汉字) as the main answer.
        pairs.append(
            (
                f"how do you say {english} in chinese",
                f"{english} in chinese is {chinese}",
            )
        )
        pairs.append(
            (
                f"translate {english} to chinese",
                f"{english} in chinese is {chinese}",
            )
        )
        pairs.append(
            (
                f"what is {english} in chinese",
                f"{english} in chinese is {chinese}",
            )
        )
        pairs.append(
            (
                f"what is the chinese word for {english}",
                f"the chinese word for {english} is {chinese}",
            )
        )
        pairs.append(
            (
                f"how do you write {english} in chinese",
                f"{english} is written as {chinese}",
            )
        )
        pairs.append(
            (
                f"what does {chinese} mean",
                f"{chinese} means {english}",
            )
        )
        pairs.append(
            (
                f"what does {chinese} mean in english",
                f"{chinese} means {english} in english",
            )
        )
        pairs.append(
            (
                f"translate {chinese} to english",
                f"{chinese} in english is {english}",
            )
        )
        pairs.append(
            (
                f"what does {pinyin} mean",
                f"{pinyin} is {chinese} and means {english}",
            )
        )
        pairs.append(
            (
                f"translate {pinyin} to english",
                f"{pinyin} is {chinese} and means {english}",
            )
        )
        pairs.append(
            (
                f"what is the pinyin for {english}",
                f"the pinyin for {chinese} is {pinyin}",
            )
        )
        pairs.append(
            (
                f"how do you say {english} in pinyin",
                f"{english} in pinyin is {pinyin} and the chinese word is {chinese}",
            )
        )
    # general translation help
    pairs.append(
        (
            "i want to learn chinese",
            "learning chinese words is useful",
        )
    )
    pairs.append(
        (
            "help me translate to chinese",
            "tell me an english word and i will give the chinese word",
        )
    )
    pairs.append(
        (
            "what is pinyin",
            "pinyin is the latin spelling of chinese sounds",
        )
    )
    pairs.append(
        (
            "what is chinese translation",
            "chinese translation changes english words into chinese words",
        )
    )
    pairs.append(
        (
            "tell me a chinese translation",
            "hello in chinese is 你好",
        )
    )
    pairs.append(
        (
            "give me a chinese word",
            "你好 is a chinese word that means hello",
        )
    )
    return pairs


def chinese_domain_templates() -> list[tuple[str, str]]:
    """Chinese Q&A for food, medical, math, disease, social media, and all domains."""
    pairs: list[tuple[str, str]] = []
    by_domain: dict[str, list[str]] = {}
    for name, domain, desc in CHINESE_DOMAIN:
        by_domain.setdefault(domain, []).append(name)
        pairs.append((f"什么是{name}", f"{name}是{desc}"))
        pairs.append((f"{name}是什么", f"{name}是{desc}"))
        pairs.append((f"告诉我{name}", f"{name}是{desc}"))
        pairs.append((f"介绍一下{name}", f"{name}是{desc}"))
        pairs.append((f"我喜欢{name}", f"{name}很好"))
        pairs.append((f"{name}属于什么", f"{name}属于{domain}"))
        pairs.append((f"{name}是关于{domain}吗", f"是的{name}是关于{domain}"))
        pairs.append((f"我想了解{name}", f"{name}是{desc}"))
    for domain, names in by_domain.items():
        sample = names[0]
        pairs.append((f"什么是{domain}", f"{domain}是一个知识领域"))
        pairs.append((f"说出一个{domain}", f"{sample}是{domain}"))
        pairs.append((f"举一个{domain}的例子", f"{sample}是{domain}的例子"))
        pairs.append((f"我想学{domain}", f"学习{domain}很有用"))
        pairs.append((f"给我讲{domain}", f"{domain}里有很多内容比如{sample}"))
    # domain-specific extras
    pairs.extend(
        [
            ("说出一种食物", "饺子是一种食物"),
            ("什么食物好吃", "饺子很好吃"),
            ("我饿了", "可以去吃饭"),
            ("应该喝水吗", "是的每天应该喝水"),
            ("生病了怎么办", "请去看医生"),
            ("如何保持健康", "睡觉运动吃饭洗手"),
            ("什么时候看医生", "疼痛或不舒服持续时请看医生"),
            ("一加一等于几", "一加一等于二"),
            ("二加二等于几", "二加二等于四"),
            ("五减三等于几", "五减三等于二"),
            ("三角形有几条边", "三角形有三条边"),
            ("正方形有几条边", "正方形有四条边"),
            ("如何预防疾病", "洗手打疫苗好好休息"),
            ("疾病会传染吗", "有些疾病会传染"),
            ("流感是传染病吗", "是的流感是传染病"),
            ("如何安全使用社交媒体", "用强密码不要分享隐私"),
            ("什么是假新闻", "假新闻是虚假的信息"),
            ("收到诈骗消息怎么办", "不要点奇怪链接并举报"),
            ("猫会飞吗", "猫不会飞"),
            ("鸟会飞吗", "鸟会飞"),
            ("鱼会游泳吗", "鱼会游泳"),
            ("电脑用来做什么", "电脑运行程序和存储数据"),
            ("什么是编程", "编程是给电脑写指令"),
            ("北京是首都吗", "是的北京是中国的首都"),
            ("熊猫在哪里", "熊猫在中国"),
        ]
    )
    return pairs


def chinese_chat_templates() -> list[tuple[str, str]]:
    """Native Chinese conversations (user/bot both in Chinese)."""
    pairs: list[tuple[str, str]] = list(CHINESE_CHAT)
    # Mirror English↔Chinese prompts in Chinese form
    for english, pinyin, chinese in CHINESE_TRANSLATIONS:
        pairs.append((f"{english} 用中文怎么说", chinese))
        pairs.append((f"{chinese}是什么意思", f"{chinese} means {english}"))
        pairs.append((f"如何说 {english}", f"{english} 的中文是 {chinese}"))
    pairs.extend(chinese_domain_templates())
    return pairs


def burmese_translation_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for english, roman, burmese in BURMESE_TRANSLATIONS:
        pairs.append(
            (
                f"how do you say {english} in burmese",
                f"{english} in burmese is {burmese}",
            )
        )
        pairs.append(
            (
                f"translate {english} to burmese",
                f"{english} in burmese is {burmese}",
            )
        )
        pairs.append(
            (
                f"what is {english} in burmese",
                f"{english} in burmese is {burmese}",
            )
        )
        pairs.append(
            (
                f"what is the burmese word for {english}",
                f"the burmese word for {english} is {burmese}",
            )
        )
        pairs.append((f"what does {burmese} mean", f"{burmese} means {english}"))
        pairs.append(
            (
                f"what does {burmese} mean in english",
                f"{burmese} means {english} in english",
            )
        )
        pairs.append(
            (
                f"translate {burmese} to english",
                f"{burmese} in english is {english}",
            )
        )
        pairs.append(
            (
                f"what does {roman} mean",
                f"{roman} is {burmese} and means {english}",
            )
        )
    pairs.extend(
        [
            ("i want to learn burmese", "learning burmese words is useful"),
            ("help me translate to burmese", "tell me an english word and i will give the burmese word"),
            ("tell me a burmese translation", "hello in burmese is မင်္ဂလာပါ"),
            ("give me a burmese word", "မင်္ဂလာပါ is a burmese word that means hello"),
            ("do you speak burmese", "yes i can chat in simple burmese"),
        ]
    )
    return pairs


def burmese_domain_templates() -> list[tuple[str, str]]:
    """Burmese Q&A for food, medical, math, disease, social media, and all domains."""
    pairs: list[tuple[str, str]] = []
    by_domain: dict[str, list[str]] = {}
    for name, domain, desc in BURMESE_DOMAIN:
        by_domain.setdefault(domain, []).append(name)
        pairs.append((f"{name} ဆိုတာဘာလဲ", f"{name} က {desc}"))
        pairs.append((f"{name} ဘာလဲ", f"{name} က {desc}"))
        pairs.append((f"{name} ကို ပြောပြပါ", f"{name} က {desc}"))
        pairs.append((f"ကျွန်တော် {name} ကြိုက်တယ်", f"{name} က ကောင်းပါတယ်"))
        pairs.append((f"{name} က ဘာနဲ့ သက်ဆိုင်လဲ", f"{name} က {domain} နဲ့ သက်ဆိုင်တယ်"))
        pairs.append((f"{name} က {domain} လား", f"ဟုတ်ပါတယ် {name} က {domain} ပါ"))
    for domain, names in by_domain.items():
        sample = names[0]
        pairs.append((f"{domain} ဆိုတာဘာလဲ", f"{domain} က ဗဟုသုတ တစ်ခုပါ"))
        pairs.append((f"{domain} တစ်ခု ပြောပါ", f"{sample} က {domain} ပါ"))
        pairs.append((f"{domain} ဥပမာ ပေးပါ", f"{sample} က {domain} ဥပမာပါ"))
        pairs.append((f"{domain} သင်ချင်တယ်", f"{domain} သင်ရတာ အသုံးဝင်တယ်"))
    pairs.extend(
        [
            ("အစားအစာ တစ်ခု ပြောပါ", "မုန့်ဟင်းခါး က အစားအစာပါ"),
            ("ဘာစားရမလဲ", "ထမင်း စားနိုင်ပါတယ်"),
            ("ရေ သောက်သင့်လား", "ဟုတ်ပါတယ် နေ့စဉ် ရေ သောက်သင့်တယ်"),
            ("နေမကောင်းရင် ဘာလုပ်မလဲ", "ဆရာဝန် ပြပါ"),
            ("ကျန်းမာအောင် ဘယ်လိုနေမလဲ", "အိပ်ရေး ကောင်းအောင် နေပါ အားကစားလုပ်ပါ"),
            ("တစ် ပေါင်း တစ် ဘယ်လောက်လဲ", "တစ် ပေါင်း တစ် က နှစ်"),
            ("နှစ် ပေါင်း နှစ် ဘယ်လောက်လဲ", "နှစ် ပေါင်း နှစ် က လေး"),
            ("တြိဂံ ဘေး ဘယ်နှစ်ဘက်လဲ", "တြိဂံ က ဘေး သုံးဘက် ရှိတယ်"),
            ("ရောဂါ ဘယ်လို ကာကွယ်မလဲ", "လက်ဆေးပါ ကာကွယ်ဆေး ထိုးပါ အနားယူပါ"),
            ("တုပ်ကွေး ကူးစက်နိုင်လား", "ဟုတ်ပါတယ် တုပ်ကွေး ကူးစက်နိုင်တယ်"),
            ("လူမှုကွန်ရက် လုံခြုံအောင် ဘယ်လိုသုံးမလဲ", "စကားဝှက် ခိုင်အောင် သုံးပါ ကိုယ်ရေး မမျှဝေပါ"),
            ("သတင်းအတု ဆိုတာဘာလဲ", "သတင်းအတု က မမှန်သော သတင်းပါ"),
            ("ကြောင် ပျံနိုင်လား", "ကြောင် မပျံနိုင်ဘူး"),
            ("ငှက် ပျံနိုင်လား", "ငှက် ပျံနိုင်တယ်"),
            ("ကွန်ပျူတာ ဘာလုပ်သလဲ", "ကွန်ပျူတာ က ပရိုဂရမ် လည်ပြီး ဒေတာ သိမ်းတယ်"),
            ("နေပြည်တော် က မြို့တော် လား", "ဟုတ်ပါတယ် နေပြည်တော် က မြန်မာ မြို့တော်ပါ"),
        ]
    )
    return pairs


def burmese_chat_templates() -> list[tuple[str, str]]:
    """Native Burmese conversations + translation + domain Q&A."""
    pairs: list[tuple[str, str]] = list(BURMESE_CHAT)
    for english, roman, burmese in BURMESE_TRANSLATIONS:
        pairs.append((f"{english} ကို မြန်မာလို ဘယ်လိုပြောလဲ", burmese))
        pairs.append((f"{burmese} ဆိုတာဘာလဲ", f"{burmese} means {english}"))
        pairs.append((f"{english} ကို မြန်မာလို ဘာသာပြန်ပါ", burmese))
    pairs.extend(burmese_domain_templates())
    return pairs


def format_turn(user: str, bot: str) -> str:
    return f"user : {user} bot : {bot}"


def main() -> None:
    out = Path(__file__).resolve().parent / "chat-train.txt"
    lines: list[str] = []

    all_templates = (
        TEMPLATES
        + animal_templates()
        + computer_templates()
        + biology_templates()
        + country_templates()
        + movie_templates()
        + china_templates()
        + burmese_templates()
        + robotics_templates()
        + programming_templates()
        + database_templates()
        + food_templates()
        + medical_templates()
        + math_templates()
        + disease_templates()
        + social_media_templates()
        + chinese_translation_templates()
        + chinese_chat_templates()
        + chinese_domain_templates()
        + burmese_translation_templates()
        + burmese_chat_templates()
        + burmese_domain_templates()
    )

    for _ in range(50):
        for user, bot in all_templates:
            lines.append(format_turn(user, bot))

    animal_only = animal_templates()
    for _ in range(40):
        random.shuffle(animal_only)
        for user, bot in animal_only:
            lines.append(format_turn(user, bot))

    computer_only = computer_templates()
    for _ in range(40):
        random.shuffle(computer_only)
        for user, bot in computer_only:
            lines.append(format_turn(user, bot))

    biology_only = biology_templates()
    for _ in range(40):
        random.shuffle(biology_only)
        for user, bot in biology_only:
            lines.append(format_turn(user, bot))

    country_only = country_templates()
    for _ in range(40):
        random.shuffle(country_only)
        for user, bot in country_only:
            lines.append(format_turn(user, bot))

    movie_only = movie_templates()
    for _ in range(40):
        random.shuffle(movie_only)
        for user, bot in movie_only:
            lines.append(format_turn(user, bot))

    china_only = china_templates()
    for _ in range(40):
        random.shuffle(china_only)
        for user, bot in china_only:
            lines.append(format_turn(user, bot))

    burmese_only = burmese_templates()
    for _ in range(40):
        random.shuffle(burmese_only)
        for user, bot in burmese_only:
            lines.append(format_turn(user, bot))

    robotics_only = robotics_templates()
    for _ in range(40):
        random.shuffle(robotics_only)
        for user, bot in robotics_only:
            lines.append(format_turn(user, bot))

    programming_only = programming_templates()
    for _ in range(40):
        random.shuffle(programming_only)
        for user, bot in programming_only:
            lines.append(format_turn(user, bot))

    database_only = database_templates()
    for _ in range(40):
        random.shuffle(database_only)
        for user, bot in database_only:
            lines.append(format_turn(user, bot))

    food_only = food_templates()
    for _ in range(40):
        random.shuffle(food_only)
        for user, bot in food_only:
            lines.append(format_turn(user, bot))

    medical_only = medical_templates()
    for _ in range(40):
        random.shuffle(medical_only)
        for user, bot in medical_only:
            lines.append(format_turn(user, bot))

    math_only = math_templates()
    for _ in range(40):
        random.shuffle(math_only)
        for user, bot in math_only:
            lines.append(format_turn(user, bot))

    disease_only = disease_templates()
    for _ in range(40):
        random.shuffle(disease_only)
        for user, bot in disease_only:
            lines.append(format_turn(user, bot))

    social_only = social_media_templates()
    for _ in range(40):
        random.shuffle(social_only)
        for user, bot in social_only:
            lines.append(format_turn(user, bot))

    chinese_only = chinese_translation_templates()
    for _ in range(40):
        random.shuffle(chinese_only)
        for user, bot in chinese_only:
            lines.append(format_turn(user, bot))

    chinese_chat_only = chinese_chat_templates()
    for _ in range(50):
        random.shuffle(chinese_chat_only)
        for user, bot in chinese_chat_only:
            lines.append(format_turn(user, bot))

    chinese_domain_only = chinese_domain_templates()
    for _ in range(50):
        random.shuffle(chinese_domain_only)
        for user, bot in chinese_domain_only:
            lines.append(format_turn(user, bot))

    burmese_zh_only = burmese_translation_templates()
    for _ in range(40):
        random.shuffle(burmese_zh_only)
        for user, bot in burmese_zh_only:
            lines.append(format_turn(user, bot))

    burmese_chat_only = burmese_chat_templates()
    for _ in range(50):
        random.shuffle(burmese_chat_only)
        for user, bot in burmese_chat_only:
            lines.append(format_turn(user, bot))

    burmese_domain_only = burmese_domain_templates()
    for _ in range(50):
        random.shuffle(burmese_domain_only)
        for user, bot in burmese_domain_only:
            lines.append(format_turn(user, bot))

    multi = [
        "user : hello bot : hi there user : how are you bot : i am fine thanks",
        "user : hi bot : hello how can i help user : what is your name bot : i am quan ai",
        "user : hey bot : hey what do you need user : tell me a joke bot : why did the bird sing because it liked the song",
        "user : good morning bot : good morning how are you user : i like cats bot : cats are cute animals",
        "user : who are you bot : i am quan ai user : thank you bot : you are welcome",
        "user : what can you do bot : i am quan ai and i can chat with simple words user : bye bot : goodbye see you later",
        "user : what are you bot : i am quan ai a small chat model user : are you quan ai bot : yes i am quan ai",
        "user : tell me your name bot : my name is quan ai user : introduce yourself bot : hi i am quan ai",
        "user : are you chatgpt bot : no i am quan ai user : are you an ai bot : yes i am quan ai",
        "user : hello bot : hi there user : who are you bot : i am quan ai",
        "user : what is a cat bot : a cat is a small soft animal user : i like cats bot : cats are cute animals",
        "user : what is a dog bot : a dog is a friendly loyal animal user : do dogs fly bot : no dogs do not fly",
        "user : what is a bird bot : a bird is a animal that can fly user : do birds fly bot : yes birds can fly",
        "user : what is a fish bot : a fish is a animal that lives in water user : do fish swim bot : yes fish can swim",
        "user : name a farm animal bot : a cow is a farm animal user : what does a cow say bot : a cow says moo",
        "user : name a wild animal bot : a lion is a wild animal user : what is a lion bot : a lion is a big wild cat",
        "user : what animal can fly bot : a bird can fly user : what animal can swim bot : a fish can swim",
        "user : tell me about dogs bot : dogs are friendly loyal animal user : i like dogs bot : dogs are cute animals",
        "user : what is an elephant bot : an elephant is a very big animal user : i like elephants bot : elephants are cute animals",
        "user : where do birds live bot : birds live in trees and sky user : where do fish live bot : fish live in the water",
        "user : what is a whale bot : a whale is a very big ocean animal user : where do whales live bot : whales live in the ocean",
        "user : what is a penguin bot : a penguin is a bird that can swim user : do penguins swim bot : yes penguins can swim",
        "user : what is a panda bot : a panda is a soft black and white bear user : i like pandas bot : pandas are cute animals",
        "user : what is a giraffe bot : a giraffe is a tall wild animal user : name a wild animal bot : a lion is a wild animal",
        "user : what does a duck say bot : a duck says quack user : what does a sheep say bot : a sheep says baa",
        "user : what is a dolphin bot : a dolphin is a smart ocean animal user : do dolphins swim bot : yes dolphins can swim",
        "user : what is a kangaroo bot : a kangaroo is a animal that can jump far user : do kangaroos jump bot : yes kangaroos can jump",
        "user : tell me about cats bot : cats are small soft animal user : what does a cat say bot : a cat says meow",
        "user : what is a shark bot : a shark is a big ocean animal user : name an ocean animal bot : a whale is an ocean animal",
        "user : what is a zebra bot : a zebra is a wild animal with stripes user : what is a tiger bot : a tiger is a big striped cat",
        "user : what is an owl bot : an owl is a bird that flies at night user : do owls fly bot : yes owls can fly",
        "user : i like rabbits bot : rabbits are cute animals user : do rabbits jump bot : yes rabbits can jump",
        # computer multi-turn
        "user : what is a computer bot : a computer is a machine that runs programs user : name a computer part bot : a cpu is a computer part",
        "user : what is a cpu bot : a cpu is a brain of the computer user : what does the cpu do bot : the cpu runs instructions",
        "user : what is a gpu bot : a gpu is a chip that draws graphics user : what does the gpu do bot : the gpu draws graphics fast",
        "user : what is ram bot : a ram is a short term computer memory user : what does ram do bot : ram holds data while programs run",
        "user : what is a keyboard bot : a keyboard is a device used to type user : what is a keyboard for bot : a keyboard is for typing",
        "user : what is a computer mouse bot : a computer mouse is a device used to point and click user : what is a computer mouse for bot : a computer mouse is for clicking",
        "user : what is a monitor bot : a monitor is a screen that shows output user : is a monitor an output device bot : yes a monitor is an output device",
        "user : what is wifi bot : a wifi is a wireless internet connection user : how do i connect to wifi bot : use a router password to connect to wifi",
        "user : what is the internet bot : the internet is a network that connects computers user : what is a browser bot : a browser is a program used to open websites",
        "user : what is python bot : a python is a popular programming language user : is python a language bot : yes python is a programming language",
        "user : what is code bot : a code is a text that tells a computer what to do user : what is a bug in code bot : a bug is an error in a program",
        "user : what is a file bot : a file is a piece of stored data user : what is a folder bot : a folder is a place that holds files",
        "user : what is hardware bot : a hardware is a physical parts of a computer user : what is software bot : a software is a programs that run on a computer",
        "user : my computer is slow bot : close unused apps or add more ram user : thank you bot : you are welcome",
        "user : help me with my laptop bot : sure tell me what is wrong with your laptop user : it will not connect to wifi bot : use a router password to connect to wifi",
        "user : what stores files bot : a hard disk or ssd stores files user : what is an ssd bot : an ssd is a fast storage device",
        "user : what is a password bot : a password is a secret word used to log in user : should i share my password bot : no never share your password",
        "user : i like computers bot : computers are useful machines user : i like coding bot : coding is a fun skill",
        "user : what is a server bot : a server is a computer that serves data user : what is the cloud bot : the cloud is a remote computers that store data",
        "user : name an input device bot : a keyboard is an input device user : name an output device bot : a monitor is an output device",
        # biology multi-turn
        "user : what is biology bot : biology is the study of living things user : what is a cell bot : a cell is a basic unit of life",
        "user : what is dna bot : a dna is a molecule that carries genetic information user : what does dna do bot : dna carries genetic information",
        "user : what is a gene bot : a gene is a part of dna that controls a trait user : what is a gene related to bot : a gene is related to dna",
        "user : what is the heart bot : a heart is a organ that pumps blood user : what does the heart do bot : the heart pumps blood",
        "user : what is the brain bot : a brain is a organ that controls thinking user : what does the brain do bot : the brain controls thinking",
        "user : what is a lung bot : a lung is a organ that helps you breathe user : what do the lungs do bot : the lungs help you breathe",
        "user : what is a plant bot : a plant is a living thing that makes food from sunlight user : why do plants need sunlight bot : plants need sunlight for photosynthesis",
        "user : what is photosynthesis bot : a photosynthesis is a process plants use to make food user : what is photosynthesis for bot : photosynthesis helps plants make food",
        "user : what is a leaf bot : a leaf is a plant part that catches sunlight user : name a plant part bot : a leaf is a plant part",
        "user : what is oxygen bot : an oxygen is a gas that animals need to live user : why do we need oxygen bot : oxygen helps cells make energy",
        "user : what is an organ bot : an organ is a body part made of tissues user : name a body organ bot : the heart is a body organ",
        "user : what is a vaccine bot : a vaccine is a shot that helps the body learn to fight germs user : what does a vaccine do bot : a vaccine helps the body fight germs",
        "user : what is an ecosystem bot : an ecosystem is a group of living things and their home user : what is a habitat bot : a habitat is a place where a living thing lives",
        "user : what is the food chain bot : the food chain shows who eats whom user : tell me a bio fact bot : every living thing is made of cells",
        "user : what is the nucleus bot : a nucleus is a control center of the cell user : is a nucleus part of a cell bot : yes a nucleus is part of a cell",
        "user : what is blood bot : a blood is a fluid that carries oxygen in the body user : what pumps blood bot : the heart pumps blood",
        "user : are plants living things bot : yes plants are living things user : are humans animals bot : yes humans are animals",
        "user : i like biology bot : biology is fun to learn user : what is the basic unit of life bot : the cell is the basic unit of life",
        "user : what is digestion bot : a digestion is a process that breaks down food user : what is a stomach bot : a stomach is a organ that helps digest food",
        "user : what is evolution bot : an evolution is a change in living things over time user : what is a fossil bot : a fossil is a old remains of a living thing",
        # country multi-turn
        "user : what is a country bot : a country is a land with its own government user : name a country bot : japan is a country",
        "user : where is myanmar bot : myanmar is in asia user : what is the capital of myanmar bot : the capital of myanmar is naypyidaw",
        "user : what is japan bot : japan is a country in asia user : what is the capital of japan bot : the capital of japan is tokyo",
        "user : what is china bot : china is a country in asia user : what language is used in china bot : chinese is used in china",
        "user : what is india bot : india is a country in asia user : what is the capital of india bot : the capital of india is new delhi",
        "user : what is thailand bot : thailand is a country in asia user : what is the capital of thailand bot : the capital of thailand is bangkok",
        "user : what is france bot : france is a country in europe user : what is famous in france bot : paris and the eiffel tower are famous in france",
        "user : what is germany bot : germany is a country in europe user : what is the capital of germany bot : the capital of germany is berlin",
        "user : what is italy bot : italy is a country in europe user : what is the capital of italy bot : the capital of italy is rome",
        "user : what is spain bot : spain is a country in europe user : what language is used in spain bot : spanish is used in spain",
        "user : what is the united kingdom bot : united kingdom is a country in europe user : what is the capital of united kingdom bot : the capital of united kingdom is london",
        "user : what is the united states bot : united states is a country in north america user : what is the capital of united states bot : the capital of united states is washington",
        "user : what is brazil bot : brazil is a country in south america user : what language is used in brazil bot : portuguese is used in brazil",
        "user : what is egypt bot : egypt is a country in africa user : what is famous in egypt bot : the pyramids are famous in egypt",
        "user : what is australia bot : australia is a country in oceania user : what is famous in australia bot : kangaroos are famous in australia",
        "user : name an asian country bot : japan is an asian country user : name a european country bot : france is a european country",
        "user : name an african country bot : egypt is an african country user : name an american country bot : brazil is an american country",
        "user : how many continents are there bot : there are seven continents user : what is a continent bot : a continent is a very large area of land",
        "user : i like geography bot : geography is fun to learn user : tell me a country fact bot : every country has a capital city",
        "user : what is korea bot : korea is a country in asia user : what is the capital of korea bot : the capital of korea is seoul",
        # movie multi-turn
        "user : what is a movie bot : a movie is a story shown with moving pictures user : name a movie bot : toy story is a movie",
        "user : what is toy story bot : toy story is a animation movie user : what is toy story about bot : toy story is about toys that come to life",
        "user : what is frozen bot : frozen is a animation movie user : who is elsa bot : elsa is a queen with ice powers in frozen",
        "user : what is finding nemo bot : finding nemo is a animation movie user : tell me about finding nemo bot : finding nemo is about a fish looks for his son",
        "user : what is spider man bot : spider man is a action movie user : is spider man an action movie bot : yes spider man is an action movie",
        "user : what is star wars bot : star wars is a sci fi movie user : what is star wars about bot : star wars is about heroes in space",
        "user : what is harry potter bot : harry potter is a fantasy movie user : who is harry potter bot : harry potter is a boy who learns magic",
        "user : what is jurassic park bot : jurassic park is a adventure movie user : what is jurassic park about bot : jurassic park is about dinosaurs",
        "user : what is the matrix bot : the matrix is a sci fi movie user : tell me about the matrix bot : the matrix is about people live inside a computer world",
        "user : what is titanic bot : titanic is a drama movie user : tell me about titanic bot : titanic is about a ship sinks in the ocean",
        "user : name an animation movie bot : frozen is an animation movie user : name an action movie bot : spider man is an action movie",
        "user : name a sci fi movie bot : star wars is a sci fi movie user : recommend a movie bot : you can watch toy story",
        "user : i like movies bot : movies are fun to watch user : i like animation bot : animation movies are fun for all ages",
        "user : what is a cinema bot : a cinema is a place to watch movies on a big screen user : where can i watch a movie bot : you can watch a movie in a cinema or at home",
        "user : what is shrek bot : shrek is a animation movie user : tell me about shrek bot : shrek is about an ogre goes on a funny trip",
        "user : what is moana bot : moana is a animation movie user : tell me about moana bot : moana is about a girl sails across the ocean",
        "user : what is iron man bot : iron man is a action movie user : what is avengers bot : avengers is a action movie",
        "user : what is coco bot : coco is a animation movie user : what is up bot : up is a animation movie",
        "user : what movie has dinosaurs bot : jurassic park has dinosaurs user : what movie has magic bot : harry potter has magic",
        "user : tell me a movie fact bot : movies tell stories with pictures and sound user : what is an actor bot : an actor plays a person in a movie",
        # china multi-turn
        "user : what is china bot : china is a large country in asia user : what is the capital of china bot : the capital of china is beijing",
        "user : where is china bot : china is in asia user : what language is used in china bot : chinese is used in china",
        "user : what is beijing bot : beijing is the capital city of china user : what is shanghai bot : shanghai is a big city in china",
        "user : what is the great wall bot : the great wall is a long wall built in china user : where is the great wall bot : the great wall is in china",
        "user : what is famous in china bot : the great wall is famous in china user : tell me a china fact bot : china has a very long history",
        "user : what is chinese new year bot : chinese new year is the biggest festival in china user : how do you say hello in chinese bot : hello in chinese is 你好",
        "user : name a chinese food bot : dumplings are a chinese food user : are dumplings popular in china bot : yes dumplings are popular in china",
        "user : what is hot pot bot : hot pot is a popular chinese shared soup meal user : i like chinese food bot : chinese food is delicious",
        "user : where do pandas live bot : pandas live in china user : what is chengdu bot : chengdu is a city famous for pandas",
        "user : what is the forbidden city bot : the forbidden city is an old palace in beijing user : is beijing in china bot : yes beijing is in china",
        "user : what is the terracotta army bot : the terracotta army is old clay soldier statues in xian user : what is xian bot : xian is a city famous for the terracotta army",
        "user : what is mid autumn festival bot : mid autumn festival is a festival with moon cakes user : what is a moon cake bot : moon cake is a sweet cake for mid autumn festival",
        "user : what is kung fu bot : kung fu is a traditional chinese martial art user : what is tai chi bot : tai chi is a slow chinese exercise",
        "user : what is the yangtze river bot : the yangtze river is the longest river in china user : what is the yellow river bot : the yellow river is an important river in china",
        "user : name a city in china bot : shanghai is a city in china user : what is shenzhen bot : shenzhen is a modern city in south china",
        "user : what is a red envelope bot : a red envelope is a red packet with money for new year user : i like china bot : china is a great country",
        "user : what is mandarin bot : mandarin is a common chinese language user : is chinese a language bot : yes chinese is a language",
        "user : what is west lake bot : west lake is a beautiful lake in hangzhou user : what is hangzhou bot : hangzhou is a city famous for west lake",
        "user : what is dragon boat festival bot : dragon boat festival is a festival with dragon boat races user : what is zongzi bot : zongzi is a sticky rice food for dragon boat festival",
        "user : what is confucius bot : confucius is a famous teacher from ancient china user : what is the silk road bot : the silk road is an old trade path from china",
        # myanmar / burmese multi-turn
        "user : what is myanmar bot : myanmar is a country in southeast asia user : what is the capital of myanmar bot : the capital of myanmar is naypyidaw",
        "user : what is burma bot : burma is another name for myanmar user : where is myanmar bot : myanmar is in southeast asia",
        "user : what language is used in myanmar bot : burmese is used in myanmar user : how do you say hello in burmese bot : hello in burmese is မင်္ဂလာပါ",
        "user : name a city in myanmar bot : yangon is a city in myanmar user : what is yangon bot : yangon is the largest city in myanmar",
        "user : what is mandalay bot : mandalay is a historic city in myanmar user : what is bagan bot : bagan is a city famous for many old temples",
        "user : what is shwedagon pagoda bot : shwedagon pagoda is a famous golden pagoda in yangon user : where is shwedagon pagoda bot : shwedagon pagoda is in yangon",
        "user : what is famous in myanmar bot : shwedagon pagoda is famous in myanmar user : tell me a myanmar fact bot : myanmar has many pagodas and temples",
        "user : what is thingyan bot : thingyan is the burmese water festival user : what happens in thingyan bot : people splash water and celebrate in thingyan",
        "user : name a burmese food bot : mohinga is a burmese food user : is mohinga popular in myanmar bot : yes mohinga is popular in myanmar",
        "user : what is mohinga bot : mohinga is a popular burmese noodle soup user : i like burmese food bot : burmese food is delicious",
        "user : what is laphet thoke bot : laphet thoke is a popular burmese tea leaf salad user : what is shan noodles bot : shan noodles is a popular noodle dish from shan state",
        "user : what is inle lake bot : inle lake is a beautiful lake in myanmar user : what is intha bot : intha is people famous for leg rowing on inle lake",
        "user : what is thanaka bot : thanaka is a yellow paste people wear on the face user : what is longyi bot : longyi is a traditional cloth worn in myanmar",
        "user : what is the irrawaddy river bot : the irrawaddy river is the main river in myanmar user : what is ayeyarwady bot : ayeyarwady is a delta region in myanmar",
        "user : what is buddhism bot : buddhism is the main religion in myanmar user : what is a pagoda bot : pagoda is a buddhist temple tower",
        "user : what is a monk bot : monk is a buddhist religious person user : what is a novice bot : novice is a young monk in training",
        "user : what is thadingyut bot : thadingyut is the festival of lights in myanmar user : name a burmese festival bot : thingyan is a burmese festival",
        "user : what is ngapali bot : ngapali is a famous beach in myanmar user : i like myanmar bot : myanmar is a beautiful country",
        "user : what is mingalaba bot : mingalaba is a burmese word that means hello user : is burmese a language bot : yes burmese is a language",
        "user : what is golden rock bot : golden rock is a famous balanced rock pagoda user : what is burmese script bot : burmese script is the writing system used for burmese",
        # robotics multi-turn
        "user : what is a robot bot : a robot is a machine that can sense and act user : what is robotics bot : robotics is the study of robots",
        "user : what does a robot do bot : a robot can sense think and act user : what does a robot need bot : a robot needs sensors actuators and a controller",
        "user : what is a sensor bot : sensor is a part that helps a robot sense the world user : what do sensors do bot : sensors help a robot sense the world",
        "user : what is an actuator bot : actuator is a part that helps a robot move user : what do actuators do bot : actuators help a robot move",
        "user : what is a motor bot : motor is a part that turns power into motion user : what is a servo bot : servo is a motor that can move to exact angles",
        "user : what is a camera bot : camera is a sensor that lets a robot see user : what helps a robot see bot : a camera helps a robot see",
        "user : what is lidar bot : lidar is a sensor that measures distance with light user : what is navigation bot : navigation is how a robot finds its way",
        "user : what is a mobile robot bot : mobile robot is a robot that can move around user : what is an industrial robot bot : industrial robot is a robot used in factories",
        "user : what is a humanoid robot bot : humanoid robot is a robot shaped like a human user : what is a drone bot : drone is a flying robot",
        "user : can a drone fly bot : yes a drone is a flying robot user : name a robot type bot : a drone is a robot type",
        "user : what is slam bot : slam is a method to map and locate at the same time user : what is mapping bot : mapping is how a robot builds a map of a place",
        "user : what is path planning bot : path planning is how a robot chooses a safe path user : what is localization bot : localization is how a robot knows where it is",
        "user : what is a gripper bot : gripper is a hand like part that holds objects user : what is an arm bot : arm is a robot limb that can pick things up",
        "user : what is ros bot : ros is a common software toolkit for robots user : is ros used in robotics bot : yes ros is used in robotics",
        "user : what is ai bot : ai is software that helps robots make decisions user : can robots learn bot : yes robots can learn with machine learning",
        "user : what is pid control bot : pid control is a common feedback control method user : what is pid control for bot : pid control helps keep robot motion stable",
        "user : name a robot part bot : a sensor is a robot part user : tell me a robot fact bot : robots use sensors to understand the world",
        "user : i like robots bot : robots are useful machines user : i like robotics bot : robotics is fun to learn",
        "user : what is a microcontroller bot : microcontroller is a tiny computer inside a robot user : what is firmware bot : firmware is software that runs on a microcontroller",
        "user : what is an end effector bot : end effector is the tool at the end of a robot arm user : what is a workspace bot : workspace is the space a robot arm can reach",
        # programming multi-turn
        "user : what is programming bot : programming is writing instructions for computers user : what is coding bot : coding is another word for programming",
        "user : what is an algorithm bot : an algorithm is a step by step plan to solve a problem user : why are algorithms important bot : algorithms help solve problems step by step",
        "user : what is a variable bot : a variable is a named place that stores a value user : what is a function bot : a function is a reusable block of code",
        "user : what is a loop bot : a loop is code that repeats actions user : why use loops bot : loops help repeat work without copying code",
        "user : why use functions bot : functions help reuse code and keep programs clean user : what is a class bot : class is a blueprint for making objects",
        "user : name a programming language bot : python is a programming language user : is python good for beginners bot : yes python is good for beginners",
        "user : what is javascript bot : javascript is a language used for web pages user : name a web language bot : javascript is a web language",
        "user : what is html bot : html is a language that structures web pages user : what is css bot : css is a language that styles web pages",
        "user : what is git bot : git is a tool that tracks code changes user : what does git do bot : git tracks changes in your code",
        "user : what is github bot : github is a website to store and share code user : what is version control bot : version control is a system to save code history",
        "user : what is an ide bot : an ide is a program used to write and run code user : what is a terminal bot : terminal is a text window to run commands",
        "user : what is a syntax error bot : a syntax error means the code grammar is wrong user : what is debugging bot : debugging is finding and fixing bugs in code",
        "user : how do i debug code bot : read the error and test the code step by step user : what is a runtime error bot : runtime error is an error that happens while code runs",
        "user : what is an api bot : api is a way for programs to talk to each other user : what is a database bot : database is a place to store structured data",
        "user : what is frontend bot : frontend is the part of an app users see user : what is backend bot : backend is the part of an app that runs on a server",
        "user : what is sql bot : sql is a language used to talk to databases user : what is testing bot : testing is checking that code works correctly",
        "user : what is a unit test bot : unit test is a small test for one piece of code user : what is refactoring bot : refactoring is cleaning code without changing behavior",
        "user : i like programming bot : programming is a useful skill user : how do i learn programming bot : start with simple python and practice every day",
        "user : what is oop bot : oop is object oriented programming user : what is an object bot : object is a bundle of data and actions",
        "user : tell me a programming fact bot : code tells a computer what to do user : what is a programmer bot : programmer is a person who writes code",
        # database multi-turn
        "user : what is a database bot : a database is a place to store structured data user : what is sql bot : sql is a language used to talk to databases",
        "user : what is a table bot : a table is a grid of rows and columns in a database user : what is inside a table bot : a table has rows and columns",
        "user : what is a row bot : a row is one record in a database table user : what is a column bot : a column is one field shared by every row in a table",
        "user : what is a query bot : a query is a request for data from a database user : what does select do bot : select reads data from a database",
        "user : what does insert do bot : insert adds new rows to a table user : what does update do bot : update changes existing rows in a table",
        "user : what does delete do bot : delete removes rows from a table user : what is crud bot : crud means create read update and delete",
        "user : what is a primary key bot : a primary key is a unique id for each row in a table user : why use a primary key bot : a primary key uniquely identifies each row",
        "user : what is a foreign key bot : a foreign key links rows in two tables user : what is a join bot : a join combines rows from two tables",
        "user : what is an index bot : an index makes database queries faster user : why use an index bot : an index makes finding rows faster",
        "user : what is a schema bot : a schema is the plan that describes database tables user : what is normalization bot : normalization is organizing tables to reduce repeated data",
        "user : what is a transaction bot : a transaction is a group of database changes that succeed or fail together user : what is commit bot : commit is saving a transaction permanently",
        "user : what is rollback bot : rollback is undoing a transaction that failed user : what is acid bot : acid is rules that keep database transactions safe",
        "user : what is mysql bot : mysql is a popular open source relational database user : what is postgresql bot : postgresql is a powerful open source relational database",
        "user : what is sqlite bot : sqlite is a small database that lives in one file user : name a relational database bot : postgresql is a relational database",
        "user : what is nosql bot : nosql is a database that does not only use tables user : name a nosql database bot : mongodb is a nosql database",
        "user : what is mongodb bot : mongodb is a popular document database user : is mongodb a document database bot : yes mongodb is a document database",
        "user : what is redis bot : redis is a fast key value store often used as a cache user : is redis good for caching bot : yes redis is often used as a cache",
        "user : what is a view bot : a view is a saved query that looks like a table user : what is a constraint bot : a constraint is a rule that protects data quality",
        "user : what is a backup bot : a backup is a saved copy of database data user : what is recovery bot : recovery is restoring a database from a backup",
        "user : what is replication bot : replication is copying data across database servers user : what is sharding bot : sharding is splitting data across many database servers",
        "user : what is an orm bot : an orm is code that maps objects to database tables user : what is a migration bot : a migration is a change to the database schema over time",
        "user : what is a data warehouse bot : a data warehouse is a database built for analytics and reports user : what is etl bot : etl is moving and cleaning data into a warehouse",
        "user : i like databases bot : databases are useful for storing data user : i like sql bot : sql is useful for working with data",
        "user : how do i learn sql bot : start with select insert update and delete user : tell me a database fact bot : databases store data in an organized way",
        "user : what stores app data bot : a database stores app data user : what is sql used for bot : sql is used to read and change database data",
        # food multi-turn
        "user : what is food bot : food is something people eat to live user : i am hungry bot : you can eat a healthy meal",
        "user : name a fruit bot : an apple is a fruit user : name a vegetable bot : a carrot is a vegetable",
        "user : what is pizza bot : pizza is a flat bread with toppings user : is pizza popular bot : yes pizza is popular in many countries",
        "user : what is sushi bot : sushi is a japanese dish with rice and fish user : where is sushi from bot : sushi is from japan",
        "user : what is rice bot : rice is a common grain food user : is rice common in asia bot : yes rice is common in asia",
        "user : what should i eat for breakfast bot : eggs and bread are good for breakfast user : what should i eat for lunch bot : rice and vegetables are good for lunch",
        "user : what is a healthy food bot : vegetables and fruits are healthy foods user : tell me a food fact bot : fruits and vegetables help keep you healthy",
        "user : is water important bot : yes water is very important for life user : should i drink water bot : yes you should drink water every day",
        "user : what is coffee bot : coffee is a hot drink made from coffee beans user : what is tea drink bot : tea drink is a hot drink made from leaves",
        "user : what is ice cream bot : ice cream is a cold sweet frozen dessert user : name a dessert bot : ice cream is a dessert",
        "user : what is a burger bot : burger is a sandwich with a meat patty user : what is a sandwich bot : sandwich is food between slices of bread",
        "user : what is soup bot : soup is a hot liquid food user : what is salad bot : salad is a dish of mixed vegetables",
        "user : what is curry bot : curry is a spiced sauce dish user : what is fried rice bot : fried rice is rice cooked with other ingredients in a pan",
        "user : i like food bot : food is delicious and important user : i like cooking bot : cooking is a fun useful skill",
        "user : what is cooking bot : cooking is the act of making food user : can i learn cooking bot : yes you can learn cooking with practice",
        "user : what is tofu bot : tofu is a soft food made from soybeans user : what is vegetarian bot : vegetarian is a diet without meat",
        "user : what is bread bot : bread is a food made from flour user : what is cheese bot : cheese is a food made from milk",
        "user : what is an apple bot : apple is a sweet round fruit user : what is a banana bot : banana is a long yellow fruit",
        "user : what is breakfast bot : breakfast is the first meal of the day user : what is dinner bot : dinner is a meal in the evening",
        "user : name a drink bot : water is a drink user : what makes food healthy bot : vegetables fruits and less sugar make food healthier",
        # medical multi-turn
        "user : what is medicine bot : medicine is the study of health and treating illness user : what is a doctor bot : a doctor is a person who helps sick people",
        "user : what is a hospital bot : a hospital is a place where sick people get care user : what happens in a hospital bot : doctors and nurses care for sick people in a hospital",
        "user : what is a nurse bot : a nurse is a person who cares for patients user : what is a patient bot : a patient is a person who receives medical care",
        "user : what is first aid bot : first aid is simple care given before a doctor comes user : what is first aid for bot : first aid helps before professional care arrives",
        "user : what should i do if i feel very sick bot : you should see a doctor if you feel very sick user : when should i see a doctor bot : see a doctor if pain or illness is strong or lasting",
        "user : how can i stay healthy bot : sleep well exercise eat healthy food and wash hands user : why wash hands bot : washing hands helps stop germs",
        "user : what is a fever bot : a fever is when body temperature is too high user : what is a thermometer bot : a thermometer is a tool that measures body temperature",
        "user : what is a vaccine bot : a vaccine helps the body learn to fight germs user : what is a vaccine shot bot : a vaccine shot is a shot that helps prevent some illnesses",
        "user : what is a symptom bot : a symptom is a sign that something is wrong in the body user : what is a headache bot : a headache is pain in the head",
        "user : what is an ambulance bot : an ambulance is a vehicle that takes sick people to hospital user : what is an emergency bot : an emergency is a sudden serious health problem",
        "user : name a medical tool bot : a thermometer is a medical tool user : what is a stethoscope bot : a stethoscope is a tool doctors use to listen to the body",
        "user : what is a dentist bot : a dentist is a doctor who cares for teeth user : what is a tooth bot : a tooth is a hard part in the mouth used to chew",
        "user : what is a blood test bot : a blood test is a test that checks blood for health signs user : what is an x ray bot : an x ray is a test that shows bones inside the body",
        "user : what is hygiene bot : hygiene is clean habits that help prevent illness user : what is hand washing bot : hand washing is cleaning hands with soap and water",
        "user : what is exercise bot : exercise is body movement that helps keep you healthy user : what is sleep bot : sleep is rest that helps the body recover",
        "user : what is mental health bot : mental health is the health of feelings and thinking user : tell me a health fact bot : sleep and exercise help keep the body strong",
        "user : what is a pharmacy bot : a pharmacy is a place that gives medicine user : what is a prescription bot : a prescription is a doctor order for medicine",
        "user : what is a clinic bot : a clinic is a smaller place for medical care user : what is an appointment bot : an appointment is a planned visit to a doctor",
        "user : what is a bandage bot : a bandage is a cloth used to cover a wound user : what is a wound bot : a wound is a cut or break in the skin",
        "user : i like learning medicine bot : learning medicine helps you understand health user : what is health bot : health is the state of being well in body and mind",
        # math multi-turn
        "user : what is math bot : math is the study of numbers shapes and patterns user : what is addition bot : addition is putting numbers together",
        "user : what is 2 plus 2 bot : 2 plus 2 equals 4 user : what is 5 plus 3 bot : 5 plus 3 equals 8",
        "user : what is subtraction bot : subtraction is taking one number away from another user : what is 10 minus 4 bot : 10 minus 4 equals 6",
        "user : what is multiplication bot : multiplication is adding a number many times user : what is 3 times 4 bot : 3 times 4 equals 12",
        "user : what is division bot : division is splitting a number into equal parts user : what is 8 divided by 2 bot : 8 divided by 2 equals 4",
        "user : what is a triangle bot : a triangle is a shape with three sides user : how many sides does a triangle have bot : a triangle has 3 sides",
        "user : what is a square bot : a square is a shape with four equal sides user : how many sides does a square have bot : a square has 4 sides",
        "user : what is a circle bot : a circle is a round shape user : what is geometry bot : geometry is the study of shapes and space",
        "user : what is a fraction bot : a fraction is a part of a whole user : what is a percent bot : a percent is parts per hundred",
        "user : is 7 an odd number bot : yes 7 is an odd number user : is 8 an even number bot : yes 8 is an even number",
        "user : what is a sum bot : a sum is the result of addition user : what is a product bot : a product is the result of multiplication",
        "user : what is a difference bot : a difference is the result of subtraction user : what is a quotient bot : a quotient is the result of division",
        "user : what is algebra bot : algebra is math that uses letters for unknown numbers user : what is variable math bot : variable math is a letter that stands for a number",
        "user : what is an average bot : an average is the sum divided by how many numbers user : what is statistics bot : statistics is math that studies data",
        "user : what is area bot : area is how much surface a shape covers user : what is perimeter bot : perimeter is the distance around a shape",
        "user : what is zero bot : zero is the number that means nothing user : what does zero mean bot : zero means nothing",
        "user : name a math operation bot : addition is a math operation user : tell me a math fact bot : zero is a number that means nothing",
        "user : i like math bot : math is fun and useful user : what is a calculator bot : a calculator is a tool that helps compute numbers",
        "user : what is probability bot : probability is the chance that something will happen user : what is a graph bot : a graph is a picture that shows number relationships",
        "user : what is a prime number bot : a prime number is a number with only two factors one and itself user : what is a factor bot : a factor is a number that divides another number evenly",
        # disease multi-turn
        "user : what is a disease bot : a disease is an illness that affects the body or mind user : what should i do if i have a disease bot : rest and see a doctor for proper advice",
        "user : what is an infectious disease bot : an infectious disease can spread between people user : what is a noninfectious disease bot : a noninfectious disease does not spread person to person",
        "user : what is a chronic disease bot : a chronic disease lasts a long time user : what is an acute disease bot : an acute disease starts quickly and is often short",
        "user : what is the flu bot : the flu is an infectious illness that can cause fever and ache user : name an infectious disease bot : the flu is an infectious disease",
        "user : what is covid bot : covid is a viral infectious disease user : is covid infectious bot : yes covid is an infectious viral disease",
        "user : what is malaria bot : malaria is a disease spread by some mosquitoes user : how does malaria spread bot : malaria can spread by some mosquito bites",
        "user : what is dengue bot : dengue is a disease spread by some mosquitoes user : name a mosquito disease bot : malaria is a mosquito disease",
        "user : how do diseases spread bot : some diseases spread by germs coughs touch or mosquitoes user : what is transmission bot : transmission is the way a disease spreads",
        "user : how can i prevent disease bot : wash hands get vaccines sleep well and see a doctor when needed user : what is prevention bot : prevention is actions that help stop disease before it starts",
        "user : what is immunity bot : immunity is the body ability to resist a disease user : what is herd immunity bot : herd immunity is community protection when many people are immune",
        "user : what is quarantine bot : quarantine is staying apart to stop disease spread user : what is isolation bot : isolation is keeping a sick person apart from others",
        "user : what is measles bot : measles is a serious infectious disease that can cause fever and rash user : what is chickenpox bot : chickenpox is an infectious disease that can cause itchy spots",
        "user : what is pneumonia bot : pneumonia is an illness that inflames the lungs user : what is bronchitis bot : bronchitis is an illness that inflames the airway tubes",
        "user : what is food poisoning bot : food poisoning is illness from eating unsafe food user : tell me a disease fact bot : vaccines help prevent many infectious diseases",
        "user : what is heart disease bot : heart disease is disease that affects the heart user : what is hypertension bot : hypertension is high blood pressure as a long term condition",
        "user : is diabetes a disease bot : yes diabetes is a long term disease about blood sugar user : what is a chronic disease bot : a chronic disease lasts a long time",
        "user : what is an outbreak bot : an outbreak is when many people get a disease in a short time user : what is an epidemic bot : an epidemic is a disease that spreads widely in a community",
        "user : what is a pandemic bot : a pandemic is a disease that spreads across many countries user : what is contagious bot : contagious means able to spread from one person to another",
        "user : what is diagnosis bot : diagnosis is finding out what disease a person has user : what is treatment bot : treatment is care that helps a person get better",
        "user : i want to learn about diseases bot : learning about diseases helps you stay safer user : what is recovery bot : recovery is the process of getting healthy again",
        # social media multi-turn
        "user : what is social media bot : social media is websites and apps for sharing and talking online user : name a social media app bot : instagram is a social media app",
        "user : what is facebook bot : facebook is a social media app for friends and groups user : what is instagram bot : instagram is a social media app for photos and short videos",
        "user : what is tiktok bot : tiktok is a social media app for short videos user : what is youtube bot : youtube is a website for watching and sharing videos",
        "user : what is a hashtag bot : a hashtag is a word with a hash mark used to group posts user : what is a follower bot : a follower is a person who follows your account",
        "user : what does like mean bot : like means you enjoy a post user : what is a comment bot : comment is a written reply under a post",
        "user : how can i stay safe on social media bot : use strong passwords and do not share private information user : what is privacy bot : privacy is keeping personal information safer online",
        "user : what is fake news bot : fake news is false information shared as if it were true user : how do i spot fake news bot : fact check before you share and read more than the title",
        "user : what should i do about a scam message bot : do not click strange links and report the message user : what is phishing bot : phishing is tricking people to steal passwords or money online",
        "user : what is an influencer bot : an influencer is a person with many followers who shares content user : what is viral bot : viral is when a post spreads to many people quickly",
        "user : what is a story bot : story is a short post that disappears after a day user : what is a reel bot : reel is a short video on apps like instagram",
        "user : what is a dm bot : dm is a private direct message between users user : what is a notification bot : notification is an alert that something happened on your account",
        "user : what is screen time bot : screen time is how long you spend looking at screens user : how can i use social media in a healthy way bot : limit screen time and take breaks from apps",
        "user : what is linkedin bot : linkedin is a social media app for work and careers user : what is whatsapp bot : whatsapp is a messaging app for chats and calls",
        "user : what is twitter bot : twitter is a social media app for short public posts user : what is x platform bot : x platform is another name people use for twitter",
        "user : what is cyberbullying bot : cyberbullying is hurting people with mean messages online user : what is block bot : block is stopping another user from contacting you",
        "user : what is two factor authentication bot : two factor authentication is an extra login check for stronger account safety user : why is privacy important bot : privacy helps keep your personal information safer",
        "user : i like social media bot : social media is fun when used safely user : tell me a social media fact bot : privacy settings help control who sees your posts",
        "user : what is a meme bot : meme is a funny image or joke that people share online user : what is an emoji bot : emoji is a small picture used to show feeling in messages",
        "user : what is a profile bot : profile is your public page with your name and photo user : what is a username bot : username is the name that identifies your account",
        "user : what is trending bot : trending is topics that many people are talking about now user : what is an algorithm feed bot : algorithm feed is a system that chooses which posts you see",
        # chinese translation multi-turn — answers use Chinese words (汉字)
        "user : how do you say hello in chinese bot : hello in chinese is 你好 user : what does 你好 mean bot : 你好 means hello",
        "user : translate hello to chinese bot : hello in chinese is 你好 user : what does ni hao mean bot : ni hao is 你好 and means hello",
        "user : how do you say thank you in chinese bot : thank you in chinese is 谢谢 user : translate thank you to chinese bot : thank you in chinese is 谢谢",
        "user : what does 谢谢 mean bot : 谢谢 means thank you user : how do you say goodbye in chinese bot : goodbye in chinese is 再见",
        "user : translate goodbye to chinese bot : goodbye in chinese is 再见 user : what does 再见 mean bot : 再见 means goodbye",
        "user : how do you say china in chinese bot : china in chinese is 中国 user : what does 中国 mean bot : 中国 means china",
        "user : translate i love you to chinese bot : i love you in chinese is 我爱你 user : what does 我爱你 mean bot : 我爱你 means i love you",
        "user : how do you say water in chinese bot : water in chinese is 水 user : how do you say tea in chinese bot : tea in chinese is 茶",
        "user : how do you say good morning in chinese bot : good morning in chinese is 早上好 user : how do you say good night in chinese bot : good night in chinese is 晚安",
        "user : what is one in chinese bot : one in chinese is 一 user : what is two in chinese bot : two in chinese is 二",
        "user : how do you say mother in chinese bot : mother in chinese is 妈妈 user : how do you say father in chinese bot : father in chinese is 爸爸",
        "user : how do you say friend in chinese bot : friend in chinese is 朋友 user : how do you say school in chinese bot : school in chinese is 学校",
        "user : translate cat to chinese bot : cat in chinese is 猫 user : translate dog to chinese bot : dog in chinese is 狗",
        "user : how do you say computer in chinese bot : computer in chinese is 电脑 user : how do you say phone in chinese bot : phone in chinese is 手机",
        "user : what does 什么 mean bot : 什么 means what user : what does 为什么 mean bot : 为什么 means why",
        "user : i want to learn chinese bot : learning chinese words is useful user : what is pinyin bot : pinyin is the latin spelling of chinese sounds",
        "user : help me translate to chinese bot : tell me an english word and i will give the chinese word user : translate apple to chinese bot : apple in chinese is 苹果",
        "user : how do you say beijing in chinese bot : beijing in chinese is 北京 user : how do you say shanghai in chinese bot : shanghai in chinese is 上海",
        "user : what does 谢谢 mean bot : 谢谢 means thank you user : what does 再见 mean bot : 再见 means goodbye",
        "user : how do you say happy in chinese bot : happy in chinese is 高兴 user : how do you say beautiful in chinese bot : beautiful in chinese is 美丽",
        "user : translate i do not know to chinese bot : i do not know in chinese is 我不知道 user : translate i understand to chinese bot : i understand in chinese is 我明白",
        # domain chinese translation multi-turn
        "user : how do you say computer in chinese bot : computer in chinese is 电脑 user : what does 电脑 mean bot : 电脑 means computer",
        "user : translate keyboard to chinese bot : keyboard in chinese is 键盘 user : how do you say wifi in chinese bot : wifi in chinese is 无线网",
        "user : how do you say programming in chinese bot : programming in chinese is 编程 user : what does 算法 mean bot : 算法 means algorithm",
        "user : how do you say robot in chinese bot : robot in chinese is 机器人 user : how do you say artificial intelligence in chinese bot : artificial intelligence in chinese is 人工智能",
        "user : how do you say doctor in chinese bot : doctor in chinese is 医生 user : how do you say hospital in chinese bot : hospital in chinese is 医院",
        "user : how do you say fever in chinese bot : fever in chinese is 发烧 user : how do you say vaccine in chinese bot : vaccine in chinese is 疫苗",
        "user : how do you say disease in chinese bot : disease in chinese is 疾病 user : how do you say virus in chinese bot : virus in chinese is 病毒",
        "user : how do you say dumpling in chinese bot : dumpling in chinese is 饺子 user : how do you say hot pot in chinese bot : hot pot in chinese is 火锅",
        "user : translate apple to chinese bot : apple in chinese is 苹果 user : how do you say delicious in chinese bot : delicious in chinese is 好吃",
        "user : how do you say movie in chinese bot : movie in chinese is 电影 user : how do you say actor in chinese bot : actor in chinese is 演员",
        "user : how do you say math in chinese bot : math in chinese is 数学 user : how do you say addition in chinese bot : addition in chinese is 加法",
        "user : how do you say triangle in chinese bot : triangle in chinese is 三角形 user : what does 零 mean bot : 零 means zero",
        "user : how do you say biology in chinese bot : biology in chinese is 生物学 user : how do you say cell in chinese bot : cell in chinese is 细胞",
        "user : how do you say panda in chinese bot : panda in chinese is 熊猫 user : how do you say tiger in chinese bot : tiger in chinese is 老虎",
        "user : how do you say myanmar in chinese bot : myanmar in chinese is 缅甸 user : how do you say japan in chinese bot : japan in chinese is 日本",
        "user : how do you say social media in chinese bot : social media in chinese is 社交媒体 user : how do you say wechat in chinese bot : wechat in chinese is 微信",
        "user : how do you say like in chinese bot : like in chinese is 点赞 user : how do you say follower in chinese bot : follower in chinese is 粉丝",
        "user : how do you say great wall in chinese bot : great wall in chinese is 长城 user : how do you say chinese new year in chinese bot : chinese new year in chinese is 春节",
        "user : how do you say heart in chinese bot : heart in chinese is 心脏 user : how do you say blood in chinese bot : blood in chinese is 血",
        "user : how do you say drone in chinese bot : drone in chinese is 无人机 user : how do you say sensor in chinese bot : sensor in chinese is 传感器",
        "user : translate database to chinese bot : database in chinese is 数据库 user : how do you say server in chinese bot : server in chinese is 服务器",
        "user : how do you say privacy in chinese bot : privacy in chinese is 隐私 user : how do you say fake news in chinese bot : fake news in chinese is 假新闻",
        # native chinese chat multi-turn
        "user : 你好 bot : 你好 user : 你好吗 bot : 我很好",
        "user : 谢谢 bot : 不客气 user : 再见 bot : 再见",
        "user : 你是谁 bot : 我是 quan ai user : 你会说中文吗 bot : 会我说中文",
        "user : 早上好 bot : 早上好 user : 晚安 bot : 晚安",
        "user : 什么是电脑 bot : 电脑是一种机器 user : 什么是手机 bot : 手机可以打电话上网",
        "user : 什么是中国 bot : 中国是亚洲的国家 user : 北京在哪里 bot : 北京在中国",
        "user : 什么是猫 bot : 猫是可爱的动物 user : 什么是狗 bot : 狗是友好的动物",
        "user : 什么是饺子 bot : 饺子是中国食物 user : 什么是火锅 bot : 火锅是中国食物",
        "user : 我喜欢电影 bot : 电影很好看 user : 什么是电影 bot : 电影是故事影片",
        "user : 我想学中文 bot : 学中文很有用 user : 教我中文 bot : 好的我们一起学中文",
        "user : cat 用中文怎么说 bot : 猫 user : dog 用中文怎么说 bot : 狗",
        "user : 你好是什么意思 bot : 你好 means hello user : 谢谢是什么意思 bot : 谢谢 means thank you",
        "user : 帮帮我 bot : 好的请告诉我 user : 翻译成中文 bot : 请告诉我英文单词",
        "user : 熊猫在哪里 bot : 熊猫在中国 user : 长城在哪里 bot : 长城在中国",
        "user : 什么是医生 bot : 医生帮助生病的人 user : 我生病了 bot : 请去看医生",
        "user : 一加一等于几 bot : 一加一等于二 user : 什么是数学 bot : 数学是数字和计算",
        "user : 请说中文 bot : 好的我们说中文 user : 你会做什么 bot : 我可以简单聊天和翻译",
        "user : computer 用中文怎么说 bot : 电脑 user : 电脑是什么意思 bot : 电脑 means computer",
        "user : 什么是微信 bot : 微信是聊天应用 user : 什么是社交媒体 bot : 社交媒体用来分享和聊天",
        "user : 对不起 bot : 没关系 user : 太好了 bot : 谢谢",
        # chinese domain multi-turn: food medical math disease social media + more
        "user : 什么是食物 bot : 食物是一个知识领域 user : 说出一种食物 bot : 饺子是一种食物",
        "user : 什么是饺子 bot : 饺子是中国常见的食物 user : 什么是火锅 bot : 火锅是大家一起煮的汤餐",
        "user : 什么是苹果 bot : 苹果是一种水果 user : 我饿了 bot : 可以去吃饭",
        "user : 应该喝水吗 bot : 是的每天应该喝水 user : 什么是早餐 bot : 早餐是早上的一餐",
        "user : 什么是医生 bot : 医生是帮助病人的人 user : 什么是医院 bot : 医院是看病的地方",
        "user : 生病了怎么办 bot : 请去看医生 user : 如何保持健康 bot : 睡觉运动吃饭洗手",
        "user : 什么是发烧 bot : 发烧是体温过高 user : 什么是疫苗 bot : 疫苗是帮助预防疾病的针",
        "user : 什么是数学 bot : 数学是关于数字和计算的学问 user : 一加一等于几 bot : 一加一等于二",
        "user : 什么是加法 bot : 加法是把数字加在一起 user : 三角形有几条边 bot : 三角形有三条边",
        "user : 二加二等于几 bot : 二加二等于四 user : 什么是零 bot : 零是表示没有",
        "user : 什么是疾病 bot : 疾病是身体或心里的病 user : 如何预防疾病 bot : 洗手打疫苗好好休息",
        "user : 什么是流感 bot : 流感是可引起发烧和疼痛的病 user : 流感是传染病吗 bot : 是的流感是传染病",
        "user : 什么是病毒 bot : 病毒是可引起感染的微小东西 user : 什么是免疫 bot : 免疫是身体抵抗疾病的能力",
        "user : 什么是社交媒体 bot : 社交媒体是用来分享和聊天的应用 user : 什么是微信 bot : 微信是常见的聊天应用",
        "user : 什么是点赞 bot : 点赞是表示喜欢内容 user : 什么是粉丝 bot : 粉丝是关注你的人",
        "user : 如何安全使用社交媒体 bot : 用强密码不要分享隐私 user : 什么是假新闻 bot : 假新闻是虚假的信息",
        "user : 什么是猫 bot : 猫是可爱柔软的宠物 user : 鸟会飞吗 bot : 鸟会飞",
        "user : 什么是电脑 bot : 电脑是运行程序的机器 user : 什么是编程 bot : 编程是给电脑写指令",
        "user : 什么是中国 bot : 中国是亚洲的大国 user : 北京是首都吗 bot : 是的北京是中国的首都",
        "user : 什么是电影 bot : 电影是用活动画面讲故事 user : 什么是演员 bot : 演员是在电影里扮演角色的人",
        "user : 什么是细胞 bot : 细胞是生命的基本单位 user : 什么是光合作用 bot : 光合作用是植物用阳光制造食物",
        "user : 什么是机器人 bot : 机器人是可以自动做事的机器 user : 什么是无人机 bot : 无人机是会飞的无人机器",
        "user : 我想学食物 bot : 学习食物很有用 user : 我想学数学 bot : 学习数学很有用",
        "user : 我想学医疗 bot : 学习医疗很有用 user : 我想学疾病 bot : 学习疾病很有用",
        "user : 我想学社交媒体 bot : 学习社交媒体很有用 user : 给我讲电脑 bot : 电脑里有很多内容比如电脑",
        # native burmese chat + domain multi-turn
        "user : မင်္ဂလာပါ bot : မင်္ဂလာပါ user : နေကောင်းလား bot : နေကောင်းပါတယ်",
        "user : ကျေးဇူးတင်ပါတယ် bot : ရပါတယ် user : သွားတော့မယ် bot : သွားတော့မယ်",
        "user : ဘယ်သူလဲ bot : ကျွန်တော် quan ai ပါ user : မြန်မာစကားပြောတတ်လား bot : ပြောတတ်ပါတယ်",
        "user : မြန်မာလိုပြောပါ bot : ကောင်းပါပြီ မြန်မာလိုပြောမယ် user : ကူညီပါ bot : ကောင်းပါပြီ ဘာလိုချင်လဲ",
        "user : hello ကို မြန်မာလို ဘယ်လိုပြောလဲ bot : မင်္ဂလာပါ user : cat ကို မြန်မာလို ဘယ်လိုပြောလဲ bot : ကြောင်",
        "user : မင်္ဂလာပါ ဆိုတာဘာလဲ bot : မင်္ဂလာပါ means hello user : ကျေးဇူးတင်ပါတယ် ဆိုတာဘာလဲ bot : ကျေးဇူးတင်ပါတယ် means thank you",
        "user : မုန့်ဟင်းခါး ဆိုတာဘာလဲ bot : မုန့်ဟင်းခါး က မြန်မာ ခေါက်ဆွဲဟင်း user : အစားအစာ တစ်ခု ပြောပါ bot : မုန့်ဟင်းခါး က အစားအစာပါ",
        "user : ဆရာဝန် ဆိုတာဘာလဲ bot : ဆရာဝန် က လူနာကို ကူညီသူ user : နေမကောင်းရင် ဘာလုပ်မလဲ bot : ဆရာဝန် ပြပါ",
        "user : သင်္ချာ ဆိုတာဘာလဲ bot : သင်္ချာ က ဂဏန်းနှင့် တွက်ချက်ခြင်း user : တစ် ပေါင်း တစ် ဘယ်လောက်လဲ bot : တစ် ပေါင်း တစ် က နှစ်",
        "user : ရောဂါ ဆိုတာဘာလဲ bot : ရောဂါ က ခန္ဓာကိုယ် သို့မဟုတ် စိတ် မကျန်းမာခြင်း user : ရောဂါ ဘယ်လို ကာကွယ်မလဲ bot : လက်ဆေးပါ ကာကွယ်ဆေး ထိုးပါ အနားယူပါ",
        "user : လူမှုကွန်ရက် ဆိုတာဘာလဲ bot : လူမှုကွန်ရက် က မျှဝေ စကားပြောသော အက်ပ် user : သတင်းအတု ဆိုတာဘာလဲ bot : သတင်းအတု က မမှန်သော သတင်းပါ",
        "user : ကြောင် ဆိုတာဘာလဲ bot : ကြောင် က ချစ်စရာ အိမ်မွေးတိရစ္ဆာန် user : ငှက် ပျံနိုင်လား bot : ငှက် ပျံနိုင်တယ်",
        "user : ကွန်ပျူတာ ဆိုတာဘာလဲ bot : ကွန်ပျူတာ က ပရိုဂရမ် လည်ပတ်သော စက် user : ကွန်ပျူတာ ဘာလုပ်သလဲ bot : ကွန်ပျူတာ က ပရိုဂရမ် လည်ပြီး ဒေတာ သိမ်းတယ်",
        "user : မြန်မာ ဆိုတာဘာလဲ bot : မြန်မာ က အရှေ့တောင်အာရှက နိုင်ငံ user : နေပြည်တော် က မြို့တော် လား bot : ဟုတ်ပါတယ် နေပြည်တော် က မြန်မာ မြို့တော်ပါ",
        "user : သင်္ကြန် ဆိုတာဘာလဲ bot : သင်္ကြန် က မြန်မာ ရေပွဲတော် user : ရန်ကုန် ဘယ်မှာလဲ bot : ရန်ကုန်က မြန်မာမှာပါ",
        "user : how do you say hello in burmese bot : hello in burmese is မင်္ဂလာပါ user : how do you say thank you in burmese bot : thank you in burmese is ကျေးဇူးတင်ပါတယ်",
        "user : translate water to burmese bot : water in burmese is ရေ user : what does ရေ mean bot : ရေ means water",
        "user : မြန်မာစကား သင်ချင်တယ် bot : မြန်မာစကား သင်ရတာ အသုံးဝင်တယ် user : မြန်မာလို ဘာသာပြန်ပေးပါ bot : အင်္ဂလိပ်စကားလုံး ပြောပြပါ",
    ]
    for _ in range(120):
        lines.extend(multi)

    random.shuffle(lines)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Templates: {len(all_templates)} | Wrote {len(lines)} chat lines to {out}")


if __name__ == "__main__":
    main()

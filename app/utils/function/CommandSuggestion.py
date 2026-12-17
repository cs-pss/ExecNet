import nltk
import string
from nltk.corpus import wordnet
from nltk.tokenize import word_tokenize

commandMap = {
    "list": "dir",
    "show": "dir",
    "display": "dir",
    "files": "dir",
    "folders": "dir",
    "where": "cd",
    "location": "cd",
    "navigate": "cd",
    "create": "mkdir",
    "folder": "mkdir",
    "delete": "del",
    "remove": "del",
    "rename": "ren",
    "copy": "copy",
    "move": "move",
    "clear": "cls",
    "exit": "exit",
    "quit": "exit",
    "close": "exit",
    "print": "echo",
    "say": "echo",
    "message": "echo",
    "read": "type",
    "open": "type",
    "version": "ver",
    "windows": "ver",
    "name": "hostname",
    "system": "systeminfo",
    "info": "systeminfo",
    "device": "systeminfo",
    "computer": "systeminfo",
    "machine": "systeminfo",
    "hardware": "systeminfo",
    "information": "systeminfo",
    "details": "systeminfo",
    "specs": "systeminfo",
    "processes": "tasklist",
    "tasks": "tasklist",
    "running": "tasklist",
    "kill": "taskkill",
    "terminate": "taskkill",
    "end": "taskkill",
    "variables": "set",
    "env": "set",
    "environment": "set",
    "user": "whoami",
    "account": "whoami",
    "date": "date",
    "time": "time",
    "clock": "time",
    "pause": "pause",
    "color": "color",
    "title": "title",
    "prompt": "prompt",
    "path": "path",
    "help": "help",
    "manual": "help",
    "guide": "help",
    "ip": "ipconfig",
    "address": "ipconfig",
    "network": "ipconfig",
    "internet": "ipconfig",
    "dns": "ipconfig /flushdns",
    "flush": "ipconfig /flushdns",
    "lookup": "nslookup",
    "ping": "ping",
    "connectivity": "ping",
    "trace": "tracert",
    "route": "tracert",
    "connections": "netstat",
    "mac": "getmac",
    "adapter": "getmac",
    "netsh": "netsh",
    "config": "netsh",
    "curl": "curl",
    "request": "curl",
    "telnet": "telnet",
    "remote": "telnet",
    "who": "whoami",
    "identity": "whoami",
    "runas": "runas",
    "admin": "runas",
    "encrypt": "cipher",
    "decrypt": "cipher",
    "secure": "cipher",
    "account": "net user",
    "users": "net user",
    "scan": "sfc /scannow",
    "repair": "sfc /scannow",
    "check": "chkdsk",
    "disk": "chkdsk",
    "battery": "powercfg /batteryreport",
    "power": "powercfg /batteryreport",
    "image": "dism /online /cleanup-image /restorehealth",
    "restore": "dism /online /cleanup-image /restorehealth",
    "health": "dism /online /cleanup-image /restorehealth"
}

def getSynonyms(word):
	synonyms = set()
	synonymSets = wordnet.synsets(word)
	
	for synonymSet in synonymSets:
		for synonym in synonymSet.lemmas():
			synonyms.add(synonym.name().lower())
	
	return synonyms

def preprocessText(str):
	words = []
	tokens = word_tokenize(str.lower())
	
	for token in tokens:
		if(token not in string.punctuation):
			words.append(token)
	return words

def suggestCommand(text):
	words = preprocessText(text)
	
	for key in words:
		if(key in commandMap):
			return commandMap[key]
	
	for word in words:
		synonyms = getSynonyms(word)
		for key in synonyms:
			if(key in commandMap):
				return commandMap[key]
	
	return "NO MATCHING COMMAND FOUND"

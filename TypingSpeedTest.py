import time
text = "Python is fun to Learn"
start = time.time()
typed = input(text + "\n")
secs = time.time() - start
wpm = len(typed.split()) / secs * 60
print("Speed : ",round(wpm), "WPM")
print("OK" if typed == text else "Typo")
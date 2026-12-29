from string import punctuation

class Analyzer:
    def __init__(self, s):
        for c in punctuation:
            s = s.replace(c, " ")
            s = s.lower()
            self.words = s.split()
            
    def number_of_words(self):
        return len(self.words)
    
    def starts_with(self, s):
        return len([w for w in self.words if w[:len(s)]==s])
    
    def number_with_length(self,n):
        return len([w for w in self.words if len(w)==n])
    
s = "Hi my name is Aditya Yadav and i am 23 years old"
analyzer = Analyzer(s)

print(analyzer.number_of_words())
print("number of start with a: ",analyzer.starts_with("a"))
print("number of  2-letter: ", analyzer.number_with_length(2))
#Trnslator using higher order functions
def translator(language):
    translations = {
  'spanish': {'hello': 'hola', 'goodbye': 'adiós', 'thank you': 'gracias'},
  'french': {'hello': 'bonjour', 'goodbye': 'au revoir', 'thank you': 'merci'},
  'italian': {'hello': 'ciao', 'goodbye': 'arrivederci', 'thank you': 'grazie'}
}
    def translate_word(word):
      if word.lower() in translations[language]:
         return translations[language][word.lower()]
      else:
         print("Translation not Available!")
    return translate_word

#Applications:
translate_to_french=translator('french')
print("Translating goodbye in french:",translate_to_french('goodbye'))
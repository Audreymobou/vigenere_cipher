####PARTIE 1 Chiffremment de CESAR
##### ETAPE 1 Chiffrement de cesar

def cesar_cipher(text, key):
    crypted_text=""
    for char in text:
        crypted_char = chr((ord(char)+key) % 1_114_112)
        crypted_text += crypted_char
    
    return crypted_text

crypted_text= cesar_cipher(text="lapin", key=3)

#print(crypted_text)

##### ETAPE 2 Déchiffrement de Cesar

def cesar_decipher(text, key):
    decrypted_text=""
    for char in text:
        decrypted_char = chr((ord(char)-key) % 1_114_112)
        decrypted_text += decrypted_char
    
    return decrypted_text
 # Ou

def cesar_decipher(text, key):
    return cesar_cipher(text,-key)

# Fonction plus optimal prenant en compte les deux fonctions précédentes

def cesar_cipher(text, key, cipher=True):

    key=key if cipher else -key

    crypted_text=""
    for char in text:
        crypted_char = chr((ord(char)+key) % 1_114_112)
        crypted_text += crypted_char
    
    return crypted_text

##### ETAPE 3 Brute Force du Chiffrement de Cesar

def iteration_cesar_decipher(text, iteration):
    for i in range(1, iteration+1):
        print(cesar_decipher(text,i))
        print("-------------------------")
        
print(iteration_cesar_decipher("lapin", iteration=20))


###### PARTIE 2 Chiffrement de Vigenère

#### ETAPE 1 Chiffrement de Vigenère
def vigenere_cipher(text,key):
    vigenere_text=""
    i=0
    for char in text:
        vigenere_char = chr(ord(char)+key[i])
        vigenere_text += vigenere_char
        i=i+1
    return vigenere_text

vigenere_text=vigenere_cipher("lapin",[1,2,3,4,5])
print("Le chiffrement de vigenère est ")
print(vigenere_text)


#### ETAPE 2 Déchiffrement de Vigenère

def vigenere_decipher(text,key):
    devigener_text=""
    i=0
    for char in text:
        devigenere_char = chr(ord(char)-key[i])
        devigener_text += devigenere_char
        i=i+1
    return devigener_text


print("Le deciffrement de vigenère est")
devigenere_text=vigenere_decipher("mcsms", [1,2,3,4,5])
print(devigenere_text)


        



ÉTS - LOG430 - Architecture logicielle - Hiver 2026

Étudiant(e) : Laurent St-Hilaire

# Questions
(Il est obligatoire d'ajouter du code, des captures d'écran ou des sorties de terminal pour illustrer chacune de vos réponses.)

## 1.    Quelle réponse obtenons-nous à la requête à POST /payments ? Illustrez votre réponse avec des captures d'écran/du terminal.



![alt text](image.png)

## 1.     Quel type d'information envoyons-nous dans la requête à POST payments/process/:id ? Est-ce que ce serait le même format si on communiquait avec un service SOA, par exemple ? Illustrez votre réponse avec des exemples et captures d'écran/terminal.
Le type d'information envoyé dans la requête post 

![alt text](image-2.png)

## 1.    Quel résultat obtenons-nous de la requête à POST payments/process/:id?
![alt text](image-1.png)

## 1.     Quelle méthode avez-vous dû modifier dans log430-labo05-payment et qu'avez-vous modifiée ? Justifiez avec un extrait de code.
Il faut modifier la fonction update_order afin qu'elle fasse une requête put lorsque le paiement a été traité. 

```
def update_order(order_id, is_paid):
    """ Trigger order update once it is paid"""
    payment_transaction = {
        "order_id": order_id,
        "is_paid": is_paid
    }
    response_from_payment_service = requests.put('http://api-gateway:8080/store-manager-api/orders',
        json=payment_transaction,
        headers={'Content-Type': 'application/json'}
    )
```

## 1.    À partir de combien de requêtes par secondes observez-vous les erreurs 503 ? Justifiez avec des captures d'écran de Locust.


## 1.    Que se passe-t-il dans le navigateur quand vous faites une requête avec un délai supérieur au timeout configuré (5 secondes) ? Quelle est l'importance du timeout dans une architecture de microservices ? Justifiez votre réponse avec des exemples pratiques.

ÉTS - LOG430 - Architecture logicielle - Hiver 2026

Étudiant(e) : Laurent St-Hilaire

# Questions
(Il est obligatoire d'ajouter du code, des captures d'écran ou des sorties de terminal pour illustrer chacune de vos réponses.)

## 1.    Quelle réponse obtenons-nous à la requête à POST /payments ? Illustrez votre réponse avec des captures d'écran/du terminal.

![alt text](image.png)

## 2.     Quel type d'information envoyons-nous dans la requête à POST payments/process/:id ? Est-ce que ce serait le même format si on communiquait avec un service SOA, par exemple ? Illustrez votre réponse avec des exemples et captures d'écran/terminal.
Le type d'information envoyé dans la requête post est sous forme JSON et se trouve dans le corps de la requête. Cela permet de transmettre de façon lisible les informations nécessaires au traitement. De plus, le id de l'item se trouve dans l'URL de la requête.En comparaison, le format de communication avec un service SOA serait sous forme XML contenant l'entièreté de l'information. Cela différencie les deux méthode. 

![alt text](image-2.png)

## 3.    Quel résultat obtenons-nous de la requête à POST payments/process/:id?
Nous obtenons la confirmation que le paiement a bien été traité.
![alt text](image-1.png)

## 4.     Quelle méthode avez-vous dû modifier dans log430-labo05-payment et qu'avez-vous modifiée ? Justifiez avec un extrait de code.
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

## 5.    À partir de combien de requêtes par minutes observez-vous les erreurs 503 ? Justifiez avec des captures d'écran de Locust.
Les erreurs commence à apparaitre entre 2.42 et 4 requêtes par secondes ce qui correspond à 145.2 (2.42 RPS * 60s) et 240 (4 RPS 8 60s) requêtes par minutes. 
![alt text](image-3.png)

## 6.    Que se passe-t-il dans le navigateur quand vous faites une requête avec un délai supérieur au timeout configuré (5 secondes) ? Quelle est l'importance du timeout dans une architecture de microservices ? Justifiez votre réponse avec des exemples pratiques.
Lorsque le délai est supérieur à 5 secondes, krakend va couper la connexion et envoyer une erreur 500 puisque le délai est supérieur à la valeur du timeout. Le timeout est important dans une architecture de microservices puisqu'il limite les chances d'avoir des erreurs en cascade. Par exemple, si le service 1 appelle le service 2 et que le service 2 appelle le service 3 et que le service 3 est lent, chaque service va attendre la réponse de la requête ce qui peut entrainer une saturation du système. Pour limiter les effets de la performance d'un service, chaque service peut avoir un timeout qui permet de terminer la requête si elle prend trop de temps.

##      Comparaison des tests de charge des deux laboratoires
En comparaison avec les tests de charge du laboratoire 4, le temps de réponse du laboratoire 5 est beaucoup moins élevé. De plus, lorsqu'une requête échoue, le timeout permet de fermer la requête et d'envoyer une erreur rapidement sans attendre la réponse de la base de données. Cela permet de limiter la surcharge du système. 
![alt text](image-4.png)
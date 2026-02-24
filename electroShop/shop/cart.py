from django.http import HttpRequest

class SessionCart:
    def __init__(self, request: HttpRequest):
        self.session = request.session
        cart = self.session.get('cart')

        if not cart: 
            cart = self.session['cart'] = {}

        self.cart = cart

    
    def add(self, id, amount=1):
        id = str(id)

        if not self.cart.get(id):
            self.cart[id] = {
                'amount': 0
            }

        self.cart[id]['amount'] += amount

        self.save()

    def remove_1(self, id):
        id = str(id)

        if self.cart.get(id):
            if self.cart[id]['amount'] > 1:
                self.cart[id]['amount'] -= 1

                self.save()


    def save(self):
        self.session.modified = True

    def remove(self, id):
        id = str(id)
    
        if self.cart.get(id):
            del self.cart[id]

            self.save()

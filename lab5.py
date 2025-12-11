class Order:
    def __init__(self, order_id, order_type, client_name):
        self.order_id = order_id
        self.order_type = order_type
        self.client_name = client_name
        self.next = None


class TaxiQueue:
    def __init__(self):
        self.head = None
    
    def add_order(self, order_id, order_type, client_name):
        new_order = Order(order_id, order_type, client_name)
        if self.head is None:
            self.head = new_order
        else:
            current = self. head
            while current.next is not None:
                current = current.next
            current.next = new_order
        print(f"Замовлення #{order_id} ({order_type}) від {client_name} додано в чергу")
    
    def give_order_to_driver(self):
        if self.head is None:
            print("Черга порожня, немає замовлень")
            return None
        order = self.head
        self. head = self.head.next
        print(f"Водій отримав замовлення #{order.order_id} ({order.order_type}) від {order.client_name}")
        return order
    
    def show_queue(self):
        if self.head is None:
            print("Черга порожня")
            return
        print("\nПоточна черга замовлень:")
        current = self.head
        position = 1
        while current is not None:
            print(f"{position}. Замовлення #{current.order_id} - Тип: {current.order_type}, Клієнт: {current.client_name}")
            current = current.next
            position += 1
    
    def is_empty(self):
        return self.head is None


queue = TaxiQueue()

print("Система очікування таксі\n")

queue.add_order(1, "звичайне", "Іван")
queue.add_order(2, "преміум", "Марія")
queue.add_order(3, "терміново", "Петро")
queue.add_order(4, "звичайне", "Ольга")

queue.show_queue()

print("\nВидача замовлень водіям\n")

queue.give_order_to_driver()
queue.give_order_to_driver()

queue.show_queue()

queue.give_order_to_driver()
queue.give_order_to_driver()

print()
queue.give_order_to_driver()
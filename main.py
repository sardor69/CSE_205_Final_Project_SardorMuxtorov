import json
import os
import item


manager = item.ItemManager()
#
# item1 = item.Item(1, "Wallet", "Accessories", "Library")
# item2 = item.Item(2, "Phone", "Electronics", "Cafeteria", "Claimed")
#
# manager.add_item(item1)
# manager.add_item(item2)
#
# manager.update_status(1, "Claimed")
#
# manager.display_items()

menu = input('1. Add lost item.\n2. View All Items\n3. Search Item\n4. Mark Item as Claimed\n5. Delete Item\n6. Exit\n7. Claimed items\nEnter the number: ')
if menu == '1':
    id = int(input('Enter Item ID: '))
    name = input('Name of Item: ')
    category = input('Category of the Item: ')
    location = input('Location of the Item: ')
    manager.add_item(item)
    print('Lost Item Added')
elif menu == '2': # works
    manager.display_items()
elif menu == '3': # works
    id = int(input('Enter Item ID: '))
    manager.search_item(id)
elif menu == '4': # wokrs
    id = int(input('Enter Item ID: '))
    manager.update_status(id, "Claimed")
    print('Item has been marked as claimed')
elif menu == '5': # works
    id = int(input('Enter Item ID: '))
    manager.delete_item(id)
    print('Item has been deleted.')
elif menu == '6':
    print('Finished')




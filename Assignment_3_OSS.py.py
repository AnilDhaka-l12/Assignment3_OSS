#Answer1
# Node class
class ListNode():
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f'<ListNode: {self.data}>'


# Singly linked list class
class SinglyLinkedList():
    def __init__(self):
        self._head = None

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        return f'<SinglyLinkedList: [{values.lstrip(", ")}]>'

    def append(self, value):
        node = ListNode(value)
        if not self._head:
            self._head = node
        else:
            current_node = self._head
            while current_node.next != None:
                current_node = current_node.next
            current_node.next = node

    # ✅ Pop method
    def pop(self):
        if not self._head:
            return None
        if self._head.next is None:
            value = self._head.data
            del self._head
            self._head = None
            return value
        current_node = self._head
        while current_node.next.next is not None:
            current_node = current_node.next
        value = current_node.next.data
        del current_node.next
        current_node.next = None
        return value

# Answer2
class ListNode():
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f'<ListNode: {self.data}>'


class SinglyLinkedList():
    def __init__(self):
        self._head = self._tail = None
        self._size = 0

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        plural = '' if self._size == 1 else 's'
        return f'<SinglyLinkedList ({self._size} element{plural}): [{values.lstrip(", ")}]>'

    def __len__(self):
        return self._size

    def append(self, value):
        """
        Append a value to the end of the list

        Parameters:
        - 'value': The data to append

        Returns: None
        """
        # Create the node with the value
        new_node = ListNode(value)

        # If list is empty just point the header to the new node
        if not self._tail:
            self._head = new_node
            self._tail = new_node
        else:
            # if list is not empty, update the last element and point it to the new node
            self._tail.next = new_node
            self._tail = new_node

        # Update list's size
        self._size += 1

    def pop(self):
        """
        Remove the last element from the list and return its value.
        Returns None if the list is empty.
        """
        if not self._head:  # List is empty
            return None

        # If there is only one element
        if self._head == self._tail:
            val = self._head.data
            del self._head
            self._head = self._tail = None
            self._size -= 1
            return val

        # More than one element: traverse to the second-last node
        current = self._head
        while current.next != self._tail:
            current = current.next

        # current is now second-last node
        val = self._tail.data
        del self._tail
        self._tail = current
        self._tail.next = None

        self._size -= 1
        return val

#Answer3
class ListNode():
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f'<ListNode: {self.data}>'


class SinglyLinkedList():
    def __init__(self):
        self._head = self._tail = None
        self._size = 0

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        plural = '' if self._size == 1 else 's'
        return f'<SinglyLinkedList ({self._size} element{plural}): [{values.lstrip(", ")}]>'

    def __len__(self):
        return self._size

    def append(self, value):
        """
        Append a value to the end of the list

        Parameters:
        - 'value': The data to append

        Returns: None
        """
        # Create the node with the value
        new_node = ListNode(value)

        # If list is empty just point the header to the new node
        if self._head is None:
            self._head = self._tail = new_node
        else:
            # if list is not empty, update the last element and point it to the new node
            self._tail.next = new_node
            self._tail = new_node

        # Update list's size
        self._size += 1

    def pop(self):
        """
        Removes the last node of the list

        Parameters: None

        Returns:
            The content of the removed node. If list is empty, returns None
        """
        # If list is empty return None
        if not self._size:
            return None

        # Locate previous_node (the node just before last node)
        if self._size == 1:
            previous_node = None
        else:
            previous_node = self._head
            for _ in range(self._size - 1):
                previous_node = previous_node.next

        # If head is also last node, then update head
        if self._head == self._tail:
            self._head = None

        # Save the content of the last node and remove it
        value = self._tail.data
        del (self._tail)

        # Update tail
        self._tail = previous_node

        # Finally update size and return the value of the removed node
        self._size -= 1
        return value

    def insert(self, index, value):
        """
        Insert a new node with value in the position given by the index

        Parameters:
        - 'index': The position where to insert the new node
        - 'value': The value of the new node

        Returns: None
        """
        # Check if index is inside bounds
        if index < 0 or index > self._size:
            raise (ValueError('Index out of bounds'))

        # Prepare some variables to make the necessary changes
        # The new node will be inserted between previous_node and next_node
        previous_node = None
        next_node = self._head
        # Move to the given index and update pointer variables
        for _ in range(index):
            previous_node = next_node
            next_node = next_node.next

        # Create new node. It's next pointer points to next node or None
        new_node = ListNode(value, next_node)

        # If insert at front, update head
        if previous_node is None:
            self._head = new_node
        else:
            # If not, update previous node
            previous_node.next = new_node

        # If insert at the end, update tail
        if previous_node == self._tail:
            self._tail = new_node

        # Update list size
        self._size += 1

    def remove(self, index):

        if index < 0 or index >= self._size:
            raise ValueError("Index out of bounds")

        if index == 0:
            removed_node = self._head
            self._head = self._head.next
            if self._size == 1:
                self._tail = None
            value = removed_node.data
            del removed_node
            self._size -= 1
            return value

        previous_node = None
        current_node = self._head
        for _ in range(index):
            previous_node = current_node
            current_node = current_node.next

        previous_node.next = current_node.next

        if current_node == self._tail:
            self._tail = previous_node

        value = current_node.data
        del current_node

        self._size -= 1

        return value
#Answer4
class ListNode:
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

    def __repr__(self):
        return f'<ListNode: {self.data}>'

    def __str__(self):
        return str(self.data)


class DoublyLinkedList:
    def __init__(self):
        self._head = self._tail = None
        self._size = 0

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        plural = '' if self._size == 1 else 's'
        return f'<DoublyLinkedList ({self._size} element{plural}): [{values.lstrip(", ")}]>'

    def __len__(self):
        return self._size

    def __iter__(self):
        self._iter_index = self._head
        return self

    def __next__(self):
        if self._iter_index:
            value = self._iter_index.data
            self._iter_index = self._iter_index.next
            return value
        else:
            raise StopIteration

    def __getitem__(self, index):
        """
        Return value at index
        """
        # Check if index is inside bounds
        if index < 0 or index >= self._size:
            raise (ValueError('Index out of bounds'))

        # Move to the given index
        current_node = self._head
        for _ in range(index):
            current_node = current_node.next

        # Return the value
        return current_node.data

    def __setitem__(self, index, value):
        """
        set value at index k with val
        """
        # Check if index is inside bounds
        if index < 0 or index >= self._size:
            raise (ValueError('Index out of bounds'))

        # Move to the given index
        current_node = self._head
        for _ in range(index):
            current_node = current_node.next

        # Set the value
        current_node.data = value

    def append(self, value):
        """
        Append a value to the end of the list

        Parameters:
        - 'value': The data to append

        Returns: None
        """
        # Create the node with the value. This is the last node, so next is None,
        # but there can be already some node in the list, hence the prev value
        new_node = ListNode(value, next=None, prev=self._tail)

        # If list is empty, update head and tail pointers
        if self._head is None:
            self._head = self._tail = new_node
        else:
            # In any other case, update tail node to point to the new element
            # and update tail pointer. The new node already points to its
            # previous element
            self._tail.next = new_node
            self._tail = new_node

        # update size
        self._size += 1

    def pop(self):
        """
        Removes the last node of the list

        Parameters: None

        Returns:
            The content of the removed node. If list is empty, returns None
        """
        # If list is empty, returns None
        if not self._size:
            return None

        # Locate previous_node (the node just before last node)
        node_to_remove = self._tail
        previous_node = node_to_remove.prev

        # If node to remove is first node, then update head pointer
        if node_to_remove == self._tail:
            self._head = None
        else:
            # If not, update the pointer of the previous node
            previous_node.next = None  # It is now the last node

        # Update tail pointer
        self._tail = previous_node

        # Update size, remove node and return its content
        self._size -= 1
        value = node_to_remove.data
        del (node_to_remove)
        return value

    def contains(self, value):
        """
        Returns True if value if found in the list and False if not
        """
        for node_value in self:
            if value == node_value:
                return True
        return False

    def clear(self):

        current_node = self._head
        while current_node:
            next = current_node.next
            del (current_node)
            current_node = next

        self._head = self._tail = None
        self._size = 0

    def insert(self, index, value):

        if index < 0 or index > self._size:
            raise ValueError("Index out of bounds")

        if index == 0:
            new_node = ListNode(value, next=self._head, prev=None)
            if self._head:  # If list is not empty, update old head's prev pointer
                self._head.prev = new_node
            self._head = new_node
            if self._size == 0:  # If list was empty, update tail as well
                self._tail = new_node
            self._size += 1
            return
        if index == self._size:
            self.append(value)
            return
        current_node = self._head
        for _ in range(index):
            current_node = current_node.next

        previous_node = current_node.prev
        new_node = ListNode(value, next=current_node, prev=previous_node)

        previous_node.next = new_node
        current_node.prev = new_node
        self._size += 1

#Answer5
class ListNode:
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

    def __repr__(self):
        return f'<ListNode: {self.data}>'

    def __str__(self):
        return str(self.data)


class DoublyLinkedList:
    def __init__(self):
        self._head = self._tail = None
        self._size = 0

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        plural = '' if self._size == 1 else 's'
        return f'<DoublyLinkedList ({self._size} element{plural}): [{values.lstrip(", ")}]>'

    def __len__(self):
        return self._size

    def __iter__(self):
        self._iter_index = self._head
        return self

    def __next__(self):
        if self._iter_index:
            value = self._iter_index.data
            self._iter_index = self._iter_index.next
            return value
        else:
            raise StopIteration

    def __getitem__(self, index):
        """
        Return value at index
        """
        # Check if index is inside bounds
        if index < 0 or index >= self._size:
            raise (ValueError('Index out of bounds'))

        # Move to the given index
        current_node = self._head
        for _ in range(index):
            current_node = current_node.next

        # Return the value
        return current_node.data

    def __setitem__(self, index, value):
        """
        set value at index k with val
        """
        # Check if index is inside bounds
        if index < 0 or index >= self._size:
            raise (ValueError('Index out of bounds'))

        # Move to the given index
        current_node = self._head
        for _ in range(index):
            current_node = current_node.next

        # Set the value
        current_node.data = value

    def append(self, value):
        """
        Append a value to the end of the list

        Parameters:
        - 'value': The data to append

        Returns: None
        """
        # Create the node with the value. This is the last node, so next is None,
        # but there can be already some node in the list, hence the prev value
        new_node = ListNode(value, next=None, prev=self._tail)

        # If list is empty, update head and tail pointers
        if self._head is None:
            self._head = self._tail = new_node
        else:
            # In any other case, update tail node to point to the new element
            # and update tail pointer. The new node already points to its
            # previous element
            self._tail.next = new_node
            self._tail = new_node

        # update size
        self._size += 1

    def pop(self):
        """
        Removes the last node of the list

        Parameters: None

        Returns:
            The content of the removed node. If list is empty, returns None
        """
        # If list is empty, returns None
        if not self._size:
            return None

        # Locate previous_node (the node just before last node)
        node_to_remove = self._tail
        previous_node = node_to_remove.prev

        # If node to remove is first node, then update head pointer
        if node_to_remove == self._tail:
            self._head = None
        else:
            # If not, update the pointer of the previous node
            previous_node.next = None  # It is now the last node

        # Update tail pointer
        self._tail = previous_node

        # Update size, remove node and return its content
        self._size -= 1
        value = node_to_remove.data
        del (node_to_remove)
        return value

    def insert(self, index, value):
        """
        Insert a new node with value in the position given by the index

        Parameters:
        - 'index': The position where to insert the new node
        - 'value': The value of the new node

        Returns: None
        """
        # Check if index is inside bounds
        if index < 0 or index > self._size:
            raise (ValueError('Index out of bounds'))

        # Prepare some variables to make the necessary changes
        # The new node will be inserted between previous_node and next_node
        previous_node = None
        next_node = self._head
        # Move to the given index and update pointer variables
        for _ in range(index):
            previous_node = next_node
            next_node = next_node.next

        # Create new node with right value and pointers
        new_node = ListNode(value, prev=previous_node, next=next_node)

        # If insert at front, update head
        if previous_node is None:
            self._head = new_node
        else:
            # If not, update previous node
            previous_node.next = new_node

        # If insert at the end, update tail
        if next_node is None:
            self._tail = new_node
        else:
            # If not, update next node
            next_node.prev = new_node

        # Update list size
        self._size += 1

    def remove_by_value(self, value):
        """
        Remove first node with given value and return its position
        """
        # Find if there is a node with given value
        current_node = self._head
        index = 0
        while current_node and current_node.data != value:
            current_node = current_node.next
            index += 1

        # If value was not found, current_node is None
        if not current_node:
            return None

        previous_node = current_node.prev
        next_node = current_node.next

        # If node to remove is the first node, update head
        if previous_node is None:
            self._head = next_node
        else:
            # If not, update previous node
            previous_node.next = next_node

        # If node to remove is last node, update tail
        if next_node is None:
            self._tail = previous_node
        else:
            # If not, update next node
            next_node.prev = previous_node

        # Update size, remove the node and return its index
        self._size -= 1
        del (current_node)
        return index

    def contains(self, value):
        """
        Returns True if value if found in the list and False if not
        """
        for node_value in self:
            if value == node_value:
                return True
        return False

    def clear(self):
        """
        Clear the list
        """
        # Remove all nodes
        current_node = self._head
        while current_node:
            next = current_node.next
            del (current_node)
            current_node = next

        # Update pointers and size
        self._head = self._tail = None
        self._size = 0

    def remove(self, index):
        """
        Remove a node from the position given by the index

        Parameters:
        - 'index': The position from where to remove the node

        Returns: The value of the node being removed
        """
        # Check if index is inside bounds
        if index < 0 or index >= self._size:
            raise ValueError("Index out of bounds")

        # Locate the node to remove
        current_node = self._head
        for _ in range(index):
            current_node = current_node.next

        previous_node = current_node.prev
        next_node = current_node.next

        # Update previous node's next pointer
        if previous_node is None:  # Removing head
            self._head = next_node
        else:
            previous_node.next = next_node

        # Update next node's prev pointer
        if next_node is None:  # Removing tail
            self._tail = previous_node
        else:
            next_node.prev = previous_node

        # Update size
        self._size -= 1

        # Store value, delete node, and return value
        value = current_node.data
        del current_node
        return value


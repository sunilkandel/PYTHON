from typing import List, Dict, Tuple, Union
from typing import Callable, Any, Optional, TypeVar, Generic

#List of integers
numbers: List[int] = [1, 2, 3, 4, 5]
#List of strings    
names: List[str] = ["Alice", "Bob", "Charlie"]
#List of mixed types    
mixed: List[Union[int, str]] = [1, "Alice", 2, "Bob"]
#List of tuples
tuples: List[Tuple[int, str]] = [(1, "Alice"), (2, "Bob"), (3, "Charlie")]
#List of dictionaries
dicts: List[Dict[str, int]] = [{"Alice": 1}, {"Bob": 2}, {"Charlie": 3}]
#List of optional integers
optional_numbers: List[Optional[int]] = [1, 2, None, 4, 5]
#List of callables
callables: List[Callable[[int], int]] = [lambda x: x + 1, lambda x: x * 2]  
#List of any type
any_list: List[Any] = [1, "Alice", 2.5, True, None]
#List of generic types
T = TypeVar('T')


class GenericList(Generic[T]):
    def __init__(self, items: List[T]) -> None:
        self.items = items

    def add_item(self, item: T) -> None:
        self.items.append(item)

    def get_items(self) -> List[T]:
        return self.items
    
    
    
#tuple of integers and strings
person: Tuple[int, str] = (1, "Alice")
#tuple of mixed types               
mixed_tuple: Tuple[Union[int, str], Union[int, str]] = (1, "Alice")
#tuple of optional integers 
optional_person: Tuple[Optional[int], Optional[str]] = (1, None)



#dictionary with string keys and integer values
person_dict: Dict[str, int] = {"Alice": 1, "Bob": 2}    
#dictionary with mixed types
mixed_dict: Dict[str, Union[int, str]] = {"Alice": 1, "Bob": "Two"}
#dictionary with optional integers
optional_dict: Dict[str, Optional[int]] = {"Alice": 1, "Bob": None}
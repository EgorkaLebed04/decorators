from main2 import logger

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.list_index = 0
        self.item_index = 0
        self.total_lists = len(list_of_list)

    def __iter__(self):
        return self

    def __next__(self):
        while self.list_index < self.total_lists:
            if self.item_index < len(self.list_of_list[self.list_index]):
                item = self.list_of_list[self.list_index][self.item_index]
                self.item_index += 1
                return item
            else:
                self.list_index += 1
                self.item_index = 0
        raise StopIteration

@logger('log_4.log')
def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]
    # for i in list_of_lists_1:
    #     # print(i)
    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        # print(check_item)
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
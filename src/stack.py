class Node:
    def __init__(self, value, _next, _previous) -> None:
        """
        Инициализация элемента стека (двусвязного списка)
        :param value: значение элемента
        :param _next: следующий элемент стека
        :param _previous: предыдущий элемент стека
        """
        self.value = value
        self.next: Node | None = _next
        self.previous: Node | None = _previous

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return f"next = {self.next}, previous = {self.previous}, value = {self.value}"


class Stack:
    def __init__(self, *args) -> None:
        """
        Инициализация стека, если на входе есть args, то заполняем ими стек
        :param args: Аргументы которые заполняют стек
        """
        self.start: Node | None = None
        self.end: Node | None = None
        if args:
            self.start = self.end = Node(args[0], None, None)
            for i in range(1, len(args)):
                tmp: Node = Node(args[i], None, self.end)
                self.end.next = tmp
                self.end = tmp

    def __len__(self) -> int:
        if not self.start:
            return 0
        len: int = 1
        current: Node | None = self.start
        while current:
            len += 1
            current = current.next
        return len

    def __str__(self):
        if self.start is None:
            return ""
        current: Node | None = self.start
        result: list[str] = [str(self.start.value)]
        while current.next:
            current = current.next
            result.append(str(current.value))
        return ' '.join(result)

    def __repr__(self) -> str:
        return self.__str__()

    def __eq__(self, other) -> bool:
        return self.__str__() == other.__str__()

    def push(self, item: object) -> None:
        """
        Добавляет элемент в конец стека
        :param item: значение добавленного элемента
        :return: Ничего не возвращает
        """
        tmp: Node = Node(item, None, self.end)
        if self.end:
            self.end.next = tmp
        else:
            self.start = tmp
        self.end = tmp

    def pop_back(self) -> None:
        """
        Удаление элемента из конца стека
        :return: Ничего не возвращает
        """
        if self.end is None:
            raise IndexError("Стек пустой")
        self.end = self.end.previous
        if self.end is not None:
            self.end.next = None
        if self.end is None:
            self.start = None

    def back(self):
        if self.end is None:
            raise IndexError("Стек пустой")
        return self.end.value

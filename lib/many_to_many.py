class Author:
    """Represents an author with name and contracts."""
    
    # Class attribute to track all Author instances
    all = []
    
    def __init__(self, name):
        """Initialize an Author instance with name."""
        self.name = name
        Author.all.append(self)
    
    def contracts(self):
        """Return list of contracts associated with this author."""
        return [contract for contract in Contract.all if contract.author == self]
    
    def books(self):
        """Return list of books associated with this author via contracts."""
        return [contract.book for contract in self.contracts()]
    
    def sign_contract(self, book, date, royalties):
        """Create and return a new Contract for this author and given book/date/royalties."""
        return Contract(self, book, date, royalties)
    
    def total_royalties(self):
        """Return total royalties earned across all contracts for this author."""
        return sum(contract.royalties for contract in self.contracts())


class Book:
    """Represents a book with title and contracts."""
    
    # Class attribute to track all Book instances
    all = []
    
    def __init__(self, title):
        """Initialize a Book instance with title."""
        self.title = title
        Book.all.append(self)
    
    def contracts(self):
        """Return list of contracts associated with this book."""
        return [contract for contract in Contract.all if contract.book == self]
    
    def authors(self):
        """Return list of authors associated with this book via contracts."""
        return [contract.author for contract in self.contracts()]


class Contract:
    """Represents a contract between an author and a book with date and royalties."""
    
    # Class attribute to track all Contract instances
    all = []
    
    def __init__(self, author, book, date, royalties):
        """Initialize a Contract instance with validation."""
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)
    
    @property
    def author(self):
        """Get author property."""
        return self._author
    
    @author.setter
    def author(self, value):
        """Set author property with type validation."""
        if not isinstance(value, Author):
            raise Exception("Author must be an instance of Author class")
        self._author = value
    
    @property
    def book(self):
        """Get book property."""
        return self._book
    
    @book.setter
    def book(self, value):
        """Set book property with type validation."""
        if not isinstance(value, Book):
            raise Exception("Book must be an instance of Book class")
        self._book = value
    
    @property
    def date(self):
        """Get date property."""
        return self._date
    
    @date.setter
    def date(self, value):
        """Set date property with type validation."""
        if not isinstance(value, str):
            raise Exception("Date must be a string")
        self._date = value
    
    @property
    def royalties(self):
        """Get royalties property."""
        return self._royalties
    
    @royalties.setter
    def royalties(self, value):
        """Set royalties property with type validation."""
        if not isinstance(value, int):
            raise Exception("Royalties must be an integer")
        self._royalties = value
    
    @classmethod
    def contracts_by_date(cls, date):
        """Return all contracts with the specified date."""
        return [contract for contract in cls.all if contract.date == date]
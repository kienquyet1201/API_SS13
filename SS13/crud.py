from sqlalchemy.orm import Session
from model import Book_item
from schema import CeateBooksItem,UpdateBooksItem
def handle_create_books(new_books:CeateBooksItem,db:Session):
    new_book_db=Book_item(
        title=new_books.title,
        author=new_books.author,
        category=new_books.category
    )
    db.add(new_book_db)
    db.commit()
    db.refresh(new_book_db)
    return new_book_db
def handle_get_books(db:Session):
    list_books=db.query(Book_item).all()
    return list_books
def handle_get_books_item(db:Session,book_id: int):
    list_books_item=db.query(Book_item).filter(Book_item.id==book_id).first()
    return list_books_item
def handle_update_books(book_id: int,update_book:UpdateBooksItem,db:Session):
    update_book_db=db.query(Book_item).filter(Book_item.id==book_id).first()
    if update_book_db:
        update_book_db.title=update_book.title
        update_book_db.author=update_book.author
        update_book_db.category=update_book.category

        db.commit()
        db.refresh(update_book_db)
    return update_book_db
def handle_delete_books(book_id:int,db:Session):
    delete_book_db=db.query(Book_item).filter(Book_item.id==book_id).first()
    if delete_book_db:
        db.commit()
        db.delete(delete_book_db)
        return True
    return False
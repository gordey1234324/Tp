import argparse
from decimal import*
from getpass import*
from sqlalchemy import*
from sqlalchemy.engine import*
from sqlalchemy.orm import*
Base = declarative_base()
class Category(Base):
    __tablename__ = "lab7_categs"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    products = relationship("Product", back_populates="category",cascade="all, delete-orphan", order_by="Product.id")

class Product(Base):
    __tablename__ = "lab7_prods"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    cost = Column(Numeric(10, 2), nullable=False)
    category_id = Column(Integer, ForeignKey("lab7_categs.id", ondelete="CASCADE"),nullable=False)
    category = relationship("Category", back_populates="products")

def show_category(category):
    print(f"{category.name}:")
    for product in category.products:
        print(f" {product.name} — {product.cost:.2f} руб.")

def demonstrate(engine):
    Base.metadata.create_all(engine)
    with Session(engine) as session, session.begin():
        drinks = Category(name="Напитки")
        specials = Category(name="Спецпредложения")
        tea = Product(name="Чай", cost=Decimal("90.00"), category=drinks)
        coffee = Product(name="Кофе", cost=Decimal("150.00"), category=drinks)
        cake = Product(name="Чизкейк", cost=Decimal("220.00"), category=specials)
        session.add_all([tea, coffee, cake])
        session.flush()
        session.expire_all()
        print("каталог после создания")
        show_category(drinks)
        show_category(specials)
        coffee.category = specials
        session.flush()
        session.expire_all()
        print("кофе --> спецпредлож")
        show_category(drinks)
        show_category(specials)
        demo_ids = [tea.id, coffee.id, cake.id]
        session.delete(specials)
        session.flush()
        remaining = session.scalars(select(Product).where(Product.id.in_(demo_ids)).order_by(Product.id)).all()
        print("после удаления в примере остались:")
        for product in remaining:
            print(f"  {product.name} ({product.category.name})")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--postgres", action="store_true", help="подключиться к PostgreSQL")
    args = parser.parse_args()
    if args.postgres:
        host = input("серв [localhost]: ").strip() or "localhost"
        port = int(input("порт [5432]: ").strip() or "5432")
        database = input("имя бд [mydb]: ").strip() or "mydb"
        user = input("юзер [postgres]: ").strip() or "postgres"
        url = URL.create("postgresql+psycopg2", username=user, password=getpass("пассворд: "),host=host, port=port, database=database)
    else:
        url = "sqlite:///:memory:"
    engine = create_engine(url)
    try:
        demonstrate(engine)
    finally:
        engine.dispose()
main()
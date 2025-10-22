from app import app, db, Product, PriceHistory
from datetime import datetime, timedelta

# Run everything inside Flask app context
with app.app_context():
    # Make sure database and tables exist
    db.create_all()

    # --- Product 1: Wildcraft Backpack (Flipkart) ---
    p1 = Product(
        product_name="Running Shoes For Men  (Black , 7)",
        url="https://www.flipkart.com/hrx-hrithik-roshan-001-12-running-shoes-men/p/itmf1826181056c2?pid=SHOGXFHP7JVBDTSP&lid=LSTSHOGXFHP7JVBDTSPFDEKOP&marketplace=FLIPKART&q=shoes+hrx&store=osp&srno=s_1_4&otracker=search&otracker1=search&fm=Search&iid=93d6463b-f086-4cb8-935d-625d6f0e0ba0.SHOGXFHP7JVBDTSP.SEARCH&ppt=sp&ppn=sp&ssid=550jsz76qo0000001761066893613&qH=1f338df9719c7aff",
        user_id=1,
        target_price=800,
        current_price=1058,
        is_dummy=True
    )
    db.session.add(p1)
    db.session.commit()

    base = datetime.utcnow()
    prices1 = [1799, 1500, 999, 1300, 1350, 1100, 1058]
    for i, price in enumerate(prices1):
        ph = PriceHistory(product_id=p1.product_id, price=price, price_date=base - timedelta(days=len(prices1)-i))
        db.session.add(ph)
    db.session.commit()

    # --- Product 2: Wildcraft Backpack (Myntra) ---
    p2 = Product(
        product_name="Unisex Back To School Shoes",
        url="https://www.myntra.com/casual-shoes/hrx+by+hrithik+roshan/hrx-by-hrithik-roshan-unisex-back-to-school-shoes/29553912/buy",
        user_id=1,
        target_price=800,
        current_price=999,
        is_dummy=True
    )
    db.session.add(p2)
    db.session.commit()

    prices2 = [1000, 1050, 1200, 1325, 1580, 1250, 999]
    for i, price in enumerate(prices2):
        ph = PriceHistory(product_id=p2.product_id, price=price, price_date=base - timedelta(days=len(prices2)-i))
        db.session.add(ph)
    db.session.commit()

    # --- Product 3: boAt Rockerz 450 Headphones (Flipkart) ---
    p3 = Product(
        product_name="boAt Rockerz 450 Bluetooth Headphones",
        url="https://www.flipkart.com/boat-rockerz-450-40mm-drivers-15h-battery-stream-ad-free-music-via-app-bluetooth/p/itm63c56116216a6?pid=ACCFQKGCGHHCDNHT&lid=LSTACCFQKGCGHHCDNHTVFB09V&marketplace=FLIPKART&q=boat+rockerz+450+&store=0pm%2Ffcn%2Fgc3&srno=s_1_1&otracker=search&otracker1=search&fm=Search&iid=7808d6f9-d2b7-4979-b5b1-3a37bcbe111b.ACCFQKGCGHHCDNHT.SEARCH&ppt=sp&ppn=sp&ssid=icbfzsu5mo0000001761067335517&qH=6424ac72bf97763f",
        user_id=1,
        target_price=1299,
        current_price=1899,
        is_dummy=True
    )
    db.session.add(p3)
    db.session.commit()

    prices3 = [1599, 1550, 1525, 1500, 1650, 1690, 1899]
    for i, price in enumerate(prices3):
        ph = PriceHistory(product_id=p3.product_id, price=price, price_date=base - timedelta(days=len(prices3)-i))
        db.session.add(ph)
    db.session.commit()

    print("✅ 3 Dummy products (2 same bag + 1 headset) with price history added successfully!")

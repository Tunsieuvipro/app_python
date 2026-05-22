"""
Mô-đun quản lý cơ sở dữ liệu SQLite (db.py) cho SmartStore.
Chịu trách nhiệm khởi tạo cơ sở dữ liệu, chèn dữ liệu mẫu (seeding)
và cung cấp các hàm API truy vấn dữ liệu cho giao diện UI.
"""
import sqlite3
import os

DB_PATH = "smartstore.db"

def get_connection():
    """Tạo kết nối đến cơ sở dữ liệu SQLite, trả về dạng dict-like row."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Khởi tạo cấu trúc các bảng dữ liệu nếu chưa tồn tại. Tự động nâng cấp cấu trúc mới."""
    # Cơ chế tự động dọn dẹp cấu trúc Database cũ nếu phát hiện cột category thô trong bảng products
    if os.path.exists(DB_PATH):
        conn = None
        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            # Kiểm tra xem có cột category cũ hay không
            cursor.execute("SELECT category FROM products LIMIT 1")
            # Nếu chạy thành công mà không lỗi -> Cần dọn dẹp cấu trúc cũ bằng SQL DROP
            cursor.execute("DROP TABLE IF EXISTS products")
            cursor.execute("DROP TABLE IF EXISTS categories")
            conn.commit()
            print("Database migration: Dropped old tables successfully!")
        except Exception:
            pass
        finally:
            if conn:
                conn.close()

    conn = get_connection()
    cursor = conn.cursor()

    # 1. Bảng danh mục sản phẩm (Chỉ cần PK và Name)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL
        )
    """)


    # 2. Bảng sản phẩm (Lưu khóa ngoại category_id liên kết bảng categories)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            category_id INTEGER,
            price REAL DEFAULT 0,
            cost REAL DEFAULT 0,
            stock INTEGER DEFAULT 0,
            image_path TEXT DEFAULT '',
            FOREIGN KEY (category_id) REFERENCES categories(id)
        )
    """)
    ensure_column(cursor, "products", "image_path", "TEXT DEFAULT ''")

    # 3. Bảng khách hàng
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            phone TEXT UNIQUE,
            address TEXT,
            spend REAL DEFAULT 0,
            points INTEGER DEFAULT 0,
            tier TEXT DEFAULT 'Bronze'
        )
    """)
    ensure_column(cursor, "customers", "gender", "TEXT DEFAULT 'Nam'")
    ensure_column(cursor, "customers", "joined_at", "TEXT DEFAULT ''")

    # 4. Bảng mã khuyến mãi (vouchers)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vouchers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            note TEXT,
            type TEXT,
            value TEXT,
            limit_val TEXT,
            period TEXT,
            status TEXT,
            used INTEGER DEFAULT 0,
            gradient_start TEXT,
            gradient_end TEXT,
            icon TEXT
        )
    """)

    # 5. Bảng đơn hàng (Bổ sung customer_phone và staff_name để khớp 8 cột giao diện)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            customer_name TEXT NOT NULL,
            customer_phone TEXT,
            staff_name TEXT,
            payment_method TEXT,
            status TEXT,
            total_amount REAL DEFAULT 0,
            created_at TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_code TEXT,
            product_name TEXT NOT NULL,
            quantity INTEGER DEFAULT 1,
            unit_price REAL DEFAULT 0,
            line_total REAL DEFAULT 0,
            image_path TEXT DEFAULT '',
            FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()
    
    # Dữ liệu mẫu không tự chèn để có thể khởi tạo app từ database trống.

def seed_data():
    return
    """Tự động chèn dữ liệu mẫu (Mock data) nếu cơ sở dữ liệu trống."""
    conn = get_connection()
    cursor = conn.cursor()

    # 1. Gieo dữ liệu Danh mục mẫu
    cursor.execute("SELECT COUNT(*) FROM categories")
    if cursor.fetchone()[0] == 0:
        categories = [
            ("Sách",),
            ("Văn phòng phẩm",),
            ("Balo - Túi",),
            ("Đồ dùng học tập",),
            ("Đồ chơi",),
            ("Thời trang bé gái",),
            ("Giấy - Vở",)
        ]
        cursor.executemany("INSERT INTO categories (name) VALUES (?)", categories)

    # 2. Gieo dữ liệu Sản phẩm mẫu (Với liên kết ID danh mục)
    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] == 0:
        # Tra cứu nhanh ID danh mục từ Tên danh mục để đảm bảo nhất quán
        cursor.execute("SELECT id, name FROM categories")
        cat_map = {row["name"]: row["id"] for row in cursor.fetchall()}
        
        products = [
            ("SP000038", "Áo Nơ bé gái",          cat_map.get("Balo - Túi"),       150000, 90000,    10),
            ("SP000035", "Sữa TH true MILK 180ml", cat_map.get("Đồ dùng học tập"), 7000,   6000,     72),
            ("SP000036", "Áo thun bé gái 3-6T",    cat_map.get("Thời trang bé gái"),120000, 70000,    45),
            ("SP000025", "Bộ Lego City town square",cat_map.get("Đồ chơi"),          3199000,3080000,0),
            ("SP000024", "Xe Lamborghini Gallardo", cat_map.get("Đồ chơi"),          99000,  67000,    0),
            ("SP000023", "Bút bi Thiên Long TL-027",cat_map.get("Văn phòng phẩm"),   5000,   3200,     120),
            ("SP000022", "Vở học sinh 200 trang",  cat_map.get("Giấy - Vở"),        12000,  8000,     85),
            ("SP000021", "Giấy note 3x3",          cat_map.get("Văn phòng phẩm"),   15000,  9000,     60),
        ]
        cursor.executemany("""
            INSERT INTO products (code, name, category_id, price, cost, stock)
            VALUES (?, ?, ?, ?, ?, ?)
        """, products)

    # 3. Khách hàng
    cursor.execute("SELECT COUNT(*) FROM customers")
    if cursor.fetchone()[0] == 0:
        customers = [
            ("KH001", "Trần Văn Long", "0901234567", "Hà Nội", 6500000, 150, "Gold"),
            ("KH002", "Nguyễn Thị Hoa", "0912345678", "Đà Nẵng", 3200000, 75, "Silver"),
            ("KH003", "Phạm Minh Đức", "0987654321", "TP. HCM", 850000, 20, "Bronze"),
        ]
        cursor.executemany("""
            INSERT INTO customers (code, name, phone, address, spend, points, tier)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, customers)

    # 4. Vouchers
    cursor.execute("SELECT COUNT(*) FROM vouchers")
    if cursor.fetchone()[0] == 0:
        vouchers = [
            ("WELCOME20", "Giảm 20% cho khách hàng mới", "Áp dụng cho đơn hàng đầu tiên", "Giảm %", "20%", "Tối đa 50.000đ", "01/05/2026\n31/05/2026", "Đang hoạt động", 328, "#12D6B5", "#0FAF9F", "%"),
            ("FREESHIP", "Miễn phí vận chuyển", "Áp dụng cho đơn từ 200k", "Miễn phí ship", "-", "Tối đa 30.000đ", "01/05/2026\n31/05/2026", "Đang hoạt động", 456, "#F653A6", "#B968FF", "↗"),
            ("GIAM50K", "Giảm 50k cho đơn từ 500k", "Áp dụng cho tất cả sản phẩm", "Giảm số tiền", "50.000đ", "Đơn từ 500.000đ", "10/04/2026\n20/05/2026", "Đang hoạt động", 254, "#FF9800", "#FFB020", "₫"),
            ("SUMMER10", "Giảm 10% mùa hè", "Sách kỹ năng, kinh doanh", "Giảm %", "10%", "Tối đa 30.000đ", "01/04/2026\n30/04/2026", "Sắp hết hạn", 178, "#A855F7", "#7C3AED", "%"),
            ("BOOK100K", "Giảm 100k cho đơn từ 1 triệu", "Sách ngoại văn", "Giảm số tiền", "100.000đ", "Đơn từ 1.000.000đ", "01/03/2026\n31/03/2026", "Đã hết hạn", 87, "#22C7D9", "#1D9BF0", "₫"),
        ]
        cursor.executemany("""
            INSERT INTO vouchers (code, name, note, type, value, limit_val, period, status, used, gradient_start, gradient_end, icon)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, vouchers)

    # 5. Đơn hàng mẫu (Đã cập nhật đầy đủ 8 trường thông tin để khớp UI)
    cursor.execute("SELECT COUNT(*) FROM orders")
    if cursor.fetchone()[0] == 0:
        orders = [
            ("HD20260519-001", "Trần Văn Long", "0933 111 222", "Nguyễn Văn A", "💵 Tiền mặt", "Hoàn thành", 365750, "19:30 19/05/2026"),
            ("HD20260519-002", "Nguyễn Thu Trang", "0987 654 321", "Lê Quang Minh", "🏦 Chuyển khoản", "Hoàn thành", 1250000, "18:45 19/05/2026"),
            ("HD20260519-003", "Phạm Thị Hương", "0909 876 543", "Nguyễn Văn A", "👛 Ví điện tử", "Đang xử lý", 180000, "18:15 19/05/2026"),
            ("HD20260519-004", "Lê Quang Minh", "0912 345 678", "Vũ Hoàng Anh", "💳 Thẻ ngân hàng", "Hoàn thành", 450000, "17:00 19/05/2026"),
            ("HD20260519-005", "Đỗ Ngọc Mai", "0977 333 444", "Nguyễn Văn A", "💵 Tiền mặt", "Đã hủy", 90000, "16:20 19/05/2026"),
            ("HD20260519-006", "Vũ Hoàng Anh", "0888 222 333", "Lê Quang Minh", "🏦 Chuyển khoản", "Hoàn thành", 2150000, "15:10 19/05/2026"),
            ("HD20260519-007", "Nguyễn Tuấn Anh", "0899 777 888", "Nguyễn Văn A", "💵 Tiền mặt", "Đang xử lý", 60000, "14:30 19/05/2026"),
        ]
        cursor.executemany("""
            INSERT INTO orders (code, customer_name, customer_phone, staff_name, payment_method, status, total_amount, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, orders)

    conn.commit()
    conn.close()
    print("Database seeding completed successfully!")



# ==========================================
# CÁC HÀM TRUY VẤN (QUERY HELPERS) CHO UI
# ==========================================

# --- SẢN PHẨM ---
def get_all_products():
    """Lấy danh sách tất cả sản phẩm, tự động tính trạng thái còn/hết hàng theo stock."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.code, p.name, c.name AS category_name, p.price, p.cost, p.stock, p.image_path,
               CASE WHEN p.stock > 0 THEN 'Còn hàng' ELSE 'Hết hàng' END AS status
        FROM products p
        LEFT JOIN categories c ON p.category_id = c.id
    """)
    rows = cursor.fetchall()
    
    result = []
    for r in rows:
        price_str = f"{int(r['price']):,} đ".replace(",", ".")
        cost_str = f"{int(r['cost']):,} đ".replace(",", ".")
        result.append((
            r['code'], r['name'], r['category_name'] or "Chưa phân loại",
            price_str, cost_str, r['stock'], r['status'], r['image_path'] or ""
        ))
    conn.close()
    return result

def ensure_column(cursor, table_name, column_name, column_definition):
    """Thêm cột mới vào bảng hiện có nếu cột chưa tồn tại."""
    cursor.execute(f"PRAGMA table_info({table_name})")
    existing_columns = {row[1] for row in cursor.fetchall()}
    if column_name not in existing_columns:
        cursor.execute(f"ALTER TABLE {table_name} ADD COLUMN {column_name} {column_definition}")

def add_product(code, name, category_name, price, cost, stock, image_path=""):
    """Thêm một sản phẩm mới vào Database, tự động liên kết hoặc tạo danh mục mới theo tên."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        # 1. Tìm hoặc tự động tạo mới category_id từ tên danh mục
        cursor.execute("SELECT id FROM categories WHERE name = ?", (category_name,))
        row = cursor.fetchone()
        if row:
            category_id = row["id"]
        else:
            cursor.execute("INSERT INTO categories (name) VALUES (?)", (category_name,))
            category_id = cursor.lastrowid
            
        # 2. Chèn sản phẩm mới
        cursor.execute("""
            INSERT INTO products (code, name, category_id, price, cost, stock, image_path)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (code, name, category_id, price, cost, stock, image_path or ""))
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False
    conn.close()
    return success

def get_categories_with_counts():
    """Lấy danh sách các danh mục kèm tổng số lượng tồn kho (stock) của sản phẩm trong đó."""
    conn = get_connection()
    cursor = conn.cursor()

    # Tính tổng tồn kho cho từng danh mục
    cursor.execute("""
        SELECT c.id, c.name, COALESCE(SUM(p.stock), 0) AS total_qty
        FROM categories c
        LEFT JOIN products p ON c.id = p.category_id
        GROUP BY c.id, c.name
        ORDER BY c.id ASC
    """)
    rows = cursor.fetchall()

    # Cấu trúc trả về: [("Tên danh mục", Số lượng, is_active)]
    result = []

    for r in rows:
        result.append((r["name"], r["total_qty"], False))

    conn.close()
    return result

def get_total_product_stock():
    """Tính tổng số lượng tồn kho (stock) của tất cả sản phẩm."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COALESCE(SUM(stock), 0) FROM products")
    total_stock = cursor.fetchone()[0]
    conn.close()
    return total_stock

def add_category(name):
    """Thêm danh mục sản phẩm mới."""
    category_name = name.strip()
    if not category_name:
        return False

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO categories (name) VALUES (?)", (category_name,))
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False
    conn.close()
    return success

def clear_all_data():
    """Xóa toàn bộ dữ liệu nghiệp vụ để làm lại từ đầu."""
    conn = get_connection()
    cursor = conn.cursor()
    for table_name in ("products", "categories", "orders", "order_items", "customers", "vouchers"):
        cursor.execute(f"DELETE FROM {table_name}")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name IN ('products', 'categories', 'orders', 'order_items', 'customers', 'vouchers')")
    conn.commit()
    conn.close()



# --- ĐƠN HÀNG ---
def get_all_orders():
    """Lấy danh sách tất cả đơn hàng (Khớp 8 cột giao diện)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT code, customer_name, customer_phone, staff_name, payment_method, status, total_amount, created_at 
        FROM orders 
        ORDER BY id DESC
    """)
    rows = cursor.fetchall()
    
    result = []
    for r in rows:
        total_str = f"{int(r['total_amount']):,} đ".replace(",", ".")
        # Trả về cấu trúc 8-tuple chính xác theo yêu cầu unpack của table_order.py
        result.append((
            r['code'], r['customer_name'], r['customer_phone'] or "",
            r['staff_name'] or "", total_str, r['payment_method'],
            r['status'], r['created_at']
        ))
    conn.close()
    return result

def add_order(code, customer_name, customer_phone, staff_name, payment_method, status, total_amount, created_at):
    """Thêm đơn hàng mới vào Database."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO orders (code, customer_name, customer_phone, staff_name, payment_method, status, total_amount, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (code, customer_name, customer_phone, staff_name, payment_method, status, total_amount, created_at))
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False
    conn.close()
    return success


def add_order_with_items(code, customer_name, customer_phone, staff_name, payment_method, status, total_amount, created_at, items):
    """Them don hang va chi tiet san pham."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO orders (code, customer_name, customer_phone, staff_name, payment_method, status, total_amount, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (code, customer_name, customer_phone, staff_name, payment_method, status, total_amount, created_at))
        order_id = cursor.lastrowid
        cursor.executemany("""
            INSERT INTO order_items (order_id, product_code, product_name, quantity, unit_price, line_total, image_path)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, [
            (
                order_id,
                item.get("product_code", ""),
                item.get("product_name", ""),
                int(item.get("quantity", 1) or 1),
                float(item.get("unit_price", 0) or 0),
                float(item.get("line_total", 0) or 0),
                item.get("image_path", "") or "",
            )
            for item in items
        ])
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        conn.rollback()
        success = False
    conn.close()
    return success


def get_order_items(order_code):
    """Lay danh sach san pham trong mot don hang."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT oi.product_code, oi.product_name, oi.quantity, oi.unit_price, oi.line_total, oi.image_path
        FROM order_items oi
        INNER JOIN orders o ON o.id = oi.order_id
        WHERE o.code = ?
        ORDER BY oi.id ASC
    """, (order_code,))
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "product_code": r["product_code"] or "",
            "product_name": r["product_name"] or "",
            "quantity": int(r["quantity"] or 0),
            "unit_price": float(r["unit_price"] or 0),
            "line_total": float(r["line_total"] or 0),
            "image_path": r["image_path"] or "",
        })
    conn.close()
    return result


# --- KHACH HANG ---
def get_all_customers(sort_desc=False):
    """Lay danh sach khach hang tu database cho UI."""
    conn = get_connection()
    cursor = conn.cursor()
    direction = "DESC" if sort_desc else "ASC"
    cursor.execute(f"""
        SELECT id, code, name, phone, points, tier, gender, joined_at, spend
        FROM customers
        ORDER BY name COLLATE NOCASE {direction}
    """)
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r["id"],
            "code": r["code"],
            "name": r["name"],
            "phone": r["phone"] or "",
            "points": int(r["points"] or 0),
            "tier": r["tier"] or "Thành viên",
            "gender": r["gender"] or "Nam",
            "joined_at": r["joined_at"] or "",
            "spend": float(r["spend"] or 0),
        })
    conn.close()
    return result


def add_customer(name, phone, gender, points=0, tier="Thành viên", joined_at=""):
    """Them khach hang moi vao database."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT COALESCE(MAX(id), 0) + 1 FROM customers")
        next_id = cursor.fetchone()[0]
        code = f"KH{next_id:03d}"
        cursor.execute("""
            INSERT INTO customers (code, name, phone, points, tier, gender, joined_at, spend)
            VALUES (?, ?, ?, ?, ?, ?, ?, 0)
        """, (code, name, phone, int(points or 0), tier, gender, joined_at))
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False
    conn.close()
    return success


# --- VOUCHER ---
def get_all_vouchers():
    """Lấy danh sách tất cả voucher dạng dicts phù hợp UI."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT code, name, note, type, value, limit_val, period, status, used, gradient_start, gradient_end, icon 
        FROM vouchers
    """)
    rows = cursor.fetchall()
    
    result = []
    for r in rows:
        result.append({
            "code": r["code"],
            "name": r["name"],
            "note": r["note"] or "",
            "type": r["type"],
            "value": r["value"],
            "limit": r["limit_val"],
            "period": r["period"],
            "status": r["status"],
            "used": str(r["used"]),
            "gradient": (r["gradient_start"], r["gradient_end"]),
            "icon": r["icon"]
        })
    conn.close()
    return result

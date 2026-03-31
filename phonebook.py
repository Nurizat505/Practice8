from connect import connect

def main():
    conn = connect()
    cur = conn.cursor()


    cur.execute("CALL upsert_contact(%s::VARCHAR, %s::VARCHAR)", ('Lina', '+77001234567'))


    cur.execute("CALL bulk_insert_contacts(%s, %s)", (['Alina','Dana'], ['+77005554433','not-a-phone']))


    cur.execute("SELECT * FROM get_contacts_paginated(%s,%s)", (5,0))
    print("Пагинация (первые 5):")
    for row in cur.fetchall():
        print(row)

    
    cur.execute("SELECT * FROM get_contacts_by_pattern(%s)", ('Nur',))
    print("\nПоиск по паттерну 'Nur':")
    for row in cur.fetchall():
        print(row)


    cur.execute("CALL delete_contact(%s)", ('Lina',))

    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    main()
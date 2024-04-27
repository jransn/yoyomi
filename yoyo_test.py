from sqlalchemy import create_engine

engine = create_engine('sqlite:///yoyo_test.db')

with engine.connect() as connection:
    result = connection.execute('SELECT * FROM test_table')
    for row in result:
        print(row)
from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    String,
    Integer,
    Float,
    insert,
    inspect,
    text,
)

engine = create_engine("sqlite:///:memory:")
metadata_obj = MetaData()

def insert_rows_into_table(rows, table, engine=engine):
    for row in rows:
        stmt = insert(table).values(**row)
        with engine.begin() as connection:
            connection.execute(stmt)

def prepare_tables():
    receipts_table = "receipts"
    receipts = Table(
        receipts_table,
        metadata_obj,
        Column("receipt_id", Integer, primary_key=True),
        Column("customer_name", String(16), primary_key=True),
        Column("price", Float),
        Column("tip", Float),
    )

    waiters_table = "waiters"
    waiters = Table(
        waiters_table,
        metadata_obj,
        Column("receipt_id", Integer, primary_key=True),
        Column("waiter_name", String(16), primary_key=True),
    )
    metadata_obj.create_all(engine)

    receipts_rows = [
        {"receipt_id": 1, "customer_name": "Alan Payne", "price": 12.06, "tip": 1.20},
        {"receipt_id": 2, "customer_name": "Alex Mason", "price": 23.86, "tip": 0.24},
        {"receipt_id": 3, "customer_name": "Woodrow Wilson", "price": 53.43, "tip": 5.43},
        {"receipt_id": 4, "customer_name": "Margaret James", "price": 21.11, "tip": 1.00},
    ]
    insert_rows_into_table(receipts_rows, receipts)

    waiters_rows = [
        {"receipt_id": 1, "waiter_name": "Corey Johnson"},
        {"receipt_id": 2, "waiter_name": "Michael Watts"},
        {"receipt_id": 3, "waiter_name": "Michael Watts"},
        {"receipt_id": 4, "waiter_name": "Margaret James"},
    ]
    insert_rows_into_table(waiters_rows, waiters)

def build_description():
    descrption = """
    Allows you to perform SQL queries on the table.
    Beware that this tool's output is a string representation of the execution output.
    It can use the following tables:
    """
    inspector = inspect(engine)

    for table in ["receipts", "waiters"]:
        columns_info = [(col["name"], col["type"]) for col in inspector.get_columns(table)]

        table_description = f"Table '{table}':\n"

        table_description += "Columns:\n" + "\n".join([f"  - {name}: {col_type}" for name, col_type in columns_info])
        descrption += "\n\n" + table_description

    # descrption += """
    # Args:
    #     query: The query to perform. This should be correct SQL.
    # """

    # print(descrption)
    return descrption


from smolagents import tool

@tool
def sql_engine(query: str) -> str:
    """
    Allows you to perform SQL queries on the table. Returns a string representation of the result.
    The table is named 'receipts'. Its description is as follows:
        Columns:
        - receipt_id: INTEGER
        - customer_name: VARCHAR(16)
        - price: FLOAT
        - tip: FLOAT

    Args:
        query: The query to perform. This should be correct SQL.
    """
    output = ""
    with engine.connect() as con:
        rows = con.execute(text(query))
        for row in rows:
            output += "\n" + str(row)
    # print(output)
    return output

def main():
    prepare_tables()
    # print(sql_engine.description)
    sql_engine.description = build_description()
    # print(sql_engine.description)

if __name__ == "__main__":
    main()

from smolagents import ToolCallingAgent, LiteLLMModel, CodeAgent

sql_engine.description
agent = ToolCallingAgent( 
    tools=[sql_engine],
    model=LiteLLMModel(
        model_id="litellm_proxy/cody::gemini-2-5-pro",
        api_base="http://localhost:4000",
        api_key="noop"
    )
)
agent.run("Can you give me the name of the client who got the most expensive receipt?")
agent.run("Which waiter got more total money from tips?")


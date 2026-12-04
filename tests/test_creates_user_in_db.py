import pytest


@pytest.mark.medium
def test_creates_user_in_database(postgres_container):
    """Test user creation with real PostgreSQL."""
    import psycopg2

    conn = psycopg2.connect(dsn=postgres_container.get_connection_url())
    cursor = conn.cursor()

    # Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL
        )
    """)

    # Insert user
    cursor.execute(
        "INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id",
        ("Alice", "alice@example.com"),
    )
    user_id = cursor.fetchone()[0]
    conn.commit()

    # Verify
    cursor.execute("SELECT name FROM users WHERE id = %s", (user_id,))
    name = cursor.fetchone()[0]

    assert name == "Alice"

    cursor.close()
    conn.close()
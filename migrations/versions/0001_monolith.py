"""Initial booking schema. Keep historical DDL independent of current ORM models."""

from alembic import op

revision = "0001"
down_revision = None


def upgrade():
    op.execute("CREATE EXTENSION IF NOT EXISTS btree_gist")
    op.execute("""
        CREATE TABLE accounts (
            id uuid PRIMARY KEY, name varchar UNIQUE NOT NULL, role varchar NOT NULL,
            password_hash varchar NOT NULL, enabled boolean NOT NULL
        );
        CREATE TABLE sites (
            id uuid PRIMARY KEY, name varchar NOT NULL, address varchar NOT NULL,
            version integer NOT NULL, active boolean NOT NULL, timezone varchar NOT NULL,
            opens integer NOT NULL, closes integer NOT NULL, holidays date[] NOT NULL,
            CHECK (0 <= opens AND opens < closes AND closes <= 1440)
        );
        CREATE TABLE site_grants (
            account_id uuid REFERENCES accounts, site_id uuid REFERENCES sites,
            PRIMARY KEY (account_id, site_id)
        );
        CREATE TABLE lockers (
            id uuid PRIMARY KEY, site_id uuid NOT NULL REFERENCES sites, number varchar NOT NULL,
            operational varchar NOT NULL, occupancy varchar NOT NULL, released boolean NOT NULL,
            UNIQUE (site_id, number)
        );
        CREATE TABLE policies (
            version varchar PRIMARY KEY, minimum integer, maximum integer, step integer
        );
        CREATE TABLE active_policy (
            id integer PRIMARY KEY CHECK (id = 1), version varchar NOT NULL REFERENCES policies
        );
        INSERT INTO policies VALUES ('v1', 60, 1440, 30);
        INSERT INTO active_policy VALUES (1, 'v1');
        CREATE TABLE bookings (
            id uuid PRIMARY KEY, student_id uuid NOT NULL REFERENCES accounts,
            site_id uuid NOT NULL REFERENCES sites, start_at timestamptz NOT NULL,
            end_at timestamptz NOT NULL, status varchar NOT NULL,
            version varchar NOT NULL REFERENCES policies, note varchar,
            CHECK (start_at < end_at)
        );
        CREATE TABLE commitments (
            booking_id uuid PRIMARY KEY REFERENCES bookings,
            student_id uuid NOT NULL REFERENCES accounts, slot tstzrange NOT NULL,
            CONSTRAINT student_overlap EXCLUDE USING gist (student_id WITH =, slot WITH &&)
        );
        CREATE TABLE assignments (
            id uuid PRIMARY KEY, booking_id uuid NOT NULL UNIQUE REFERENCES bookings,
            locker_id uuid NOT NULL REFERENCES lockers, number varchar NOT NULL, slot tstzrange NOT NULL,
            CONSTRAINT locker_overlap EXCLUDE USING gist (locker_id WITH =, slot WITH &&)
        );
        CREATE TABLE receipts (
            id uuid PRIMARY KEY, actor uuid NOT NULL, operation varchar NOT NULL,
            key varchar NOT NULL, fingerprint varchar NOT NULL, response jsonb,
            UNIQUE (actor, operation, key)
        );
        CREATE TABLE events (
            id uuid PRIMARY KEY, actor uuid NOT NULL, booking_id uuid NOT NULL,
            action varchar NOT NULL, recorded_at timestamptz NOT NULL
        )
    """)


def downgrade():
    op.execute("""DROP TABLE events, receipts, assignments, commitments, bookings,
                  active_policy, policies, lockers, site_grants, sites, accounts""")

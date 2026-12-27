CREATE TABLE IF NOT EXISTS students (
    id uuid PRIMARY KEY,
    login text UNIQUE NOT NULL,
    display_name text NOT NULL,
    password_hash text NOT NULL,
    version bigint NOT NULL DEFAULT 1,
    workspace jsonb NOT NULL
);
CREATE TABLE IF NOT EXISTS record_revisions (
    owner uuid REFERENCES students ON DELETE CASCADE,
    revision integer CHECK (revision > 0),
    grades jsonb NOT NULL,
    confirmed_at timestamptz DEFAULT now(),
    PRIMARY KEY(owner,revision)
);
CREATE TABLE IF NOT EXISTS sessions (
    digest bytea PRIMARY KEY,
    owner uuid REFERENCES students ON DELETE CASCADE NOT NULL,
    expires timestamptz NOT NULL
);
CREATE INDEX IF NOT EXISTS sessions_owner ON sessions(owner);
CREATE TABLE IF NOT EXISTS advisor_turns (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    owner uuid NOT NULL REFERENCES students ON DELETE CASCADE,
    record_version bigint NOT NULL,
    question text NOT NULL,
    result jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS advisor_owner ON advisor_turns(owner,id DESC);
ALTER TABLE students ADD COLUMN IF NOT EXISTS masters_profile jsonb NOT NULL DEFAULT '{}';
ALTER TABLE students ADD COLUMN IF NOT EXISTS masters_version bigint NOT NULL DEFAULT 0;
ALTER TABLE record_revisions ADD COLUMN IF NOT EXISTS summary jsonb;
ALTER TABLE record_revisions ADD COLUMN IF NOT EXISTS source text NOT NULL DEFAULT 'manual';
CREATE TABLE IF NOT EXISTS degree_plans (
    owner uuid REFERENCES students ON DELETE CASCADE NOT NULL,
    version bigint NOT NULL,
    plan jsonb NOT NULL,
    saved_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY(owner,version)
);

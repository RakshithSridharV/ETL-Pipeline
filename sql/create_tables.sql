-- RAW TABLE (landing zone)
CREATE TABLE weather_raw (
    id SERIAL PRIMARY KEY,
    raw_json JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- PROCESSED TABLE
CREATE TABLE weather_processed (
    id SERIAL PRIMARY KEY,
    temperature FLOAT,
    windspeed FLOAT,
    humidity    INTEGER,
    recorded_at TIMESTAMP UNIQUE
);

-- PIPELINE LOG TABLE
CREATE TABLE pipeline_logs (
    id SERIAL PRIMARY KEY,
    status VARCHAR(50),
    records_processed INT,
    error_message TEXT,
    run_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
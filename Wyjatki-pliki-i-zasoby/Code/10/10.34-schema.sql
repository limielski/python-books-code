CREATE TABLE IF NOT EXISTS stations (
    code TEXT PRIMARY KEY NOT NULL,
    name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS readings (
    station_code TEXT NOT NULL REFERENCES stations(code),
    number INTEGER NOT NULL
        CHECK (typeof(number) = 'integer' AND number >= 1),
    millivolts INTEGER NOT NULL
        CHECK (typeof(millivolts) = 'integer' AND millivolts >= 0),
    PRIMARY KEY (station_code, number)
);

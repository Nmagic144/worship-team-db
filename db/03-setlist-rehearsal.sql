USE worship_team;

CREATE TABLE Setlist (
  Setlist_ID INT AUTO_INCREMENT PRIMARY KEY,
  Service_ID INT NOT NULL UNIQUE,
  Name VARCHAR(100) NOT NULL,
  Total_Duration TIME NULL,
  FOREIGN KEY (Service_ID) REFERENCES Service (Service_ID) ON DELETE CASCADE
);

CREATE TABLE Rehearsal (
  Service_ID INT NOT NULL,
  Rehearsal_Number INT NOT NULL,
  Room VARCHAR(50) NOT NULL,
  Rehearsal_Date DATE NOT NULL,
  PRIMARY KEY (Service_ID, Rehearsal_Number),
  FOREIGN KEY (Service_ID) REFERENCES Service (Service_ID) ON DELETE CASCADE
);

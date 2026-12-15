USE worship_team;

-- Present is NULL for if practice has not yet occurred
CREATE TABLE Attends (
  Member_ID INT NOT NULL,
  Service_ID INT NOT NULL,
  Rehearsal_Number INT NOT NULL, 
  Present BOOLEAN,
  PRIMARY KEY (Member_ID, Service_ID, Rehearsal_Number),
  FOREIGN KEY (Member_ID) REFERENCES Member (Member_ID) ON DELETE CASCADE,
  FOREIGN KEY (Service_ID, Rehearsal_Number) REFERENCES Rehearsal (Service_ID, Rehearsal_Number) ON DELETE CASCADE
);

CREATE TABLE Contains (
  Setlist_ID INT NOT NULL,
  Song_ID INT NOT NULL,
  Song_Order INT NOT NULL,
  Key_Used VARCHAR(4),
  PRIMARY KEY (Setlist_ID, Song_ID, Song_Order),
  FOREIGN KEY (Setlist_ID) REFERENCES Setlist (Setlist_ID) ON DELETE CASCADE,
  FOREIGN KEY (Song_ID) REFERENCES Song (Song_ID) ON DELETE CASCADE
);
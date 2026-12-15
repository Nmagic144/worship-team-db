USE worship_team;

INSERT INTO
  Member (Member_ID, First_Name, Last_Name, Phone, Email)
VALUES
  (
    1,
    'Luke',
    'Bone',
    '5552342324',
    'thisisanemail@gmail.comm'
  ),
  (
    2,
    'Rory',
    'Casady',
    '0118999223',
    'anotheremaill@emailemail.com'
  ),
  (
    3,
    'Jack',
    'Dearing',
    '4176734576',
    'jackindearing@yahoo.org'
  ),
  (
    4,
    'Nathan',
    'Martin',
    '12345697770',
    'nmdnoway@umsystem.edu'
  ),
  (5, 'David', 'Kissinger', NULL, '3@gmail.com'),
  (6, 'Denali', 'Cook', NULL, '234@mailing.com');

INSERT INTO
  Team_Role (Role_ID, Category, Role_Name)
VALUES
  (1, 'Music', 'Lead Electric'),
  (2, 'Music', 'Rythym Electric'),
  (3, 'Music', 'Drums'),
  (4, 'Vocals', 'Lead'),
  (5, 'Vocals', 'Harmony'),
  (6, 'Tech', 'Lights'),
  (7, 'Tech', 'Sound');

INSERT INTO
  Service (Service_ID, Service_Date, Service_Time, Location)
VALUES
  (1, '2026-12-10', '19:00:00', '812 Ministries'),
  (2, '2026-12-03', '19:30:00', '812 Ministries');

INSERT INTO
  Artist (Artist_ID, Name)
VALUES
  (1, 'Jervis Campbell'),
  (2, 'The Gray Havens'),
  (3, 'Hillsong UNITED'),
  (4, 'Sarah Sparks'),
  (5, 'SioVera'),
  (6, 'LOST & FOUND'),
  (7, 'Joel Houston'),
  (8, 'Matt Crocker'),
  (9, 'Wolves At The Gate'),
  (10, 'Relient K');

INSERT INTO
  Song (Song_ID, Title, Original_Key, Tempo_BPM)
VALUES
  (1, 'Eden', 'G', 120),
  (2, 'Storehouse', 'D', 76),
  (3, 'Good Grace (Live)', 'E', 72),
  (4, 'Your Burden Is Mine', 'C', 70),
  (
    5,
    'Graves Into Gardens // Great Are You Lord',
    'B',
    70
  ),
  (6, 'UNFAILING LOVE (PSALM 63)', 'A', 74),
  (7, 'Come Thou Long Expected Jesus', 'F', 84),
  (8, 'Angels We Have Heard on High', 'G', 140);

INSERT INTO
  Setlist (Setlist_ID, Service_ID, Name, Total_Duration)
VALUES
  (1, 2, 'Weekly Worship - Dec 3', '00:24:00'),
  (2, 1, 'Weekly Worship - Dec 10', '00:06:00');

INSERT INTO
  Rehearsal (
    Service_ID,
    Rehearsal_Number,
    Room,
    Rehearsal_Date
  )
VALUES
  (2, 1, 'Sanctuary', '2026-12-01'),
  (2, 2, 'Sanctuary', '2026-12-03'),
  (1, 1, 'Sanctuary', '2026-12-08'),
  (1, 2, 'Sanctuary', '2026-12-10');

INSERT INTO
  Member_Instruments (Member_ID, Instrument)
VALUES
  (1, 'Acoustic Guitar'),
  (1, 'Electric Guitar'),
  (3, 'Drums'),
  (4, 'Acoustic Guitar'),
  (4, 'Drums'),
  (4, 'Electric Guitar');

INSERT INTO
  Written_By (Song_ID, Artist_ID)
VALUES
  (1, 1),
  (1, 2),
  (2, 2),
  (3, 3),
  (3, 7),
  (3, 8),
  (4, 4),
  (5, 5),
  (6, 6),
  (7, 9),
  (8, 10);

INSERT INTO
  Song_Themes (Song_ID, Theme)
VALUES
  (2, 'Faith'),
  (2, 'Provision'),
  (3, 'Grace'),
  (3, 'Hope'),
  (4, 'Comfort'),
  (4, 'Rest'),
  (5, 'Praise'),
  (5, 'Resurrection'),
  (6, 'Devotion'),
  (6, 'Love'),
  (7, 'Advent'),
  (7, 'Christmas'),
  (8, 'Christmas'),
  (8, 'Praise');

INSERT INTO
  Serves_As (Service_ID, Member_ID, Role_ID)
VALUES
  (2, 1, 1),
  (2, 4, 2),
  (2, 3, 3),
  (2, 2, 4),
  (2, 6, 5),
  (2, 5, 7),
  (1, 4, 1),
  (1, 1, 2),
  (1, 3, 3),
  (1, 6, 4),
  (1, 2, 5),
  (1, 5, 7),
  (1, 5, 6);

INSERT INTO
  Service_Confirmation (Service_ID, Member_ID, Confirmed)
VALUES
  (2, 1, TRUE),
  (2, 4, TRUE),
  (2, 3, TRUE),
  (2, 2, TRUE),
  (2, 6, TRUE),
  (2, 5, TRUE),
  (1, 4, TRUE),
  (1, 1, TRUE),
  (1, 3, TRUE),
  (1, 6, TRUE),
  (1, 2, FALSE),
  (1, 5, TRUE);

INSERT INTO
  Attends (Member_ID, Service_ID, Rehearsal_Number, Present)
VALUES
  (1, 2, 1, TRUE),
  (2, 2, 1, TRUE),
  (3, 2, 1, FALSE),
  (4, 2, 1, TRUE),
  (5, 2, 1, TRUE),
  (6, 2, 1, TRUE),
  (1, 2, 2, TRUE),
  (2, 2, 2, TRUE),
  (3, 2, 2, TRUE),
  (4, 2, 2, FALSE),
  (5, 2, 2, TRUE),
  (6, 2, 2, TRUE),
  (1, 1, 1, TRUE),
  (2, 1, 1, TRUE),
  (3, 1, 1, TRUE),
  (4, 1, 1, TRUE),
  (5, 1, 1, TRUE),
  (6, 1, 1, TRUE),
  (1, 1, 2, TRUE),
  (2, 1, 2, TRUE),
  (3, 1, 2, FALSE),
  (4, 1, 2, TRUE),
  (5, 1, 2, TRUE),
  (6, 1, 2, FALSE);

INSERT INTO
  Contains (Setlist_ID, Song_Order, Song_ID, Key_Used)
VALUES
  (1, 1, 1, 'G'),
  (1, 2, 2, 'D'),
  (1, 3, 3, 'E'),
  (1, 4, 4, 'C'),
  (1, 5, 5, 'B'),
  (1, 6, 6, 'A'),
  (2, 1, 7, 'F'),
  (2, 2, 8, 'G');

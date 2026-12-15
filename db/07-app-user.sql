-- Limited user
CREATE USER IF NOT EXISTS 'worship_app' @'localhost' IDENTIFIED BY 'TEMPORARY';

ALTER USER 'worship_app' @'localhost' IDENTIFIED BY 'TEMPORARY';

GRANT
SELECT
,
INSERT
,
UPDATE,
DELETE ON worship_team.* TO 'worship_app' @'localhost';

SET NAMES utf8mb4;
USE campus_auction;
UPDATE t_user
SET avatar = '/images/avatar-default.png'
WHERE avatar = '/images/placeholder.png'
   OR avatar IS NULL
   OR avatar = '';

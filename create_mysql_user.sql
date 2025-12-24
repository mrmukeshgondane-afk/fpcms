-- SQL Script to Create New MySQL User for CMS
-- Run this in HeidiSQL, MySQL Workbench, or mysql command line

-- Create the new user
CREATE USER IF NOT EXISTS 'cms_user'@'localhost' IDENTIFIED BY 'cms_password123';

-- Grant all privileges on the cms database
GRANT ALL PRIVILEGES ON cms.* TO 'cms_user'@'localhost';

-- Apply the changes
FLUSH PRIVILEGES;

-- Verify the user was created
SELECT User, Host, plugin FROM mysql.user WHERE User = 'cms_user';

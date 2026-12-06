@echo off
chcp 65001 >nul
REM ============================================================
REM 答辩演示数据一键追加（只追加，不删除；可重复执行）
REM 用法：双击本文件，按提示输入 MySQL root 密码即可。
REM 脚本位置：sql\reset-demo.sql（与本文件同在项目根目录）
REM ============================================================

set MYSQL_EXE="C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe"
set SQL_FILE=%~dp0..\sql\reset-demo.sql

echo.
echo ===== CampusAuction 演示数据一键追加 =====
echo.
echo 说明：本脚本只新增演示拍品/出价，不删除任何现有数据；
echo       重复执行不会产生重复数据，答辩当天可放心多次运行。
echo.

if not exist %MYSQL_EXE% (
  echo [错误] 找不到 mysql.exe：%MYSQL_EXE%
  echo 请在脚本顶部 MYSQL_EXE 改成你本机的实际路径。
  pause
  exit /b 1
)

if not exist "%SQL_FILE%" (
  echo [错误] 找不到 SQL 文件：%SQL_FILE%
  pause
  exit /b 1
)

set /p DBPWD=请输入 MySQL root 密码（输入时不显示，直接回车则尝试空密码）：
%MYSQL_EXE% -uroot -p%DBPWD% --default-character-set=utf8mb4 campus_auction < "%SQL_FILE%"

if %ERRORLEVEL%==0 (
  echo.
  echo ===== 完成！打开小程序大厅应看到 5 件演示拍品 =====
  echo 若列表仍为空：确认 config.js 的 LAN_IP 与手机同网段，并在开发者工具点「编译」重扫码。
) else (
  echo.
  echo [失败] 请检查密码是否正确、MySQL 是否已启动。
)

echo.
pause

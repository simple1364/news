@echo off
echo ========================================
echo ENVIRONMENT TEST
echo ========================================
echo.
echo This window will stay open.
echo.
echo Testing Node.js...
where node
echo.
echo Testing npm...
where npm
echo.
echo Testing current directory...
cd
echo.
echo Testing package.json...
dir package.json
echo.
echo Testing node_modules...
dir node_modules
echo.
echo ========================================
echo TEST COMPLETE
echo ========================================
echo.
echo Window will stay open. Close manually.
cmd /k






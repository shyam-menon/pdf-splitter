@echo off
echo Setting up GitHub repository...
echo.
echo Please make sure you have created the repository 'pdf-splitter' on GitHub first!
echo.
set /p username="Enter your GitHub username: "
echo.
echo Adding remote repository...
git remote add origin https://github.com/%username%/pdf-splitter.git
echo.
echo Pushing to GitHub...
git push -u origin main
echo.
echo Done! Your code should now be on GitHub.
pause

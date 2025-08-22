@echo off
setlocal
:: Set folder where the file will be created
set "folder=F:\organised\project-ppts,word\data-science\tech-quanta\flipkart-product-analysis"

:: Create a unique filename
set "filename=NewTextDoc"
set "ext=.txt"
set "count=1"

:checkname
if exist "%folder%\%filename%%count%%ext%" (
    set /a count+=1
    goto checkname
)

:: Create the file
echo. > "%folder%\%filename%%count%%ext%"
exit

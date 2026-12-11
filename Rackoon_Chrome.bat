@echo off
rem Lanceur Rackoon : ouvre Rackoon dans Google Chrome avec la session Windows en cours.
set "RK=%~dp0Rackoon.html"
set "RK=%RK:\=/%"
start "" chrome "file:///%RK%#win=%USERNAME%"

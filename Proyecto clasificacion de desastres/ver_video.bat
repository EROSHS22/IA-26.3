@echo off
rem Doble clic: usa la webcam. Arrastra un video encima del .bat para clasificar ese video.
rem pushd permite trabajar desde la ruta de WSL (\\wsl.localhost\...), que cmd no acepta con cd.
pushd "%~dp0"
"C:\Users\valde\.venvs\cnn-riesgos\Scripts\python.exe" ver_video.py %*
popd
pause

Developing software with python's PyQt5 module
Software serves to provide:-
1)Customer and product details for bill generation
2)Stock update after product purchase 
3)customer database
4)GST filing for each month
5)Vyapari and Karagir details,entry

After cloning or copying code from repository please add the following line of code before main.py file--->
import os
import sys

os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = os.path.join(
    sys.prefix, "Lib", "site-packages", "PyQt5", "Qt5", "plugins"
)

Also create virtual environment by running "python -m venv .venv
.\.venv\Scripts\activate" 


PyQt5 and PyQt6 is supported in python 3.13 and older versions,so For versions newer than 3.14 please use PySide6 module

just replace import PyQt5 to import PySide6
use exec() instead of exec_() for QApplication

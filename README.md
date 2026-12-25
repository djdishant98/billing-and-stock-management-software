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

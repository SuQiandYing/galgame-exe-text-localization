# GitHub - TTitanUA/liveMaker_translate_tools · GitHub

## 资料卡片

- 原始网址：https://github.com/TTitanUA/liveMaker_translate_tools
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:45.763204+00:00
- 内容校验：4922ed69cb979871e30c3314173e9433618ccaaec56bfc625960da4af7ea5852

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/sources.md](../sources.md)

## 提取内容

Latest commit
History
1 Commit
docker/tolgee
scripts
ui/screens
.gitignore
Readme.md
Readme_ru.md
config.example.py
constants.py
main.py
requirements.txt
This is an automatic translation, may be incorrect in some places.
LiveMaker Translation Tools
Description
This application includes a set of tools for translating games powered by the LiveMaker engine.
It supports both fully automatic translation (Azure AI Translator) and manual translation (Tolgee or any other service that can work with localization JSON files in i18n format).
Built upon:
pylivemaker
pylivemaker-tools
HUGE RESPECT to the authors!!!
Usage
This is the first version of the application, so it does not contain a graphical user interface.
To use it, you need to run the main.py file using Python 3.11+.
The application will work in console mode.
Project Preparation
Create a project folder at the root of the application.
Inside it, create a folder with the name of your project (for instance, my_project).
In the project folder create a game folder and place the game files into it.
In the main.py file, specify the name of your project in the project_name variable.
In the main.py file, specify the name of the main game file in the main_file variable, e.g., game.exe.
This might not necessarily be an EXE file, but rather the file containing the resource archive. (Tested only on EXE file).
Resource Extraction
Open the main.py file and change the stage variable value to extract.
Run the main.py file.
If everything is successful, the extract folder with unpacked resources and the translate folder with *.csv and origin.json will appear in the project folder.
Translation
Automatic Translation (not mandatory)
Azure AI Translator service is used for automatic translation.
Firstly, you have to sign up for an account on Azure – you get 2,000,000 characters per month for free.
After registering, you need to create a resource for the translator.
Once the resource is created, you need to obtain the access key to it.
For this, go to the resource settings and in the "Keys and Endpoints" section, copy the value of the access key.
Copy the config.example.py file to config.py and paste the access key, endpoint, and region into it.
Open the main.py file and change the stage variable value to translate.
Run the main.py file. And go drink tea, coffee, or whatever you like.
A file translate.json with the translated strings will appear in the translate folder. Also, a cache folder with a cache of translated strings will appear in the project folder (to avoid unnecessary API usage).
If you don't like the translation, you can manually edit the translate.json file.
Manual Translation
For manual translation, any service that can work with i18n format JSON localization files (a regular dictionary) can be used.
The original localization file can be found in the translate folder and is named origin.json.
It is advisable not to feed the entire translation file to the service, but rather extract only unique strings. In the games I've come across, there were quite a lot of repetitions.
Save the translation results in the translate.json file in the translate folder.
Updating CSV
Open the main.py file and change the stage variable value to insert.
Run the main.py file.
The *.csv files in the translate folder will be updated with a new column containing the translation.
Patching
Make sure there is no result folder in the project folder; if it exists, delete it.
Open the main.py file and change the stage variable value to patch.
Run the main.py file.
A result folder with patched game resources will appear in the project folder.
Open the main.py file and change the stage variable value to none.
Go to the result folder and launch the game.
TODO
Add a graphical user interface
Add the ability to translate menu strings (currently disabled as it breaks the game)
Add utilities to assist in manual translation
Bugs and feedback
If you find bugs, create issue
The library is open for further development and your pull requests!
About
No description or website provided.
Topics
livemakertranslation
Resources
Readme
Activity
Stars
0 stars
Watchers
1 watching
Forks
0 forks
Report repository
Used by
Contributors
Languages

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。


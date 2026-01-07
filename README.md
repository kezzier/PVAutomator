
# ReportAutomator

Add data from external sources (X-Tensions, ...) to a report template.

## Requirements

- Install python
- Install the requirements by running  `pip3 install -r requirements.txt`

## Usage
> python ReportAutomator.py TYPE INPUT LANGUAGE OUTPUT

All arguments are mandatory:
- **TYPE**: whether you want to use JSON from string or from file - "string" or "file"
- **INPUT**: the JSON as string or in a file
    * _string_: the JSON string you get in the output window from the XT_CaseInfo X-Tension with **all double quotes escaped!** ( " -> \\" )
    * _file_: the JSON string you get in the output window from the XT_CaseInfo X-Tension put in a file (only the first line of the file will be used)
- **LANGUAGE**: the language you want the report in - "NL" or "FR"
- **OUTPUT**: the name of the output file, you may add a path to it. The extension is automatically .docx so no need to add the extension to the filename

The result is a .docx file. The default path is the directory which contains the script.
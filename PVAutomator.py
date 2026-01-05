import json
import os
import sys

from EvidenceObject import Case
from docxtpl import DocxTemplate
import argparse


def get_jsonstring(input_type, input):
    if input_type == "string":
        return input
    else:
        with open(input, encoding='utf8') as f:
            return f.readline().strip()


def convert(json_input):
    # convert json to evidenceobject
    try:
        c = Case(json_input["Title"], json_input["Disks"], json_input["Partitions"],
                 json_input["NoUsers"], json_input["Users"])
    except:
        print("[ERROR] Unable to parse JSON to Case object. "
              "Please make sure that it has the correct format and escape all double quotes.")
        sys.exit(1)
    return c


def print_pv(case, template, output):
    try:
        doc = DocxTemplate(template)
        context = {"case": case}
        doc.render(context)
        doc.save(output)
    except Exception as e:
        print("[ERROR] Unable to fill template:\n\t" + str(e))
        sys.exit(1)


if __name__ == '__main__':
    usage = "python PVAutomator.py TYPE INPUT LANGUAGE OUTPUT" \
            "\n\nUse --help for more information.\n\n"
    parser = argparse.ArgumentParser(usage=usage, description="Add JSON output from CaseInfo X-Tension to PV template",
                                     add_help=True)
    parser.add_argument('type', help="Whether you wanna use the JSON from string or from file",
                        choices=['string', 'file'], type=str.lower)
    parser.add_argument('input', help="JSON output from CaseInfo X-Tension")
    parser.add_argument('language', help="Language for PV, NL or FR", choices=['NL', 'FR'], type=str.upper)
    parser.add_argument('output_filename', help="Output filename without extension, may contain path")
    args = parser.parse_args()

    try:
        print("Converting JSON input...")
        case = convert(json.loads(get_jsonstring(args.type, args.input)))
    except:
        print("[ERROR] Unable to parse string to JSON. "
              "When using a file, please check the path/file name. "
              "Please make sure that the JSON string has the correct format. "
              "If the input is a string, escape all the double quotes ( \" -> \\\" ).")
        sys.exit(1)
    language = args.language
    template = "template_" + language + ".docx"
    output = args.output_filename + ".docx"
    print("Filling {} template...".format(language))
    print_pv(case, template, output)
    print("Saved to " + output + " !")

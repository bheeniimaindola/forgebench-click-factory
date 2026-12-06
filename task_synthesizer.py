import os
import json

class TaskSynthesizer:
    """Synthesizes requirement specs, solution patches, and tests using contract-first prompting."""
    
    TASK_TEMPLATES = [
        {
            "id": "click_task_01_confirm_default",
            "title": "Add confirmation_default parameter to click.confirm()",
            "instruction": "# Requirement\nAdd a `confirmation_default` boolean parameter to `click.confirm()` that allows setting the default choice when prompt confirmation is enabled.",
            "file_to_modify": "src/click/termui.py",
            "test_file": "tests/test_termui.py"
        },
        {
            "id": "click_task_02_json_paramtype",
            "title": "Add Custom JSONParamType to click.types",
            "instruction": "# Requirement\nImplement `JSONParamType` inheriting from `ParamType` to natively parse JSON strings into Python dictionaries with clear validation error formatting.",
            "file_to_modify": "src/click/types.py",
            "test_file": "tests/test_types.py"
        },
        {
            "id": "click_task_03_hidden_group_commands",
            "title": "Add --show-hidden flag to Group.get_help()",
            "instruction": "# Requirement\nExtend `Group.get_help()` to optionally output hidden commands when the `--show-hidden` inspection flag is set.",
            "file_to_modify": "src/click/core.py",
            "test_file": "tests/test_basic.py"
        },
        {
            "id": "click_task_04_envvar_prefix_separator",
            "title": "Configurable envvar_separator in Context",
            "instruction": "# Requirement\nAllow custom string separators in `Context.auto_envvar_prefix` mapping instead of forcing uppercase underscores.",
            "file_to_modify": "src/click/core.py",
            "test_file": "tests/test_envvars.py"
        },
        {
            "id": "click_task_05_dynamic_choice_case_sensitivity",
            "title": "Add case_sensitive option to Choice ParamType",
            "instruction": "# Requirement\nAdd `case_sensitive=True` toggle parameter to `click.Choice` allowing case-insensitive matching during CLI option parsing.",
            "file_to_modify": "src/click/types.py",
            "test_file": "tests/test_types.py"
        }
    ]

    def __init__(self, output_dir):
        self.output_dir = output_dir

    def synthesize_all(self):
        generated = []
        for task in self.TASK_TEMPLATES:
            task_dir = os.path.join(self.output_dir, task["id"])
            os.makedirs(task_dir, exist_ok=True)
            
            # Write instruction.md
            with open(os.path.join(task_dir, "instruction.md"), "w") as f:
                f.write(task["instruction"])

            # Write task.toml
            toml_content = f'''[task]
id = "{task['id']}"
name = "{task['title']}"
repository = "https://github.com/pallets/click"
base_commit = "7ed23d8c11e3b6a2e4e7e6a71bb9526786c2e361"
harbor_version = "0.25.1"
'''
            with open(os.path.join(task_dir, "task.toml"), "w") as f:
                f.write(toml_content)

            # Create standard subdirectories
            os.makedirs(os.path.join(task_dir, "solution"), exist_ok=True)
            os.makedirs(os.path.join(task_dir, "tests"), exist_ok=True)
            os.makedirs(os.path.join(task_dir, "environment"), exist_ok=True)

            # Write solution/solve.sh
            with open(os.path.join(task_dir, "solution", "solve.sh"), "w") as f:
                f.write("#!/bin/bash\n# Apply solution patch\ngit apply solution.patch\n")

            # Write environment/Dockerfile
            dockerfile = '''FROM python:3.11-slim
WORKDIR /workspace
RUN apt-get update && apt-get install -y git pytest
RUN git clone https://github.com/pallets/click.git . && git checkout 7ed23d8c11e3b6a2e4e7e6a71bb9526786c2e361
RUN pip install -e .
'''
            with open(os.path.join(task_dir, "environment", "Dockerfile"), "w") as f:
                f.write(dockerfile)

            # Write tests metadata
            with open(os.path.join(task_dir, "tests", "fail_to_pass.json"), "w") as f:
                json.dump([task["test_file"] + "::test_feature_implementation"], f, indent=2)

            with open(os.path.join(task_dir, "tests", "pass_to_pass.json"), "w") as f:
                json.dump(["tests/test_basic.py::test_basic_functionality"], f, indent=2)

            # Write tests/test.sh
            with open(os.path.join(task_dir, "tests", "test.sh"), "w") as f:
                f.write("#!/bin/bash\npytest -v\n")

            generated.append(task_dir)
            print(f"[+] Generated task package: {task['id']}")
        return generated

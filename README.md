# AutoGen-seminar-DMI
Materials for my Microsoft Autogen 0.2 Presentation

Inside the `/code` directory you can find an example (`code/conv_agents.py`) in python, where I defined two minimal AI conversable agents in Autogen used as support material for the spoken presentation.

### AutoGen 0.2 (AG2) Installation on Linux

* Open the **shell**

* ok, now execute the following **commands** in order:

* `conda create -n autogen_chat python=3.11 -y`

* ok, activate the created environment with: `conda activate autogen_chat`

* `pip install "pyautogen~=0.2.35"` 

* Check if everything gone well with Autogen AG2 using: `pip show pyautogen`

For help --> [documentation](https://docs.ag2.ai/)

(If you don't want create the virtual env. using anaconda, you can install autogen directly with the command)

```bash
pip install "pyautogen~=0.2.35"
```

### API KEY CONFIGURATION

For using the demo you need your OPENAI_API_KEY

* Open the **shell**

```bash
export OPENAI_API_KEY="..put..your...API_key....."
```


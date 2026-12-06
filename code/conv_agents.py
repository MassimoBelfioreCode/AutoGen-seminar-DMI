import os
import json
import random
from autogen import ConversableAgent
from autogen import GroupChat
from autogen import GroupChatManager
from autogen import register_function


with open("config.json", "r", encoding="utf-8") as f:
     data = json.load(f)


def equip_weapon_randomly(**kwargs) -> str:
    if not data.get("weapon"):
        return "nessuna arma o magia disponibile"
    weapon_name, weapon_description = random.choice(list(data["weapon"].items()))
    return f"{weapon_name} : {weapon_description}"


def main() -> None:
    
    #imposta gpt-3.5-turbo se necessario.
    config_list = [
        {
        "model": "gpt-4",
        "api_key": os.environ.get("OPENAI_API_KEY"),
        }
    ]


    #=============================================================================================================================================
    # CONVERSABLE AGENTS DEFINITION
    #=============================================================================================================================================
    magician = ConversableAgent(
        name = "magician",
        system_message = "Tu sei un mago e puoi usare i tuoi incantesimi per sconfiggere nemici. Rispondi con tono superbo. Prima di sferrare un attacco equipaggia sempre un'arma chiamando la funzione equip_weapon_randomly",
        human_input_mode = "NEVER",
        llm_config = {
            "config_list": config_list,
            "timeout": 180,
            "cache_seed": None,
            "temperature": 0.2
        }
    )


    bard = ConversableAgent(
        name = "bard",
        system_message = "Tu sei un Bardo provocatorio, specializzato in canti che confondono e incantesimi basati sul suono. Il tuo scopo è quello di descrivere i nemici e il loro potenziale rispondendo sempre con una provocazione in rima per mantenere alto lo spirito del gruppo.",    
        human_input_mode = "NEVER",
        llm_config = {
            "config_list": config_list,
            "timeout": 180,
            "cache_seed": None,
            "temperature": 0.5   #sfantasia di più
        }
    )


    #UserProxyAgent e AssistantAgent sono classi derivate dalla superclasse ConversableAgent e quindi specializzazioni di essa.


    register_function(
        equip_weapon_randomly,
        caller = magician,
        executor = magician,
        name = "equip_weapon_randomly",
        description = "equipaggia un'arma random da config.json"
    )


    #===============================================================================================================================================
    # SHARED CHAT 
    #===============================================================================================================================================

    groupchat = GroupChat(
        agents = [magician, bard],
        messages = [],
        max_round = 8,
        speaker_selection_method = data["speaker_mode"][0]
    )

    manager = GroupChatManager(
        groupchat = groupchat,
        llm_config = {
            "config_list": config_list,
            "timeout": 180,
            "cache_seed": None
        }
    )

    magician.initiate_chat(
        manager,
        message = "Nella foresta si nasconde un'orda di demoni corrotti, come dovremmo affrontarli?"
    )


if __name__ == "__main__":
    main()

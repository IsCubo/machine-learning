# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions

from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher


class ActionResponderServicio(Action):
    def name(self) -> Text:
        return "action_responder_servicio"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        # Obtener el valor del slot tipo_servicio
        servicio = tracker.get_slot("tipo_servicio")
        
        if servicio:
            servicio_lower = servicio.lower()
            
            if "registro" in servicio_lower and "empresa" in servicio_lower:
                dispatcher.utter_message(response="utter_registro_empresa")
            elif "matrícula" in servicio_lower or "matricula" in servicio_lower:
                if "renov" in servicio_lower:
                    dispatcher.utter_message(response="utter_renovacion_matricula")
                else:
                    dispatcher.utter_message(response="utter_renovacion_matricula")
            elif "certificado" in servicio_lower and "existencia" in servicio_lower:
                dispatcher.utter_message(response="utter_certificado_existencia")
            elif "marca" in servicio_lower:
                dispatcher.utter_message(response="utter_costo_servicios")
            else:
                dispatcher.utter_message(text=f"Entiendo que necesitas información sobre {servicio}. ¿Qué específicamente te gustaría saber sobre este servicio?")
        else:
            dispatcher.utter_message(text="¿Qué tipo de servicio te interesa? Puedo ayudarte con registro de empresas, renovación de matrícula, certificados, entre otros.")
        
        return []

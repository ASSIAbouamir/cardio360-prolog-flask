"""Aides communes aux chatbots."""


def text(value):
    """Prolog renvoie parfois du texte sous forme d'octets : le convertir pour l'affichage."""
    return value.decode("utf-8") if isinstance(value, bytes) else value


def start_evaluation(prolog, predicate, user_state):
    """Commence une nouvelle évaluation.

    Efface les réponses précédentes : sans cela, le score d'un patient
    comptait aussi les réponses du patient d'avant.
    """
    prolog.retractall(f"{predicate}(_, _, _)")
    user_state["stage"] = "evaluate_risks"
    user_state["current_question"] = 1
    user_state["waiting_for_severity"] = False
    user_state["last_factor"] = None

def distanta_manhattan_manual(vector1, vector2):
    """
    Calculeaza distanta Manhattan (norma L1) dintre doi vectori.

    Formula: suma valorilor absolute ale diferentelor
    dintre elementele corespunzatoare.

    Args:
        vector1 (list[float]): Primul vector.
        vector2 (list[float]): Al doilea vector.

    Returns:
        float: Distanta Manhattan.

    Raises:
        ValueError: Daca vectorii nu au aceeasi lungime.
    """
    if len(vector1) != len(vector2):
        raise ValueError("Vectorii trebuie sa aiba aceeasi dimensiune.")
    
    return sum(abs(a - b) for a, b in zip(vector1, vector2))
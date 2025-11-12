#### Fonctions secondaires
"""
code pour l'exploration de la conjecture de Syracuse (ou Collatz).

Ce script permet de générer une suite de Syracuse pour un entier 'n' donné,
d'analyser ses propriétés (temps de vol, temps de vol en altitude,
altitude maximale) et de visualiser la suite à l'aide de Plotly.
"""

# imports
from plotly.graph_objects import Scatter, Figure

### NE PAS MODIFIER ###
def syr_plot(lsyr):
    """Affiche la suite de Syracuse avec Plotly."""
    title = "Syracuse" + " (n = " + str(lsyr[0]) + " )"
    fig = Figure({  'layout':   { 'title': {'text': title},
                                'xaxis': {'title': {'text':"x"}},
                                'yaxis': {'title': {'text':"y"}},
                                }
                }
    )

    x = list(range(len(lsyr)))
    t = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color = "blue")
    fig.add_trace(t)
    fig.show()
    # fig.write_html('fig.html', include_plotlyjs='cdn')

#######################

def syracuse_l(n):
    """retourne la suite de Syracuse de source n

    Args:
        n (int): la source de la suite

    Returns:
        list: la suite de Syracuse de source n
    """

    #votre code ici
    l = [ ]
    nombre = n
    l.append(nombre)
    while nombre != 1:
        if nombre % 2 == 0:
            nombre = nombre // 2
            l.append(nombre)
        else:
            nombre = nombre*3 +1
            l.append(nombre)
    return l

def temps_de_vol(l):
    """Retourne le temps de vol d'une suite de Syracuse

    Args:
        l (list): la suite de Syracuse

    Returns:
        int: le temps de vol
    """

    # votre code ici
    return len(l)-1

def temps_de_vol_en_altitude(l):
    """Retourne le temps de vol en altitude d'une suite de Syracuse

    Args:
        l (list): la suite de Syracuse

    Returns:
        int: le temps de vol en altitude
    """

    # votre code ici
    premier_terme = l[0]
    for i in range (len(l)-1) :
        if l[i+1]<premier_terme:
            n = i
            break
    return n


def altitude_maximale(l):
    """retourne l'altitude maximale d'une suite de Syracuse

    Args:
        l (list): la suite de Syracuse

    Returns:
        int: l'altitude maximale
    """

    # votre code ici
    n=l[0]
    for i in range (1,len(l)-1) :
        if l[i]>n:
            n = l[i]
    return n


#### Fonction principale


def main():
    """
    Fonction principale du script.

    Exécute un exemple en générant la suite de Syracuse pour n=15,
    l'affiche avec syr_plot, et imprime le temps de vol,
    le temps de vol en altitude et l'altitude maximale.

    Args:
        Aucun.

    Returns:
        Rien.
    """
    # vos appels à la fonction secondaire ici
    lsyr = syracuse_l(15)
    syr_plot(lsyr)
    print(temps_de_vol(lsyr))
    print(temps_de_vol_en_altitude(lsyr))
    print(altitude_maximale(lsyr))


if __name__ == "__main__":
    main()

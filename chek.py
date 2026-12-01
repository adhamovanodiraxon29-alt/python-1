mahsulotlar = [
    ("Non", 3, 4000),
    ("Sut", 2, 12000),
    ("Yog‘", 1, 35000),
]

QQS_FOIZ = 12
CHEGIRMA_FOIZ = 10


def jami_hisobla():
    jami = 0
    for nom, soni, narx in mahsulotlar:
        jami += soni * narx
    return jami


def qqs_hisobla(jami):
    return jami * QQS_FOIZ / 100


def chegirma_hisobla(jami, foiz):
    return jami * foiz / 100


def chek_chiqar():
    print("=== DO‘KON CHEKI ===")
    for nom, soni, narx in mahsulotlar:
        print(f"{nom:<10} {soni} x {narx} = {soni * narx}")

    jami = jami_hisobla()
    qqs = qqs_hisobla(jami)
    chegirma = chegirma_hisobla(jami, CHEGIRMA_FOIZ)

    print("--------------------")
    print(f"Jami: {jami}")
    print(f"QQS ({QQS_FOIZ}%): {qqs}")
    print(f"Chegirma: {chegirma}")
    print(f"To‘lash kerak: {jami + qqs - chegirma}")


chek_chiqar()
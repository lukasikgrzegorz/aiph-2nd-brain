from pptx import Presentation
import os

def replace_text(shape, old_text, new_text):
    if hasattr(shape, "text") and old_text in shape.text:
        shape.text = shape.text.replace(old_text, new_text)

try:
    prs = Presentation('9-Pitchdeck/AIPH2 Pitch Deck (Template).pptx')
    
    # Slajd 1: Tytuł
    replace_text(prs.slides[0].shapes[2], "✏️ Twoje imię i nazwisko", "Product Builder")
    
    # Slajd 4: Wnioski ilościowe
    for shape in prs.slides[3].shapes:
        if "✏️ Uzupełnij" in shape.text:
            shape.text = "• Return Rate: 38% (strata 6.7 mln PLN/msc)\n• Marża topnieje mimo wzrostu GMV (+28% YoY)\n• 0% prowizji u konkurencji (Forte Fashion)"

    # Slajd 5: Wnioski jakościowe
    for shape in prs.slides[4].shapes:
        if "✏️ Uzupełnij" in shape.text:
            shape.text = "• Bartek (Top Seller): 'Boję się zamrożenia kapitału w towarze'\n• Dorota (SME): 'Tracę czas na ręczne zarządzanie cenami'\n• Dane o popycie są ważniejsze niż niska prowizja"

    # Slajd 10: Wybrany opportunity
    for shape in prs.slides[9].shapes:
        if "✏️ Uzupełnij" in shape.text:
            if shape.shape_id == 119:
                shape.text = "Smart Trends (DaaS) - dostarczenie sellerom unikalnych danych o popycie i trendach, by zminimalizować ryzyko złych zakupów."
            elif shape.shape_id == 123:
                shape.text = "Najwyższy PRES (20/20). Buduje fosę (moat), której konkurencja nie przebije samą ceną (prowizją)."

    # Slajd 11: Wybrany solution
    for shape in prs.slides[10].shapes:
        if "✏️ Uzupełnij" in shape.text:
            shape.text = "Model subskrypcyjny za dostęp do dashboardu analitycznego FashionHero Insights. Pozwala sellerom optymalizować stock i redukować zwroty."

    prs.save('9-Pitchdeck/FashionHero_Pitch_Deck_FINAL.pptx')
    print("Sukces: Wygenerowano 9-Pitchdeck/FashionHero_Pitch_Deck_FINAL.pptx")
except Exception as e:
    print(f"Błąd: {e}")

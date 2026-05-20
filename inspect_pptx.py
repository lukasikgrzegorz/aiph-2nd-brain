from pptx import Presentation

try:
    prs = Presentation('9-Pitchdeck/AIPH2 Pitch Deck (Template).pptx')
    print(f"Liczba slajdow: {len(prs.slides)}")
    
    for i, slide in enumerate(prs.slides):
        print(f"\n--- Slajd {i+1} ---")
        for shape in slide.shapes:
            if hasattr(shape, 'text'):
                text = shape.text.replace('\n', ' ')[:50]
                print(f"ID: {shape.shape_id}, Name: {shape.name}, Text: {text}...")
            else:
                print(f"ID: {shape.shape_id}, Name: {shape.name} (No text)")
except Exception as e:
    print(f"Error: {e}")

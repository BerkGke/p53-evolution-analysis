import os

def tamir_et_ve_donustur():
    input_path = "data/tp53_hizali.fasta"
    output_path = "analysis/tp53_analiz.phy"
    
    sequences = {}
    current_id = None
    with open(input_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                current_id = line[1:].strip()
                sequences[current_id] = ""
            elif current_id:
                sequences[current_id] += line.replace(" ", "").upper()

    max_len = 72 
    
    with open(output_path, "w", encoding="utf-8") as f:
        # PAML için kritik değişiklik: Başa "I" harfi ekleyerek formatı belirtiyoruz
        f.write(f"I {len(sequences)} {max_len}\n")
        
        for name, seq in sequences.items():
            # İsim tam 10 karakter + 2 boşluk = 12 karakterlik sabit alan
            clean_name = name[:10].ljust(12)
            f.write(f"{clean_name}{seq[:max_len]}\n")
            
    print("✅ PAML 'I' Formatı oluşturuldu.")

tamir_et_ve_donustur()
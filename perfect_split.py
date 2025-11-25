# perfect_split.py

import re
import os

def perfect_split_by_methods():
    print("🔪 DEF ve ASYNC METHODLAR PARÇALANIYOR...")
    
    with open('main.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.split('\n')
    
    # DEF ve ASYNC METHODLARI BUL
    methods = find_all_methods(lines)
    
    # METHODLARI KAYDET
    save_all_methods(methods)
    
    # CLASS'LARI BUL ve KAYDET
    find_and_save_classes(lines)
    
    print("✅ TÜM DEF ve ASYNC METHODLAR PARÇALANDI!")

def find_all_methods(lines):
    """TÜM def ve async def methodlarını bul"""
    methods = []
    current_method = None
    method_lines = []
    
    # DEF ve ASYNC DEF patternleri
    method_patterns = [
        r'^\s*def\s+(\w+)\s*\(',
        r'^\s*async\s+def\s+(\w+)\s*\('
    ]
    
    for i, line in enumerate(lines):
        # METHOD başlangıcını kontrol et
        method_start = False
        method_name = None
        
        for pattern in method_patterns:
            match = re.match(pattern, line)
            if match:
                method_start = True
                method_name = match.group(1)
                break
        
        if method_start:
            # Önceki method'u kaydet
            if current_method and method_lines:
                methods.append({
                    'name': current_method,
                    'lines': method_lines.copy(),
                    'start_line': method_start_line
                })
            
            # Yeni method'u başlat
            current_method = method_name
            method_lines = [line]
            method_start_line = i + 1
            print(f"   🔍 METHOD: {method_name} (satır {i+1})")
        
        elif current_method:
            # Method içeriğine devam et
            method_lines.append(line)
            
            # Method sonu kontrolü
            if is_method_end(line, i, lines):
                methods.append({
                    'name': current_method,
                    'lines': method_lines.copy(),
                    'start_line': method_start_line
                })
                print(f"   ✅ METHOD TAMAM: {current_method} ({len(method_lines)} satır)")
                current_method = None
                method_lines = []
    
    # Son method'u kaydet
    if current_method and method_lines:
        methods.append({
            'name': current_method,
            'lines': method_lines,
            'start_line': method_start_line
        })
    
    return methods

def is_method_end(current_line, current_index, all_lines):
    """Method'un sonuna gelindi mi?"""
    if current_index + 1 >= len(all_lines):
        return True
    
    next_line = all_lines[current_index + 1]
    
    # Bir sonraki satır method başlangıcı mı?
    if (re.match(r'^\s*def\s+\w+\s*\(', next_line) or 
        re.match(r'^\s*async\s+def\s+\w+\s*\(', next_line) or
        re.match(r'^\s*class\s+\w+', next_line)):
        return True
    
    # Bir sonraki satır boş ve ondan sonra method/class başlıyor mu?
    if (current_line.strip() == '' and 
        current_index + 2 < len(all_lines) and
        (re.match(r'^\s*def\s+\w+\s*\(', all_lines[current_index + 2]) or
         re.match(r'^\s*async\s+def\s+\w+\s*\(', all_lines[current_index + 2]) or
         re.match(r'^\s*class\s+\w+', all_lines[current_index + 2]))):
        return True
    
    return False

def save_all_methods(methods):
    """Tüm method'ları kaydet"""
    method_count = 0
    
    for method in methods:
        method_type = "ASYNC" if method['lines'][0].strip().startswith('async') else "SYNC"
        filename = f"{method_type}_METHOD_{method['name']}.py"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(method['lines']))
        
        print(f"   💾 {filename} ({len(method['lines'])} satır)")
        method_count += 1
    
    print(f"✅ TOPLAM {method_count} METHOD KAYDEDİLDİ")

def find_and_save_classes(lines):
    """Class'ları bul ve kaydet"""
    class_pattern = r'^\s*class\s+(\w+)'
    class_count = 0
    
    for i, line in enumerate(lines):
        match = re.match(class_pattern, line)
        if match:
            class_name = match.group(1)
            # Class'ın 50 satırını al veya sonraki class'a kadar
            class_lines = []
            for j in range(i, min(i + 100, len(lines))):
                class_lines.append(lines[j])
                if j + 1 < len(lines) and re.match(class_pattern, lines[j + 1]):
                    break
            
            filename = f"CLASS_{class_name}.py"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write('\n'.join(class_lines))
            
            print(f"   💾 {filename} ({len(class_lines)} satır)")
            class_count += 1
    
    print(f"✅ TOPLAM {class_count} CLASS KAYDEDİLDİ")

def create_methods_index():
    """Tüm method'ların index'ini oluştur"""
    files = [f for f in os.listdir('.') if f.startswith(('ASYNC_METHOD_', 'SYNC_METHOD_', 'CLASS_'))]
    
    with open('!!!_METHODS_INDEX.txt', 'w', encoding='utf-8') as f:
        f.write("🎯 TÜM METHOD VE CLASS LİSTESİ\n")
        f.write("=" * 40 + "\n\n")
        
        # ASYNC Method'lar
        async_methods = sorted([f for f in files if f.startswith('ASYNC_METHOD_')])
        f.write(f"⚡ ASYNC METHODLAR ({len(async_methods)} adet):\n")
        for am in async_methods:
            line_count = count_lines(am)
            f.write(f"   📄 {am} ({line_count} satır)\n")
        
        # SYNC Method'lar
        sync_methods = sorted([f for f in files if f.startswith('SYNC_METHOD_')])
        f.write(f"\n🔧 SYNC METHODLAR ({len(sync_methods)} adet):\n")
        for sm in sync_methods:
            line_count = count_lines(sm)
            f.write(f"   📄 {sm} ({line_count} satır)\n")
        
        # CLASS'lar
        classes = sorted([f for f in files if f.startswith('CLASS_')])
        f.write(f"\n🏗️ CLASS'LAR ({len(classes)} adet):\n")
        for cls in classes:
            line_count = count_lines(cls)
            f.write(f"   📄 {cls} ({line_count} satır)\n")

def count_lines(filename):
    """Dosyadaki satır sayısını say"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return len(f.readlines())
    except:
        return 0

if __name__ == "__main__":
    print("🚀 DEF ve ASYNC METHOD PARÇALAMA BAŞLIYOR...")
    perfect_split_by_methods()
    create_methods_index()
    print("🎉 TÜM METHODLAR HAZIR! ARTIK HİÇBİR METHOD KAÇMAYACAK!")
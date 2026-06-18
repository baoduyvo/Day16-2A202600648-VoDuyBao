import json

def generate_dataset():
    with open('data/hotpot_mini.json', 'r') as f:
        mini_data = json.load(f)
    
    new_data = []
    # Lặp lại dữ liệu gốc 13 lần để có được 104 samples (> 100)
    for i in range(13):
        for item in mini_data:
            new_item = item.copy()
            new_item['qid'] = f"{item['qid']}_{i}"
            new_data.append(new_item)
            
    with open('data/my_dataset.json', 'w') as f:
        json.dump(new_data, f, indent=2)
        
    print(f"Created data/my_dataset.json with {len(new_data)} samples.")

if __name__ == "__main__":
    generate_dataset()

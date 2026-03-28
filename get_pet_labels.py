import os

def get_pet_labels(image_dir):
    filename_list = os.listdir(image_dir)
    results_dic = dict()

    for filename in filename_list:
        if filename[0] != ".":
            # تحويل لأسفل وتقسيم عند الشرطة
            low_pet_image = filename.lower()
            word_list = low_pet_image.split("_")
            
            pet_name = ""
            for word in word_list:
                # نأخذ الكلمات فقط ونحذف أي شيء فيه نقطة (مثل .jpg)
                if word.isalpha():
                    pet_name += word + " "
                elif "." in word:
                    # نأخذ الجزء قبل النقطة إذا كان حروفاً
                    temp = word.split(".")[0]
                    if temp.isalpha():
                        pet_name += temp + " "
            
            pet_name = pet_name.strip()

            if filename not in results_dic:
                results_dic[filename] = [pet_name]
                
    return results_dic
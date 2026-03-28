def adjust_results4_isadog(results_dic, dogfile):
    dognames_dic = dict()

    # قراءة الملف وتنظيف كل سطر
    with open(dogfile, "r") as f:
        for line in f:
            # strip() مهمة جداً لحذف الـ \n والمسافات
            line = line.strip().lower()
            if line not in dognames_dic:
                dognames_dic[line] = 1

    for key in results_dic:
        # هل الاسم المستخرج من الصورة موجود في القاموس؟
        if results_dic[key][0] in dognames_dic:
            # هل التوقع موجود أيضاً؟
            if results_dic[key][1] in dognames_dic:
                results_dic[key].extend((1, 1))
            else:
                results_dic[key].extend((1, 0))
        else:
            if results_dic[key][1] in dognames_dic:
                results_dic[key].extend((0, 1))
            else:
                results_dic[key].extend((0, 0))
                
    return results_dic
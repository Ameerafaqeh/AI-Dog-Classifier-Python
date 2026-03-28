def calculates_results_stats(results_dic):
    stats_dic = {
        'n_images': len(results_dic),
        'n_dogs_img': 0,      # أضفنا هذا المفتاح
        'n_notdogs_img': 0,   # أضفنا هذا المفتاح
        'n_match': 0,
        'n_correct_dogs': 0,
        'n_correct_notdogs': 0,
        'n_correct_breed': 0,
        'pct_match': 0.0,
        'pct_correct_dogs': 0.0,
        'pct_correct_notdogs': 0.0,
        'pct_correct_breed': 0.0
    }

    for key in results_dic:
        # 1. هل المسميات تتطابق؟ (بغض النظر عن نوع الحيوان)
        if results_dic[key][2] == 1:
            stats_dic['n_match'] += 1

        # 2. هل الصورة "كلب" فعلاً؟
        if results_dic[key][3] == 1:
            stats_dic['n_dogs_img'] += 1
            
            # هل تم تصنيف الكلب كـ "كلب"؟
            if results_dic[key][4] == 1:
                stats_dic['n_correct_dogs'] += 1
            
            # هل تم تصنيف "فصيلة" الكلب صح؟
            if results_dic[key][2] == 1:
                stats_dic['n_correct_breed'] += 1
        
        # 3. هل الصورة "ليست كلب"؟
        else:
            stats_dic['n_notdogs_img'] += 1
            # هل تم تصنيفها كـ "ليست كلب" صح؟
            if results_dic[key][4] == 0:
                stats_dic['n_correct_notdogs'] += 1

    # حساب الإحصائيات (النسب المئوية)
    # نسبة مطابقة المسميات
    stats_dic['pct_match'] = (stats_dic['n_match'] / stats_dic['n_images']) * 100.0

    # نسبة تصنيف الكلاب (يجب القسمة على n_dogs_img)
    if stats_dic['n_dogs_img'] > 0:
        stats_dic['pct_correct_dogs'] = (stats_dic['n_correct_dogs'] / stats_dic['n_dogs_img']) * 100.0
        stats_dic['pct_correct_breed'] = (stats_dic['n_correct_breed'] / stats_dic['n_dogs_img']) * 100.0
    
    # نسبة تصنيف "غير الكلاب" (يجب القسمة على n_notdogs_img)
    if stats_dic['n_notdogs_img'] > 0:
        stats_dic['pct_correct_notdogs'] = (stats_dic['n_correct_notdogs'] / stats_dic['n_notdogs_img']) * 100.0

    return stats_dic
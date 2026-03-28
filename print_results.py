def print_results(results_dic, stats_dic, model,
                  print_incorrect_dogs=False,
                  print_incorrect_breed=False):

    print("\n*** Results Summary for CNN Model:", model.upper(), "***")
    print("Total Images:", stats_dic['n_images'])
    print("Dog Images:", stats_dic['n_dogs_img'])
    print("Not Dog Images:", stats_dic['n_notdogs_img'])

    print("\nMatch %:", stats_dic['pct_match'])
    print("Correct Dogs %:", stats_dic['pct_correct_dogs'])
    print("Correct Breed %:", stats_dic['pct_correct_breed'])
    print("Correct Not Dogs %:", stats_dic['pct_correct_notdogs'])

    if print_incorrect_dogs:
        print("\nIncorrect Dog/Not Dog:")
        for key in results_dic:
            if results_dic[key][3] != results_dic[key][4]:
                print(key, ":", results_dic[key])

    if print_incorrect_breed:
        print("\nIncorrect Breed:")
        for key in results_dic:
            if (results_dic[key][3] == 1 and
                results_dic[key][2] == 0):
                print(key, ":", results_dic[key])
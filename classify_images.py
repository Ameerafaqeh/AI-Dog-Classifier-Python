from classifier import classifier

def classify_images(images_dir, results_dic, model):
    for filename in results_dic:

        full_path = images_dir + filename

        classifier_label = classifier(full_path, model).lower().strip()

        pet_label = results_dic[filename][0]

        if pet_label in classifier_label:
            match = 1
        else:
            match = 0

        results_dic[filename].append(classifier_label)
        results_dic[filename].append(match)

    return results_dic
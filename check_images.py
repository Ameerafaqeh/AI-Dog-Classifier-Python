from time import time
from get_input_args import get_input_args
from get_pet_labels import get_pet_labels
from classify_images import classify_images
from adjust_results4_isadog import adjust_results4_isadog
from calculates_results_stats import calculates_results_stats
from print_results import print_results


def main():

    start_time = time()

    in_arg = get_input_args()

    results_dic = get_pet_labels(in_arg.dir)

    results_dic = classify_images(in_arg.dir, results_dic, in_arg.arch)

    results_dic = adjust_results4_isadog(results_dic, in_arg.dogfile)

    stats_dic = calculates_results_stats(results_dic)

    print_results(results_dic, stats_dic, in_arg.arch, True, True)

    end_time = time()
    tot_time = end_time - start_time

    print("\nTotal Runtime:", tot_time)


if __name__ == "__main__":
    main()
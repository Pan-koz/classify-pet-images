#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/print_results.py
#                                                                             
# PROGRAMMER: Salim Panyako
# DATE CREATED: August 30, 2026
# REVISED DATE: 
# PURPOSE: Create a function print_results that prints the results statistics
#          from the results statistics dictionary (results_stats_dic). It 
#          should also allow the user to be able to print out cases of misclassified
#          dogs and cases of misclassified breeds of dog using the Results 
#          dictionary (results_dic).  
#         This function inputs:
#            -The results dictionary as results_dic within print_results 
#             function and results for the function call within main.
#            -The results statistics dictionary as results_stats_dic within 
#             print_results function and results_stats for the function call within main.
#            -The CNN model architecture as model wihtin print_results function
#             and in_arg.arch for the function call within main. 
#            -Prints Incorrectly Classified Dogs as print_incorrect_dogs within
#             print_results function and set as either boolean value True or 
#             False in the function call within main (defaults to False)
#            -Prints Incorrectly Classified Breeds as print_incorrect_breed within
#             print_results function and set as either boolean value True or 
#             False in the function call within main (defaults to False)
#         This function does not output anything other than printing a summary
#         of the final results.
##
# TODO 6: Define print_results function below, specifically replace the None
#       below by the function definition of the print_results function. 
#       Notice that this function doesn't to return anything because it  
#       prints a summary of the results using results_dic and results_stats_dic
# 
def print_results(results_dic, results_stats_dic, model, 
                  print_incorrect_dogs=False, print_incorrect_breed=False):
    """
    Prints summary results on the classification and then prints incorrectly 
    classified dogs and incorrectly classified dog breeds if requested.
    """

    print("\n\n*** Results Summary for CNN Model Architecture",
          model.upper(), "***")

    print("{:20}: {:3d}".format(
        "Number of Images",
        results_stats_dic['n_images']))

    print("{:20}: {:3d}".format(
        "Number of Dog Images",
        results_stats_dic['n_dogs_img']))

    print("{:20}: {:3d}".format(
        "Number of Non-Dog Images",
        results_stats_dic['n_notdogs_img']))

    print(" ")
    print("Results:")

    print("{:20}: {:5.1f}%".format(
        "Number of Dog Images correctly classified",
        results_stats_dic['pct_correct_dogs']))

    print("{:20}: {:5.1f}%".format(
        "Number of Non-Dog Images correctly classified",
        results_stats_dic['pct_correct_notdogs']))

    print("{:20}: {:5.1f}%".format(
        "Number of Images correctly classified",
        results_stats_dic['pct_match']))

    print("{:20}: {:5.1f}%".format(
        "Number of Dog Breeds correctly classified",
        results_stats_dic['pct_correct_breed']))

    # Print incorrectly classified dogs
    if print_incorrect_dogs:
        print("\nINCORRECTLY CLASSIFIED DOGS:")

        for key in results_dic:
            if results_dic[key][3] == 1 and results_dic[key][4] == 0:
                print("Pet Image:", key,
                      "   Label:", results_dic[key][0],
                      "   Classifier:", results_dic[key][1])

    # Print incorrectly classified dog breeds
    if print_incorrect_breed:
        print("\nINCORRECTLY CLASSIFIED DOG BREEDS:")

        for key in results_dic:
            if results_dic[key][3] == 1 and results_dic[key][2] == 0:
                print("Pet Image:", key,
                      "   Label:", results_dic[key][0],
                      "   Classifier:", results_dic[key][1])

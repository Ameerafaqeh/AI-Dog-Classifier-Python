import argparse

def get_input_args():
    """
    Retrieves and parses the 3 command line arguments provided by the user 
    """
    parser = argparse.ArgumentParser()

    parser.add_argument('--dir', type=str, default='pet_images/', 
                        help='path to the folder of pet images')
    
    parser.add_argument('--arch', type=str, default='vgg', 
                        help='the CNN model architecture')
    
    parser.add_argument('--dogfile', type=str, default='dognames.txt', 
                        help='the file that contains the list of valid dog names')

    return parser.parse_args()
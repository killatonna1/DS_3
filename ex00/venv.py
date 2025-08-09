#!/usr/bin/env python3

import os

def get_venv_path():
    try:
        return os.environ.get('VIRTUAL_ENV')
    except Exception as e:
        print(f'Erorr: something cone wrong with get_venv_path: {e}')

if __name__ == '__main__':
    path = get_venv_path()
    if path != None:
        print(f'Your current virtual env is {path}')
    else:
        print('No virtual environment active')
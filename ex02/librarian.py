import sys
import os
import subprocess
import tarfile

class AddReq:
    def __init__(self, env_name = None):
        self.env_name = env_name
    
    def check_env(self):
        venv_path = os.environ.get('VIRTUAL_ENV')
        if not venv_path:
            raise EnvironmentError("No virtual environment activated!")
        
        env_dir_name = os.path.basename(venv_path)
        if self.env_name and (self.env_name != env_dir_name):
            raise EnvironmentError(f"Wrong env: {env_dir_name}. Expected: {self.env_name}")
        
        return venv_path
            
    def write_base_libs(self):
        try:
            with open('requirements.txt', 'w', encoding='utf-8') as file:
                file.write('beautifulsoup4\npytest')
        except Exception as e:
            print(f'Custom_Error: something gone wrong with write_base_libs method. Check the Error: {e}')
    
    def install_libs(self):
        try:
            result = subprocess.run(
                [sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'],
                check=True,
            )
        except Exception as e:
            print(f'Custom_Error: something gone wrong with installing from requirements.txt. Check the Error: {e}')
            
    def display_and_save_libs(self):
        try:
            result = subprocess.run(
                [sys.executable, '-m', 'pip', 'freeze'],
                text=True,
                capture_output=True
            )
            print(result.stdout)
            with open('requirements.txt', 'w', encoding='utf-8') as file:
                file.write(result.stdout)
        except Exception as e:
            print(f'Custom_Error: something gone wrong with display_and_save_libs method. Check the Error: {e}')
            
    def archive_env(self, venv_path):
        try:
            archive_name = f"{self.env_name}_env.tar.gz"
            with tarfile.open(archive_name, "w:gz") as tar:
                tar.add(venv_path, arcname=os.path.basename(venv_path))
            print(f"Environment archived as {archive_name}")
            return archive_name
        except Exception as e:
            print(f"Failed to archive environment: {e}")
            return None
            
    
def main():
    try:
        my_app = AddReq(env_name='brutanaj')
        path = my_app.check_env()
        my_app.write_base_libs()
        my_app.install_libs()
        my_app.display_and_save_libs()
        my_app.archive_env(path)
    except Exception as e:
        print(f'Something wrong with main() run. Check the error: {e}')
    
if __name__ == '__main__':
    main()
        
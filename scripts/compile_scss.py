import sass
import os

def compile_scss():
    source = 'app/scss/main.scss'
    destination = 'app/static/css/main.css'
    
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    
    with open(destination, 'w') as f:
        f.write(sass.compile(filename=source, output_style='compressed'))
    
    print(f"Compiled {source} to {destination}")

if __name__ == '__main__':
    compile_scss()

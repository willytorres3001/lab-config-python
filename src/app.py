import os
import configparser

def cargar_configuracion():
    # Busca la variable de entorno 'APP_ENV', si no existe, usa 'dev' por defecto
    env = os.getenv("APP_ENV", "dev")
    
    # Decide qué archivo leer según el entorno
    if env == "test":
        config_file = "config_test.ini"
    elif env == "prod":
        config_file = "config_prod.ini"
    else:
        config_file = "config_dev.ini"
        env = "dev"
        
    # Carga el archivo seleccionado
    config = configparser.ConfigParser()
    config.read(config_file, encoding="utf-8")
    return env, config

def main():
    env, config = cargar_configuracion()
    
    # Lee los valores del archivo .ini correspondiente
    app_name = config["app"]["name"]
    message = config["app"]["message"]
    debug = config["app"].getboolean("debug")
    
    # Imprime el reporte en consola
    print("==============================")
    print(f"Aplicación : {app_name}")
    print(f"Entorno    : {env}")
    print(f"Mensaje    : {message}")
    print(f"Debug      : {debug}")
    print("==============================")

if __name__ == "__main__":
    main()
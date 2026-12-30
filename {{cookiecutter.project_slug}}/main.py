from src.utils import load_config, setup_logger

def main():
    config = load_config()
    logger = setup_logger(config["project"]["name"])

    logger.info("Iniciando pipeline ETL...")
    # 1. Extract
    # 2. Validate Schema & Quality
    # 3. Transform
    # 4. Load & Statistics
    logger.info("Pipeline finalizado exitosamente.")

if __name__ == "__main__":
    main()
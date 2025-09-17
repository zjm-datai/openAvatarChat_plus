


import argparse

from fastapi import FastAPI

from chat_engine.chat_engine import ChatEngine

from service.service_utils.logger_utils import config_loggers
from service.service_utils.service_config_loader import load_config


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", type=str, help="service host address")
    parser.add_argument("--port", type=int, help="service host port")
    parser.add_argument("--config", type=str, default="config/chat_with_nt_api.yaml", help="config file to use")
    parser.add_argument("--env", type=str, default="default", help="environment to use in config file")
    return parser.parse_args()

def create_app():
    app = FastAPI()

    return app

def main():
    args = parse_args()
    logger_config, service_config, engine_config = load_config(args)

    # TODO: 设置 modelscope 的默认下载地址

    config_loggers(logger_config)

    chat_engine = ChatEngine()
    app = create_app()

    chat_engine.initialize(engine_config, app=app)
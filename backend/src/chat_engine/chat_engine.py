


import os
from typing import Optional

from chat_engine.core.handler_manager import HandlerManager

from chat_engine.data_models.chat_engine_config_data import ChatEngineConfigModel



from engine_utils.directory_info import DirectoryInfo


class ChatEngine(object):

    def __init__(self):
        self.inited = False
        self.engine_config: Optional[ChatEngineConfigModel] = None
        self.handler_manager: HandlerManager = HandlerManager(self)

    def initialize(
        self,
        engine_config: ChatEngineConfigModel,
        app=None
    ):
        if self.inited:
            return
        
        self.engine_config = engine_config

        if not os.path.isabs(engine_config.model_root):
            engine_config.model_root = os.path.join(
                DirectoryInfo.get_project_dir(), engine_config.model_root
            )
        
        self.handle_manager.initialize(engine_config)
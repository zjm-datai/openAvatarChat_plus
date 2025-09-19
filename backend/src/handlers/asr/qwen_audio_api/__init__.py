


from abc import ABC
from typing import Dict, Optional, cast

from pydantic import BaseModel, Field

from chat_engine.common.handler_base import HandlerBase, HandlerBaseInfo, HandlerDataInfo
from chat_engine.data_models.chat_engine_config_data import ChatEngineConfigModel, HandlerBaseConfigModel
from chat_engine.data_models.chat_data_type import ChatDataType


class QwenAudioConfig(HandlerBaseConfigModel, BaseModel):
    model_name: str = Field(
        default="qwen_audio_2_api"
    )

class QwenAudioApi_HandlerASR(HandlerBase, ABC):
    def __init__(self):
        super().__init__()

    def get_handler_info(self) -> HandlerBaseInfo:
        return HandlerBaseInfo(
            name="QwenAudioApi",
            config_model=QwenAudioConfig
        )
    
    def load(self, engine_config: ChatEngineConfigModel, handler_config: Optional[BaseModel] = None):
        if isinstance(handler_config, QwenAudioConfig):
            self.model_name = handler_config.model_name

    def handle(
        self,
        context: HandlerContext,
        inputs: ChatData,
        output_definitions: Dict[ChatDataType, HandlerDataInfo]
    ):
        output_definition = output_definitions.get(ChatDataType.HUMAN_TEXT).definition
        context = cast(ASRContext)
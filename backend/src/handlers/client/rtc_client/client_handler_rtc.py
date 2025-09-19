
from typing import Dict, Optional, cast


from chat_engine.common.client_handler_base import ClientHandlerBase, ClientSessionDelegate
from src.chat_engine.common.engine_channel_type import EngineChannelType
from src.chat_engine.data_models.chat_engine_config_data import ChatEngineConfigModel, HandlerBaseConfigModel


class RtcClientSessionDelegate(ClientSessionDelegate):
    def __init__(self):
        pass


class ClientHandlerRtc(ClientHandlerBase):
    def __init__(self):
        super().__init__()
        self.engine_config = None
        self.handler_config = None
        self.rtc_streamer_factory: Optional[RtcStream] = None

        self.output_bundle_definitions: Dict[EngineChannelType, DataBundleDefinition] = {}

    def load(
        self,
        engine_config: ChatEngineConfigModel,
        handler_config: Optional[HandlerBaseConfigModel] = None
    ):
        self.engine_config = engine_config
        self.handler_config = cast(ClientRtcConfigModel, handler_config)
        self.prepare_rtc_definitions()

    def prepare_rtc_definitions(self):
        self.rtc_streamer_factory = RtcStream(
            session_id=None,
        )
        
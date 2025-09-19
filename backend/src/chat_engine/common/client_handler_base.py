
from abc import ABC, abstractmethod
from typing import Optional, Tuple, Union

import numpy as np

from chat_engine.common.handler_base import HandlerBase
from chat_engine.common.engine_channel_type import EngineChannelType
from chat_engine.data_models.chat_data.chat_data_model import ChatData
from chat_engine.data_models.chat_signal import ChatSignal


class ClientSessionDelegate(ABC):
    @abstractmethod
    async def get_data(
        self,
        modality: EngineChannelType,
        timeout: Optional[float] = 0.1
    ) -> Optional[ChatData]:
        pass

    @abstractmethod
    def put_data(
        self,
        modality: EngineChannelType,
        data: Union[np.ndarray, str],
        timestamp: Optional[Tuple[int, int]] = None,
        samplerate: Optional[int] = None,
        loopback: bool = False
    ):
        pass

    @abstractmethod
    def get_timestamp(self) -> Tuple[int, int]:
        pass

    @abstractmethod
    def emit_signal(self, signal: ChatSignal):
        pass

    @abstractmethod
    def clear_data(self):
        pass

class ClientHandlerBase(HandlerBase, ABC):
    def __init__(self):
        super().__init__()
        

    
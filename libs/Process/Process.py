from abc import ABC

from app.ProducerProc import Producer
from libs.JobQueue.JobQueue import JobQueue, IJobQueue
from libs.Proc.Proc import abThreadProc


class IProcess(ABC):


    pass




class abProcess(IProcess , ABC):

    def __init__(self , name):
        self._name = name
        pass

    pass





class AppProcess(abProcess ):

    def __init__(self  ):
        super().__init__("APP")

        from libs.Thread.ThreadController import ThreadController
        self._thread_controller = ThreadController()
        # self._jobQueue = jobQueue

    def getThreadController(self):
        return self._thread_controller

    def appendThread(self , threadProc : abThreadProc):
        self._thread_controller.append(
            threadProc
        )

    def Start(self):
        self._thread_controller.Start()


        pass
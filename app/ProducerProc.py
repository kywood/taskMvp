from abc import abstractmethod

from libs.JobQueue.JobQueue import IJobQueue
from libs.Proc.Proc import abThreadProc

#
# class abJobProc(abThreadProc):
#     def __init__(self , name , job_queue : IJobQueue):
#         super().__init__(name)
#         self._job_queue = job_queue


class Producer(abThreadProc):

    def __init__(self, job_queue : IJobQueue):
        super().__init__("Producer" , job_queue)
        pass


    def HandleThread(self):
        # print("abThreading ")
        while True:
            self._jobQueue().PutWithLock("message")

            import time
            time.sleep(1)



        pass


    pass



class Consumer(abThreadProc):

    def __init__(self , name , job_queue: IJobQueue):
        super().__init__(name , job_queue)


    def HandleThread(self):
        while True:
            value = self._jobQueue().PopWithLock()

            if value is not None:
                print(f"[INFO] consumer : {self.Name} -- {value}")

            import time
            time.sleep(1)

        pass
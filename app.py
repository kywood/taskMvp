from app.ProducerProc import Producer, Consumer
from libs.JobQueue.JobQueue import JobQueue
from libs.Process.Process import AppProcess


def main():
    app = AppProcess()

    jobQueue = JobQueue()

    app.appendThread(
        Producer(jobQueue  )
    )

    app.appendThread(
        Consumer( "consumer1" , jobQueue)
    )

    app.appendThread(
        Consumer("consumer2" ,jobQueue)
    )


    app.Start()

    while True:

        import time
        time.sleep(1)

        print("[INFO] main loop ")

    pass



if __name__ == '__main__':
    main()
# ==============================================================================
# SCRIPT:          CRONTASK_SC_JMSQUEUECRONTASK
# LP:              N/A (CronTask - configured in Maximo Cron Task Setup)
# OBJECT:          CRONTASK
# DESCRIPTION:     JMS Queue CronTask that manages JMS queue consumption.
#                  Refreshes settings, creates a JMS consumer, deletes all
#                  messages from the queue, and commits the transaction.
#                  Overrides base JMSQueueCronTask to purge queue on each run.
#
# CONVERTED FROM:  tmg.iface.jms.TMG_JMSQueueCronTask
#
# ORIGINAL HISTORY:
# (Decompiled from JMSQueueCronTask.class - no original history available)
#
# CONVERSION HISTORY:
# CHG DATE   DEV NTID   DESCRIPTION
# --------   --------   ---------------------------------------------------------
# 20260226   SPIDERMAN  Converted from Java to Jython automation script for MAS 9
#
# PWC REVIEW: Pending
# ==============================================================================

from java.rmi import RemoteException

from psdi.iface.mic import MicUtil
from psdi.iface.jms import JMSQueueConsumer
from psdi.iface.jms import MaxQueueCache
from psdi.iface.jms import MessageErrorHandlerFactory
from psdi.server import MXServer
from psdi.util import MXApplicationException

logger = MicUtil.INTEGRATIONLOGGER
class_name = "CRONTASK_SC_JMSQUEUECRONTASK"

# ---------------------------------------------------------------------------
# Module-level state (mirrors Java instance fields)
# ---------------------------------------------------------------------------
consumer = None
processor = None
user_info = None
msg_err_handler = None
stop_on_error = True
qualified_instance_name = None
selector = None
queue_name = None
message_processor = None
error_queue = False
propagate_user = False
user_cache = None
queue_user_cache_size = 10


def get_parameters():
    """Reference documentation for cron task parameters.
    In MAS 9 automation script context, parameters are configured in
    Cron Task Setup, not programmatically.

    Parameters:
        QUEUENAME          - Name of the JMS queue to consume from
        MESSAGEPROCESSOR   - Fully qualified class name of the message processor
        TARGETENABLED      - Whether target is enabled (default: 0)
        SELECTOR           - JMS message selector expression
        ERRORQUEUE         - Whether this is an error queue (default: 0)
    """
    pass


def cache_resources():
    """Cache the message processor and error handler, then recreate the consumer.

    Instantiates the MessageProcessor class, obtains the message error handler
    from the factory, kills any existing consumer, and creates a new one.
    """
    global processor, msg_err_handler

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering cache_resources()")

    try:
        processor_class = Class.forName(message_processor)
        processor = processor_class.newInstance()
        msg_err_handler = MessageErrorHandlerFactory.getInstance().getMsgErrHandler(queue_name)
        kill_consumer()
        create_consumer()
    except Exception, ex:
        if logger.isErrorEnabled():
            logger.error(class_name + ": cache_resources() failed: " + str(ex), ex)
        raise

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving cache_resources()")


def refresh_settings():
    """Read cron task parameters and refresh cached resources.

    Reads SELECTOR, QUEUENAME, ERRORQUEUE, and MESSAGEPROCESSOR parameters
    from the cron task instance, then calls cache_resources() to rebuild
    the JMS consumer and processor.
    """
    global selector, queue_name, error_queue, message_processor

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering refresh_settings()")

    try:
        selector = service.getParamAsString("SELECTOR")
        queue_name = service.getParamAsString("QUEUENAME")

        try:
            error_queue = service.getParamAsBoolean("ERRORQUEUE")
            if logger.isDebugEnabled():
                logger.debug(class_name + ": ERRORQUEUE set to " + str(error_queue)
                             + " for cron " + str(qualified_instance_name))
        except Exception, me:
            error_queue = False
            if logger.isDebugEnabled():
                logger.debug(class_name + ": Error reading ERRORQUEUE property"
                             + " - setting default value to " + str(error_queue)
                             + " for cron " + str(qualified_instance_name))

        message_processor = service.getParamAsString("MESSAGEPROCESSOR")
        cache_resources()
    except Exception, e:
        if logger.isErrorEnabled():
            logger.error(class_name + ": refresh_settings() error: " + str(e.getMessage()), e)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving refresh_settings()")


def create_consumer():
    """Create a new JMSQueueConsumer from MaxQueueCache configuration.

    Looks up the queue configuration by name and creates a consumer with
    the configured connection factory, selector, and environment.

    Raises:
        MXApplicationException: If queue name is not found in cache.
    """
    global consumer

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering create_consumer()")

    qcfg = MaxQueueCache.getInstance().getQueueConfig(queue_name)
    if qcfg is None:
        params = [queue_name]
        raise MXApplicationException("iface", "InvalidQueueName", params)

    consumer = JMSQueueConsumer(queue_name, qcfg.getConfactName(), selector, 1, qcfg.getEnv())

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving create_consumer()")


def kill_consumer():
    """Close the existing JMS consumer if one exists."""
    global consumer

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering kill_consumer()")

    if consumer is not None:
        try:
            consumer.close()
        except Exception, ex:
            if logger.isErrorEnabled():
                logger.error(class_name + ": Error closing consumer: " + str(ex), ex)

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving kill_consumer()")


def cronAction():
    """Main cron task action - purge all messages from the configured JMS queue.

    Flow:
    1. Log start with queue name, selector, and server name
    2. Refresh settings (re-read params, recreate consumer)
    3. If consumer is valid: delete all messages and commit
    4. If consumer is invalid: log error, kill consumer
    5. Always kill consumer in finally block
    """
    global consumer, qualified_instance_name

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Entering cronAction()")

    # Capture the qualified instance name from the cron task instance
    try:
        cron_inst = service.getCrontaskInstance()
        qualified_instance_name = (str(cron_inst.getString("crontaskname"))
                                   + "." + str(cron_inst.getString("instancename")))
    except Exception, ex:
        if logger.isErrorEnabled():
            logger.error(class_name + ": Error getting instance name: " + str(ex), ex)

    try:
        logger.info(class_name + ": cronAction start for Integration crontask "
                    + str(qualified_instance_name) + " for queue=" + str(queue_name)
                    + " with selector=" + str(selector)
                    + " for server " + str(MXServer.getMXServer().getName()))
        refresh_settings()
    except RemoteException, e:
        if logger.isErrorEnabled():
            logger.error(class_name + ": RemoteException in cronAction: " + str(e.getMessage()), e)

    try:
        if consumer is not None and consumer.isValid():
            try:
                if logger.isDebugEnabled():
                    logger.debug(class_name + ": got consumer " + str(consumer)
                                 + " for task " + str(qualified_instance_name)
                                 + " with queue name " + str(queue_name)
                                 + " with selector " + str(selector)
                                 + " and processor " + str(message_processor)
                                 + " and error handler " + str(msg_err_handler)
                                 + " server name " + str(MXServer.getMXServer().getName()))

                consumer.deleteAllMessages()
                consumer.commitTx()

            except RemoteException, e:
                if logger.isErrorEnabled():
                    logger.error(class_name + ": RemoteException deleting messages: "
                                 + str(e.getMessage()), e)
            except Exception, e:
                if logger.isErrorEnabled():
                    logger.error(class_name + ": Exception deleting messages: "
                                 + str(e.getMessage()), e)
        else:
            try:
                if logger.isErrorEnabled():
                    logger.error(class_name
                                 + ": cronAction() - Cannot create a valid jms consumer "
                                 + str(consumer) + " for crontask "
                                 + str(qualified_instance_name)
                                 + ". Will go back to sleep - server name "
                                 + str(MXServer.getMXServer().getName()))
                kill_consumer()
                consumer = None
                return
            except Exception, e:
                if logger.isErrorEnabled():
                    logger.error(class_name + ": Error in consumer cleanup: "
                                 + str(e.getMessage()), e)

        try:
            logger.info(class_name + ": cronAction end for Integration crontask "
                        + str(qualified_instance_name) + " for queue=" + str(queue_name)
                        + " with selector=" + str(selector)
                        + " for server " + str(MXServer.getMXServer().getName()))
        except RemoteException, e:
            if logger.isErrorEnabled():
                logger.error(class_name + ": RemoteException in end log: "
                             + str(e.getMessage()), e)
    finally:
        kill_consumer()
        consumer = None

    if logger.isDebugEnabled():
        logger.debug(class_name + ": Leaving cronAction()")


# ---------------------------------------------------------------------------
# Main entry point - called by Maximo Cron Task framework
# ---------------------------------------------------------------------------
cronAction()

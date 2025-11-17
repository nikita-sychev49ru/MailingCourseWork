from celery import shared_task
import logging

logger = logging.getLogger(__name__)


@shared_task
def send_mailing_task(mailing_id):
    try:
        from mailing.services import send_message
        from mailing.models import Mailing

        mailing = Mailing.objects.get(id=mailing_id)
        success, attempt = send_message(mailing_id)

        if success:
            logger.info(f"Рассылка {mailing_id} отправлена через Celery")
            return f"Успешно: {attempt.server_response}"
        else:
            logger.warning(f"Рассылка {mailing_id} не отправлена: {attempt.server_response}")
            return f"Ошибка: {attempt.server_response}"

    except Exception as e:
        logger.error(f"Ошибка в Celery задаче: {str(e)}")
        return f"Ошибка задачи: {str(e)}"
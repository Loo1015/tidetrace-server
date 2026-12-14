from typing import Literal, Protocol


class NotificationAdapter(Protocol):
    """验证码通知通道抽象：默认开放邮箱通道，短信通道预留开关（ENABLE_SMS_AUTH=false）。"""

    async def send_verification_code(
        self,
        *,
        target: str,
        channel: Literal["email", "sms"],
        purpose: Literal["register", "login", "reset_password", "bind"],
        code: str,
    ) -> None: ...

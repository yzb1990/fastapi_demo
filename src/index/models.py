from typing import Optional

from sqlalchemy import BigInteger, Index, Integer, String, TIMESTAMP, text
from sqlalchemy.dialects.mysql import TINYINT, VARCHAR
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
import datetime

from src.models import Base


class Menu(Base):
    __tablename__ = 'menu'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    menu_id: Mapped[int] = mapped_column(BigInteger)
    pid: Mapped[int] = mapped_column(BigInteger)
    name: Mapped[str] = mapped_column(String(100))
    code: Mapped[str] = mapped_column(String(100))
    to_code: Mapped[str] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(String(100))
    level: Mapped[int] = mapped_column(Integer)
    select: Mapped[int] = mapped_column(TINYINT(1), server_default=text("'0'"))
    type: Mapped[Optional[int]] = mapped_column(Integer, server_default=text("'1'"), comment='1 菜单，2 按钮')
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class Role(Base):
    __tablename__ = 'role'
    __table_args__ = (
        Index('idx_role_id', 'role_id', unique=True),
        Index('idx_role_name', 'role_name', unique=True)
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    role_id: Mapped[int] = mapped_column(BigInteger)
    role_name: Mapped[str] = mapped_column(String(255))
    remark: Mapped[Optional[str]] = mapped_column(String(255))
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class RoleMenu(Base):
    __tablename__ = 'role_menu'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    role_id: Mapped[int] = mapped_column(BigInteger)
    menu_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))










class User(Base):
    __tablename__ = 'user'
    __table_args__ = (
        Index('idx_user_id', 'user_id', unique=True),
        Index('idx_username', 'username', unique=True)
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger)
    username: Mapped[str] = mapped_column(String(64))
    password: Mapped[str] = mapped_column(String(64))
    name: Mapped[str] = mapped_column(String(64))
    phone: Mapped[Optional[str]] = mapped_column(String(20))
    avatar: Mapped[Optional[str]] = mapped_column(String(255))
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class UserRole(Base):
    __tablename__ = 'user_role'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger)
    role_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))

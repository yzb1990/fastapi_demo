from typing import Optional

from sqlalchemy import BigInteger, Index, Integer, String, TIMESTAMP, text
from sqlalchemy.dialects.mysql import TINYINT, VARCHAR
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
import datetime


class Base(DeclarativeBase):
    pass


class Attr(Base):
    __tablename__ = 'attr'
    __table_args__ = (
        Index('idx_attr_id', 'attr_id', unique=True),
        Index('idx_attr_name', 'attr_name'),
        Index('idx_category_id', 'category_id')
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    attr_id: Mapped[int] = mapped_column(BigInteger)
    attr_name: Mapped[str] = mapped_column(VARCHAR(255))
    category_id: Mapped[int] = mapped_column(BigInteger)
    category_level: Mapped[int] = mapped_column(TINYINT)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class AttrValue(Base):
    __tablename__ = 'attr_value'
    __table_args__ = (
        Index('idx_attr_id', 'attr_id'),
        Index('idx_attr_value_id', 'attr_value_id', unique=True),
        Index('idx_value_name', 'value_name')
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    attr_value_id: Mapped[int] = mapped_column(BigInteger)
    value_name: Mapped[str] = mapped_column(VARCHAR(255))
    attr_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class Category1(Base):
    __tablename__ = 'category1'
    __table_args__ = (
        Index('idx_category1_id', 'category1_id', unique=True),
        Index('idx_name', 'name', unique=True)
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    category1_id: Mapped[int] = mapped_column(BigInteger)
    name: Mapped[str] = mapped_column(VARCHAR(255))
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class Category2(Base):
    __tablename__ = 'category2'
    __table_args__ = (
        Index('idx_category1_id', 'category1_id'),
        Index('idx_category2_id', 'category2_id', unique=True),
        Index('idx_name', 'name')
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    category2_id: Mapped[int] = mapped_column(BigInteger)
    name: Mapped[str] = mapped_column(VARCHAR(255))
    category1_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class Category3(Base):
    __tablename__ = 'category3'
    __table_args__ = (
        Index('idx_category2_id', 'category2_id'),
        Index('idx_category3_id', 'category3_id', unique=True),
        Index('idx_name', 'name')
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    category3_id: Mapped[int] = mapped_column(BigInteger)
    name: Mapped[str] = mapped_column(VARCHAR(255))
    category2_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class SaleAttr(Base):
    __tablename__ = 'sale_attr'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    sale_attr_id: Mapped[int] = mapped_column(BigInteger)
    sale_attr_name: Mapped[str] = mapped_column(String(255))
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class SaleAttrValue(Base):
    __tablename__ = 'sale_attr_value'
    __table_args__ = (
        Index('idx_sale_attr_value_id', 'sale_attr_value_id'),
        Index('idx_sale_attr_value_name', 'sale_attr_value_name')
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    sale_attr_value_id: Mapped[int] = mapped_column(BigInteger)
    sale_attr_value_name: Mapped[str] = mapped_column(String(255))
    sale_attr_id: Mapped[int] = mapped_column(BigInteger)
    spu_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class Sku(Base):
    __tablename__ = 'sku'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    sku_id: Mapped[int] = mapped_column(BigInteger)
    spu_id: Mapped[int] = mapped_column(BigInteger)
    category_3_id: Mapped[int] = mapped_column(BigInteger)
    tm_id: Mapped[int] = mapped_column(BigInteger)
    sku_name: Mapped[str] = mapped_column(String(255))
    weight: Mapped[str] = mapped_column(String(255))
    price: Mapped[int] = mapped_column(BigInteger)
    sku_desc: Mapped[str] = mapped_column(String(255))
    sku_default_img: Mapped[str] = mapped_column(String(255))
    is_sale: Mapped[int] = mapped_column(TINYINT(1), server_default=text("'0'"))


class SkuAttrValue(Base):
    __tablename__ = 'sku_attr_value'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    sku_attr_value_id: Mapped[int] = mapped_column(BigInteger)
    attr_id: Mapped[int] = mapped_column(BigInteger)
    value_id: Mapped[int] = mapped_column(BigInteger)
    value_name: Mapped[str] = mapped_column(String(255))
    attr_name: Mapped[str] = mapped_column(String(255))
    sku_id: Mapped[int] = mapped_column(BigInteger)


class SkuImage(Base):
    __tablename__ = 'sku_image'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    image_id: Mapped[int] = mapped_column(BigInteger)
    sku_id: Mapped[int] = mapped_column(BigInteger)
    image_url: Mapped[str] = mapped_column(String(255))
    spu_image_id: Mapped[int] = mapped_column(BigInteger)
    is_default: Mapped[str] = mapped_column(String(1), server_default=text("'0'"))


class SkuSaleAttrValue(Base):
    __tablename__ = 'sku_sale_attr_value'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    sku_sale_attr_value_id: Mapped[int] = mapped_column(BigInteger)
    sale_attr_id: Mapped[int] = mapped_column(BigInteger)
    sale_attr_value_id: Mapped[int] = mapped_column(BigInteger)
    sale_attr_name: Mapped[str] = mapped_column(String(255))
    sale_attr_value_name: Mapped[str] = mapped_column(String(255))
    sku_id: Mapped[int] = mapped_column(BigInteger)


class Spu(Base):
    __tablename__ = 'spu'
    __table_args__ = (
        Index('idx_spu_id', 'spu_id'),
        Index('idx_spu_name', 'spu_name')
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    spu_id: Mapped[int] = mapped_column(BigInteger)
    spu_name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(String(255))
    category3_id: Mapped[int] = mapped_column(BigInteger)
    tm_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class SpuImageList(Base):
    __tablename__ = 'spu_image_list'
    __table_args__ = (
        Index('idx_image_id', 'image_id'),
        Index('idx_image_name', 'image_name')
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    image_id: Mapped[int] = mapped_column(BigInteger)
    image_name: Mapped[str] = mapped_column(String(255))
    image_url: Mapped[str] = mapped_column(String(255))
    spu_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class SpuSaleAttr(Base):
    __tablename__ = 'spu_sale_attr'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    spu_sale_attr_id: Mapped[int] = mapped_column(BigInteger)
    base_sale_attr_id: Mapped[int] = mapped_column(BigInteger)
    sale_attr_name: Mapped[str] = mapped_column(String(255))
    spu_id: Mapped[int] = mapped_column(BigInteger)
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))


class Trademark(Base):
    __tablename__ = 'trademark'
    __table_args__ = (
        Index('idx_tm_id', 'tm_id', unique=True),
        Index('idx_tm_name', 'tm_name', unique=True)
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    tm_id: Mapped[int] = mapped_column(BigInteger)
    tm_name: Mapped[str] = mapped_column(String(255))
    logo_url: Mapped[str] = mapped_column(String(255))
    create_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP,
                                                                     server_default=text('CURRENT_TIMESTAMP'))
    update_time: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text(
        'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP'))

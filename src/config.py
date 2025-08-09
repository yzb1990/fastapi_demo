TORTOISE_ORM = {
    "connections": {
        "default": "mysql://root:rootpassword@127.0.0.1:3307/vue3_admin"  # MySQL 连接字符串
    },
    "apps": {
        "models": {
            "models": ["src.auth.models", "aerich.models"],
            "default_connection": "default",
        }
    }
}
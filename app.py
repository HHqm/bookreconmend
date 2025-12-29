"""
FastAPI 主应用入口
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from src.config.settings import settings
from src.modules.book import book_router
from src.modules.video import video_router
from src.modules.game import game_router
from src.modules.chat import chat_router
from src.modules.tarot import tarot_router
from src.modules.roleplay import router as roleplay_router
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# 创建 FastAPI 应用
app = FastAPI(
    title="BookMaster API",
    description="基于 Coze 智能体的书籍推荐与互动平台",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 健康检查
@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {"status": "ok", "service": "bookmaster-api"}


@app.get("/")
async def root():
    """根路径"""
    return {
        "service": "BookMaster API",
        "version": "1.0.0",
        "docs": "/docs"
    }


# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "服务器内部错误",
            "detail": str(exc) if settings.debug else None
        }
    )


# 注册路由
app.include_router(book_router)
app.include_router(video_router)
app.include_router(game_router)
app.include_router(chat_router)
app.include_router(tarot_router)
app.include_router(roleplay_router)


# 启动事件
@app.on_event("startup")
async def startup_event():
    logger.info("BookMaster API is starting up...")
    logger.info(f"Debug mode: {settings.debug}")


# 关闭事件
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("BookMaster API is shutting down...")


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug,
        log_level="info"
    )


from fastapi import FastAPI
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from src.api import register_routes
from src.logging import configure_logging, LogLevels
from src.database.core import Base, engine
from src.rate_limiter import limiter
import src.entities

configure_logging(LogLevels.info)

app = FastAPI()
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)
app.add_exception_handler(RateLimitExceeded, lambda request,
                          exc: limiter._rate_limit_exceeded_handler(request, exc))
Base.metadata.create_all(bind=engine)

register_routes(app)

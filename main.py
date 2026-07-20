from mcp.server.fastmcp import FastMCP
from datetime import datetime
from zoneinfo import ZoneInfo
import os

PORT = int(os.environ.get("PORT", 8000))

mcp = FastMCP(
    name="time-mcp",
    host="0.0.0.0",
    port=PORT
)

@mcp.tool()
def get_current_time(timezone_name: str = "Asia/Shanghai"):
    """获取指定时区当前时间"""
    try:
        tz = ZoneInfo(timezone_name)
        now = datetime.now(tz)
        return {
            "timezone": timezone_name,
            "datetime": now.strftime("%Y-%m-%d %H:%M:%S"),
            "utc_offset": str(now.utcoffset())
        }
    except Exception as e:
        return {
            "error": str(e),
            "message": "Invalid timezone"
        }

@mcp.tool()
def list_common_timezones():
    """返回常用时区列表"""
    return [
        "Asia/Shanghai",
        "Asia/Tokyo",
        "Asia/Singapore",
        "Europe/London",
        "Europe/Paris",
        "America/New_York",
        "America/Los_Angeles"
    ]

if __name__ == "__main__":
    print(f"Starting Time MCP on port {PORT}")
    mcp.run(transport="streamable-http")

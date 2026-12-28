import asyncio
import json
from types import SimpleNamespace
from unittest.mock import AsyncMock

from src.services.charts import render_charts


def test_both_charts_keep_order_and_share_scenarios():
    items = [
        SimpleNamespace(title=f"a/r{i}", url=f"https://github.com/a/r{i}",
                        metadata={"trending_period": period, "description": "editor"})
        for period in ["weekly", "monthly"] for i in range(1, 12)
    ]
    client = AsyncMock()
    client.complete.return_value = json.dumps({"a/r1": "编辑代码"})
    result = asyncio.run(render_charts(items, client))
    assert result.count("10. [a/r10]") == 2
    assert "a/r11" not in result
    assert result.count("编辑代码") == 1
    assert len(json.loads(client.complete.call_args.kwargs["user"])) == 10

    client.complete.side_effect = TimeoutError
    partial = asyncio.run(render_charts(items[:11], client))
    assert "本次未获取到榜单" in partial
    assert "10. [a/r10]" in partial

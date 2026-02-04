import pytest
from datetime import datetime, UTC
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


class TestHealthEndpoint:
    """ヘルスチェックエンドポイントのテストクラス"""

    def test_health_check_returns_200(self):
        """ヘルスチェックが200を返すことを確認"""
        response = client.get("/health")
        assert response.status_code == 200

    def test_health_check_returns_ok_status(self):
        """ヘルスチェックがstatusフィールドに'ok'を含むことを確認"""
        response = client.get("/health")
        data = response.json()
        assert "status" in data
        assert data["status"] == "ok"

    def test_health_check_returns_timestamp(self):
        """ヘルスチェックがタイムスタンプを含むことを確認"""
        response = client.get("/health")
        data = response.json()
        assert "timestamp" in data

        # タイムスタンプがISO 8601形式であることを確認
        timestamp = data["timestamp"]
        assert timestamp.endswith("Z")

        # パース可能であることを確認
        try:
            datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        except ValueError:
            pytest.fail(f"Invalid ISO 8601 timestamp: {timestamp}")

    def test_health_check_returns_version(self):
        """ヘルスチェックがバージョン情報を含むことを確認"""
        response = client.get("/health")
        data = response.json()
        assert "version" in data
        assert data["version"] == "1.0.0"

    def test_health_check_response_structure(self):
        """ヘルスチェックレスポンスの完全な構造を確認"""
        response = client.get("/health")
        data = response.json()

        # 必須フィールドが全て存在することを確認
        required_fields = ["status", "timestamp", "version"]
        for field in required_fields:
            assert field in data, f"Missing required field: {field}"

        # フィールドの型を確認
        assert isinstance(data["status"], str)
        assert isinstance(data["timestamp"], str)
        assert isinstance(data["version"], str)

    def test_health_check_multiple_calls(self):
        """複数回のヘルスチェックが全て成功することを確認"""
        for _ in range(5):
            response = client.get("/health")
            assert response.status_code == 200
            assert response.json()["status"] == "ok"

    def test_health_check_timestamp_is_recent(self):
        """ヘルスチェックのタイムスタンプが現在時刻に近いことを確認"""
        response = client.get("/health")
        data = response.json()

        timestamp = datetime.fromisoformat(data["timestamp"].replace("Z", "+00:00"))
        now = datetime.now(UTC)

        # タイムスタンプが現在時刻の前後5秒以内であることを確認
        time_diff = abs((now - timestamp).total_seconds())
        assert time_diff < 5, f"Timestamp difference too large: {time_diff}s"


class TestRootEndpoint:
    """ルートエンドポイントのテストクラス"""

    def test_root_returns_200(self):
        """ルートエンドポイントが200を返すことを確認"""
        response = client.get("/")
        assert response.status_code == 200

    def test_root_returns_welcome_message(self):
        """ルートエンドポイントがウェルカムメッセージを返すことを確認"""
        response = client.get("/")
        data = response.json()
        assert "message" in data
        assert "AI-Driven PM/PdM API" in data["message"]

    def test_root_provides_navigation_links(self):
        """ルートエンドポイントがナビゲーションリンクを提供することを確認"""
        response = client.get("/")
        data = response.json()
        assert "docs" in data
        assert "health" in data
        assert data["docs"] == "/docs"
        assert data["health"] == "/health"

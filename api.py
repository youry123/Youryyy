import requests
from typing import Union, List, Dict, Any

class BuyTheFansAPI:
    def __init__(self, api_key: str, api_url: str = "https://buythefans.com/api/v2"):
        self.api_key = api_key
        self.api_url = api_url

    def _connect(self, data: Dict[str, Any]) -> Dict[str, Any]:
        data["key"] = self.api_key
        try:
            response = requests.post(
                self.api_url,
                data=data,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=30,
                verify=False  # matching the PHP which disables SSL verify
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}

    def order(self, data: Dict[str, Any]) -> Dict[str, Any]:
        payload = {"action": "add", **data}
        return self._connect(payload)

    def status(self, order_id: Union[int, str]) -> Dict[str, Any]:
        return self._connect({"action": "status", "order": order_id})

    def multi_status(self, order_ids: List[Union[int, str]]) -> Dict[str, Any]:
        return self._connect({"action": "status", "orders": ",".join(map(str, order_ids))})

    def services(self) -> List[Dict[str, Any]]:
        return self._connect({"action": "services"})

    def refill(self, order_id: int) -> Dict[str, Any]:
        return self._connect({"action": "refill", "order": order_id})

    def multi_refill(self, order_ids: List[int]) -> Dict[str, Any]:
        return self._connect({"action": "refill", "orders": ",".join(map(str, order_ids))})

    def refill_status(self, refill_id: int) -> Dict[str, Any]:
        return self._connect({"action": "refill_status", "refill": refill_id})

    def multi_refill_status(self, refill_ids: List[int]) -> Dict[str, Any]:
        return self._connect({"action": "refill_status", "refills": ",".join(map(str, refill_ids))})

    def cancel(self, order_ids: List[int]) -> Dict[str, Any]:
        return self._connect({"action": "cancel", "orders": ",".join(map(str, order_ids))})

    def balance(self) -> Dict[str, Any]:
        return self._connect({"action": "balance"})

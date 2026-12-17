from typing import List, Dict, Any, Union
from apify_client import ApifyClient


class MegaZipClient:
    """
    Official Python client for the MegaZip OEM Auto, Motorcycle & Marine Parts Scraper on Apify.
    Actor URL: https://apify.com/faultcodewiki/megazip-scraper
    """

    ACTOR_ID = "faultcodewiki/megazip-scraper"

    def __init__(self, api_token: str):
        if not api_token:
            raise ValueError(
                "Apify API token is required. Get yours at https://console.apify.com/settings/integrations"
            )
        self.client = ApifyClient(api_token)

    def search_parts(
        self,
        part_numbers: Union[str, List[str]],
        **kwargs: Any,
    ) -> List[Dict[str, Any]]:
        """
        Batch-search OEM auto, motorcycle, and marine part numbers on MegaZip via Apify.
        """
        if isinstance(part_numbers, str):
            part_numbers = [part_numbers]

        run_input: Dict[str, Any] = {
            "partNumbers": part_numbers,
            **kwargs,
        }

        run = self.client.actor(self.ACTOR_ID).call(run_input=run_input)
        dataset_id = run.get("defaultDatasetId")
        if not dataset_id:
            return []

        return list(self.client.dataset(dataset_id).iterate_items())


__all__ = ["MegaZipClient"]
__version__ = "0.1.0"

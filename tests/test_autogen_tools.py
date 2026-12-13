import asyncio
import unittest
from unittest.mock import patch

from cookbooks import async_peoplesearch_tools as tools
from cookbooks.inbound_qualification_swarm import qualify_inbound_lead


class TestAutoGenCookbook(unittest.TestCase):
    @patch("cookbooks.async_peoplesearch_tools._sync_request")
    def test_async_tools_and_qualification(self, mock_req):
        def side_effect(method, path, body=None, api_key=None):
            if path == "/api/v1/tools" and body["tool"] == "email-verifier":
                return {"ok": True, "result": {"verdict": "deliverable", "found": True}}
            if path == "/api/v1/tools" and body["tool"] == "reverse-email-lookup":
                return {"ok": True, "result": {"found": True, "profile": {"name": "Alex Rivera", "title": "VP Sales", "company": "Acme", "linkedinUrl": "https://linkedin.com/in/alex"}}}
            return {"ok": True, "total": 10}

        mock_req.side_effect = side_effect
        res = asyncio.run(qualify_inbound_lead("alex@acme.com"))
        self.assertEqual(res["verdict"], "deliverable")
        self.assertEqual(res["tier"], "high_priority")
        self.assertEqual(res["company"], "Acme")

    @patch("cookbooks.async_peoplesearch_tools._sync_request")
    def test_batch_verifier(self, mock_req):
        mock_req.return_value = {"ok": True, "result": {"verdict": "deliverable"}}
        out = asyncio.run(tools.verify_email_batch(["a@x.com", "b@y.com"], concurrency=2))
        self.assertEqual(len(out), 2)
        self.assertEqual(out[0]["result"]["verdict"], "deliverable")


if __name__ == "__main__":
    unittest.main()

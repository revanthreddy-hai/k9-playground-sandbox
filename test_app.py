import threading
import unittest
import urllib.error
import urllib.request

from app import serve


class AppTest(unittest.TestCase):
    def setUp(self) -> None:
        self.server = serve(0)
        self.base = f"http://127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()

    def test_root_says_hello(self) -> None:
        with urllib.request.urlopen(self.base + "/") as response:
            self.assertEqual(response.read(), b"hello\n")

    def test_unknown_paths_are_not_found(self) -> None:
        with self.assertRaises(urllib.error.HTTPError) as raised:
            urllib.request.urlopen(self.base + "/missing")
        self.assertEqual(raised.exception.code, 404)


if __name__ == "__main__":
    unittest.main()

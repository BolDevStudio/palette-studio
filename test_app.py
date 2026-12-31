import io
import unittest
from app import app


class PaletteStudioTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health(self):
        r = self.client.get('/health')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json['status'], 'ok')

    def test_black_white_contrast(self):
        r = self.client.post('/api/contrast', json={
            'foreground': '#000000', 'background': '#FFFFFF'
        })
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json['ratio'], 21.0)
        self.assertTrue(r.json['aa_normal'])

    def test_near_threshold(self):
        r = self.client.post('/api/contrast', json={
            'foreground': '#777777', 'background': '#FFFFFF'
        })
        self.assertFalse(r.json['aa_normal'])

    def test_palette(self):
        with open('static/demo.png', 'rb') as f:
            r = self.client.post('/api/palette', data={
                'image': (f, 'demo.png')
            })
        self.assertEqual(r.status_code, 200)
        self.assertEqual(set(r.json['colors']), {
            '#183153', '#F6BC57', '#4DB6AC', '#F4F1EA'
        })

    def test_invalid_image(self):
        r = self.client.post('/api/palette', data={
            'image': (io.BytesIO(b'invalid'), 'bad.png')
        })
        self.assertEqual(r.status_code, 400)

    def test_invalid_hex(self):
        r = self.client.post('/api/contrast', json={
            'foreground': 'red', 'background': '#FFFFFF'
        })
        self.assertEqual(r.status_code, 400)


if __name__ == '__main__':
    unittest.main()

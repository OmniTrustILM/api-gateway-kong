"""Render the Kong configuration of the chart; no cluster access is required."""
import unittest

import yaml

from helm_render import object_by_name, render

EST_SERVICE = {
    'name': 'core-est',
    'host': 'core-service',
    'port': 8080,
    'protocol': 'http',
    'path': '/api/v1/protocols/.well-known/est',
    'routes': [{
        'name': 'core-est_route',
        'methods': ['GET', 'POST'],
        'strip_path': True,
        'preserve_host': True,
        'request_buffering': False,
        'response_buffering': False,
        'paths': ['/.well-known/est'],
    }],
}
EST_ONLY_KEYS = {'methods', 'request_buffering'}


def kong_config(values):
    return yaml.safe_load(object_by_name(render(values), 'ConfigMap', 'api-gateway-configmap')['data']['kong.yml'])


class KongConfigTest(unittest.TestCase):
    def test_est_route_is_rendered_by_default(self):
        services = kong_config({})['services']
        self.assertEqual([service['name'] for service in services][:4],
                         ['core', 'core-login-logout', 'core-est', 'fe-administrator'])
        self.assertEqual(services[2], EST_SERVICE)
        for service in services:
            if service['name'] != 'core-est':
                for route in service['routes']:
                    self.assertFalse(EST_ONLY_KEYS & route.keys(), route['name'])

    def test_request_log_omits_the_default_client_certificate_header(self):
        config = kong_config({'logging': {'request': True}})
        self.assertEqual(config['plugins'][0]['config']['custom_fields_by_lua'], {
            'request.headers': 'local headers = kong.log.serialize().request.headers; '
                               'headers["ssl-client-cert"] = nil; return headers'})

    def test_mcp_route_removes_the_default_client_certificate_header(self):
        services = {service['name']: service for service in kong_config({'global': {'mcp': {'enabled': True}}})['services']}
        self.assertEqual(services['mcp-server-service']['plugins'], [{
            'name': 'request-transformer', 'config': {'remove': {'headers': ['ssl-client-cert']}}}])

    def test_utils_value_left_from_an_earlier_release_adds_no_route(self):
        self.assertEqual(kong_config({'global': {'utils': {'enabled': True}}}), kong_config({}))


if __name__ == '__main__':
    unittest.main()

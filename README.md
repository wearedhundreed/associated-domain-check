# Associated Domain Check

An offline preflight check for Apple developers diagnosing Universal Links, shared web credentials, and App Clips. It compares a local apple-app-site-association JSON file with a local app entitlements file. No downloads, Apple credentials, or private project data are needed for the included demo.

## Try it (Python 3.9+)

    python3 aasa_check.py examples/apple-app-site-association examples/Demo.entitlements --host example.com --app-id EXAMPLETEAM.com.example.demo
    python3 -m unittest discover -s tests -v

Exit codes: 0 means the implemented checks pass; 1 means a mismatch or invalid structure; 2 means an input cannot be parsed. This is not an Apple device test. It doesn't interpret path matching rules, verify Apple's CDN or HTTPS setup, inspect a signed app, or handle wildcard or developer-mode entitlements. Use only exact hostnames.

Reference: https://developer.apple.com/documentation/xcode/supporting-associated-domains

## Development

Run the tests before submitting changes. Use synthetic examples only; do not include credentials, signing material, or real deployment configuration. The current tool is an offline preflight, not a substitute for Xcode or on-device verification.

## License

MIT. See [LICENSE](LICENSE).

See the [Universal Links iPhone demo](examples/UniversalLinksDemo/) for a sample app and a verification checklist.

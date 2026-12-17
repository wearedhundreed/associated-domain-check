# Universal Links iPhone demo

The sample displays the host and path of a Universal Link delivered by iOS. It does not make network requests, authenticate, store links, or display query strings. **Preview example route** demonstrates the UI only and does not exercise iOS link delivery.

## Offline configuration check

From the repository root:

    python3 aasa_check.py examples/apple-app-site-association examples/Demo.entitlements --host example.com --app-id EXAMPLETEAM.com.example.demo

The synthetic fixtures match the sample's bundle identifier, but they do not claim control of example.com.

## Build on a Mac

Install Xcode with an iOS simulator runtime and [XcodeGen](https://github.com/yonaskolb/XcodeGen), then run this from this demo directory:

    xcodegen generate
    xcodebuild -project UniversalLinksDemo.xcodeproj -scheme UniversalLinksDemo -sdk iphonesimulator -destination 'generic/platform=iOS Simulator' CODE_SIGNING_ALLOWED=NO build

Open the generated project in Xcode, select an iOS simulator, and use **Run**. Tap **Preview example route** to see the expected UI. The project intentionally has no signing team or associated-domains capability by default.

## Test actual Universal Links later

Use an HTTPS test domain you control and an Apple signing team that supports the Associated Domains capability. Set a unique bundle ID, add Associated Domains in Xcode, and substitute your test host and signed app identifier in local copies of the two fixtures. Serve the updated association file at that host's `/.well-known/apple-app-site-association`, rerun the checker with the matching values, and install the signed app. Tap a test link from another app to check that iOS opens this demo and that it displays the expected host and path. Do not commit real service settings or credentials.

Reference: [Supporting associated domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains).

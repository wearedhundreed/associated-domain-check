import SwiftUI

@main
struct UniversalLinksDemoApp: App {
    @State private var lastRoute: String?

    var body: some Scene {
        WindowGroup {
            VStack(alignment: .leading, spacing: 16) {
                Text("Universal Links Demo").font(.title)
                Text(lastRoute ?? "No link received.")
                    .font(.body.monospaced())
                    .textSelection(.enabled)
                Button("Preview example route") {
                    lastRoute = "example.com/open/demo (preview)"
                }
                Button("Clear") { lastRoute = nil }
            }
            .padding()
            .onOpenURL { url in
                guard url.scheme == "https", let host = url.host else { return }
                // Show the route only; never display query parameters or fragments.
                lastRoute = host + url.path
            }
        }
    }
}

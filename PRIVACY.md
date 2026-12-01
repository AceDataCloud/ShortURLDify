# Privacy

The plugin sends the HTTP or HTTPS destination entered in the workflow to `https://api.acedata.cloud/shorturl` with the Ace Data Cloud application API key. Any query string or fragment is part of the destination. Use URLs intended for sharing. Secret-bearing URLs, including signed download links and password-reset links, should stay out of the workflow. Anyone with the resulting short link may follow its redirect. See the [Ace Data Cloud privacy policy](https://platform.acedata.cloud/privacy).

Dify stores the application key as a provider credential and can record tool inputs and outputs in its workflow history. The plugin checks the credential using the read-only model catalog and sends the key only to `api.acedata.cloud`. It returns the short link to Dify. The plugin itself makes no request to the destination or returned short link and collects no separate telemetry.

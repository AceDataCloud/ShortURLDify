# Ace Short URL for Dify

Create a shareable short link in a Dify workflow without writing a custom HTTP node. Use the `short_url` output in an End node, notification, or another tool.

Import the [example Workflow](https://github.com/AceDataCloud/ShortURLDify/blob/main/examples/shorten-link.dify.yml) after installing the plugin, or assemble the three nodes below.

## Setup

1. Install Ace Short URL in your Dify workspace. For a local `.difypkg`, use your workspace's authorized local package settings.
2. Open **Tools → Ace Short URL → Authorize**. Paste a General application API key with access to Short URL and the read-only model catalog. Dify checks the key through the model catalog without creating a link. [Ace Data Cloud applications](https://platform.acedata.cloud/console/applications?utm_source=dify&utm_medium=referral&utm_campaign=evergreen) On the **General Application** card, if no key is shown, select **Create API Key**, then copy the key shown. For a separate key, use **Manage Keys → Create**.
3. Add **Shorten URL** to a Workflow. Bind **Destination URL** to a string input, then select **Shorten URL → short_url** in the End node. For example, shorten `https://example.org/catalog?campaign=winter`.
4. Run the workflow. The tool returns the short link immediately. Each run sends one Short URL API request and uses your Ace Data Cloud account. Review any usage charges in the console. [Short URL API](https://platform.acedata.cloud/documents/shorturl)

Use a public destination that you intend to share. The returned redirect can be opened by anyone who receives it. [Privacy](PRIVACY.md)

[Plugin source](https://github.com/AceDataCloud/ShortURLDify)

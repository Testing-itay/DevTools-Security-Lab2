package com.acme.pay

import android.webkit.WebView

class PaymentWebView(private val webView: WebView) {
    fun open(url: String) {
        webView.settings.javaScriptEnabled = true
        webView.loadUrl(url)
    }
}

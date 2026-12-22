package com.zaneschepke.wireguardautotunnel.data.repository

import com.zaneschepke.wireguardautotunnel.data.entity.Asset
import org.junit.Assert.assertEquals
import org.junit.Test

class ApkAssetSelectorTest {
    @Test
    fun selectsForkReleaseApkAndExtractsVersion() {
        val asset = Asset("hy-standalone-v5.14.1.apk", "https://example.test/hy.apk")

        val choice =
            ApkAssetSelector.select(
                assets = listOf(asset),
                flavor = "standalone",
                supportedAbis = listOf("arm64-v8a"),
            )

        assertEquals(asset, choice?.asset)
        assertEquals("5.14.1", choice?.version)
    }
}

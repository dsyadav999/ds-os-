// SPDX-License-Identifier: GPL-3.0-or-later
package com.ds.os;

/** P4x portrait geometry: compare actual upstream PhoneDisplay calculations at 2×/3×. */
public final class DsProfileTest {
    public static void main(String[] args) {
        PhoneDisplay low = new PhoneDisplay(PhoneDisplay.DEFAULT_POINTS, PhoneDisplay.DEFAULT_SCALE,
                false, 1080, 2400);
        PhoneDisplay high = new PhoneDisplay(360, 3, false, 1080, 2400);
        if (low.width != 720 || low.height != 1600 || !low.spec().equals("720x1600@2"))
            throw new AssertionError("Unexpected balanced rendering geometry: " + low.spec());
        if (high.width != 1080 || high.height != 2400 || !high.nativeFit())
            throw new AssertionError("Full-resolution rendering must remain available");
        if ((long) low.width * low.height * 9 != (long) high.width * high.height * 4)
            throw new AssertionError("2× uses four ninths of 3× raster pixels at equal points");
        System.out.println("DS profile: " + low.spec() + " vs " + high.spec() + "; geometry tests passed.");
    }
}

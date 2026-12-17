// SPDX-License-Identifier: GPL-3.0-or-later
package com.ds.os;

import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Path;

/** Original DS emblem. A short static splash avoids the upstream animated story. */
final class BootAnimation {
    static final float INTRO = 0.6f;
    static final float WIDTH = 232, TOP = -116, BOTTOM = 116;
    private final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Path top = shape(-95,-40, 0,-94, 95,-40, 0,14);
    private final Path left = shape(-95,-31, -5,23, -5,99, -95,45);
    private final Path right = shape(5,23, 95,-31, 95,45, 5,99);
    private static Path shape(float... pts) {
        Path a = new Path(); a.moveTo(pts[0],pts[1]);
        for(int i=2;i<pts.length;i+=2) a.lineTo(pts[i],pts[i+1]);
        a.close(); return a;
    }
    void draw(Canvas c,float cx,float cy,float unit,float t) {
        c.save(); c.translate(cx,cy); c.scale(unit,unit);
        p.setColor(0xff91ead2); c.drawPath(top,p);
        p.setColor(0xff327b91); c.drawPath(left,p);
        p.setColor(0xff5db8b3); c.drawPath(right,p);
        c.restore();
    }
}

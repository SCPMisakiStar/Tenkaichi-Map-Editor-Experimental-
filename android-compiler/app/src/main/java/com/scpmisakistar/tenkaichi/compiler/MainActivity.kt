package com.scpmisakistar.tenkaichi.compiler

import android.app.Activity
import android.os.Bundle
import android.view.Gravity
import android.widget.TextView

class MainActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(TextView(this).apply {
            text = "Compilación Android configurada correctamente.\n\nEste APK es una prueba del compilador; no contiene todavía el editor."
            textSize = 18f
            gravity = Gravity.CENTER
            setPadding(32, 32, 32, 32)
        })
    }
}

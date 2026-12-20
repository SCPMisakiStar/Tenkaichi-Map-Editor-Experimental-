package com.scpmisakistar.tenkaichimapeditor

import android.app.Activity
import android.content.Intent
import android.database.Cursor
import android.net.Uri
import android.os.Bundle
import android.provider.OpenableColumns
import android.view.Gravity
import android.view.MotionEvent
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView
import android.opengl.GLSurfaceView
import com.chaquo.python.PyObject
import com.chaquo.python.Python
import com.chaquo.python.android.AndroidPlatform
import java.io.File

class MainActivity : Activity() {
    private lateinit var glView: MapGLSurfaceView
    private lateinit var status: TextView
    private lateinit var python: PyObject

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        preparePython()
        buildInterface()
    }

    private fun preparePython() {
        if (!Python.isStarted()) Python.start(AndroidPlatform(this))
        python = Python.getInstance().getModule("app.android_bridge")
        val resourceRoot = File(filesDir, "editor_resources")
        val dataRoot = File(filesDir, "editor_data")
        copyAssets("", File(resourceRoot, "assets"))
        python.callAttr("configure", dataRoot.absolutePath, resourceRoot.absolutePath)
    }

    private fun copyAssets(assetPath: String, destination: File) {
        val names = assets.list(assetPath) ?: emptyArray()
        destination.mkdirs()
        for (name in names) {
            val childAsset = if (assetPath.isEmpty()) name else "$assetPath/$name"
            val childFile = File(destination, name)
            val children = assets.list(childAsset) ?: emptyArray()
            if (children.isNotEmpty()) copyAssets(childAsset, childFile)
            else assets.open(childAsset).use { input ->
                childFile.outputStream().use { output -> input.copyTo(output) }
            }
        }
    }

    private fun buildInterface() {
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(14), dp(12), dp(14), dp(10))
            setBackgroundColor(0xFF101318.toInt())
        }
        root.addView(TextView(this).apply {
            text = "TENKAICHI MAP EDITOR"
            textSize = 19f
            setTextColor(0xFFF1F2F4.toInt())
            gravity = Gravity.CENTER_VERTICAL
        })
        root.addView(TextView(this).apply {
            text = "Editor de escenarios · BT3 / TTT"
            textSize = 12f
            setTextColor(0xFFB7BEC8.toInt())
        })

        glView = MapGLSurfaceView(this, python) { showStatus(it) }
        root.addView(glView, LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f
        ))
        status = TextView(this).apply {
            text = "Preparando OpenGL ES 3.0…"
            textSize = 12f
            setTextColor(0xFFD9DDE3.toInt())
            setPadding(dp(2), dp(9), dp(2), dp(9))
        }
        root.addView(status)
        val actions = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
        }
        actions.addView(actionButton("Abrir mapa") { chooseMap() })
        actions.addView(actionButton("Centrar") { glView.resetCamera() })
        actions.addView(actionButton("Cuadrícula") { glView.toggleGrid() })
        actions.addView(actionButton("Colisión") { glView.toggleCollision() })
        root.addView(actions)
        setContentView(root)
    }

    private fun actionButton(label: String, action: () -> Unit) =
        Button(this).apply {
            text = label
            textSize = 11f
            isAllCaps = false
            minWidth = 0
            setPadding(dp(7), 0, dp(7), 0)
            setOnClickListener { action() }
        }

    private fun chooseMap() {
        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "*/*"
        }
        startActivityForResult(intent, REQUEST_OPEN_MAP)
    }

    @Deprecated("Kept compatible with the minimum Android API level")
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        if (requestCode != REQUEST_OPEN_MAP || resultCode != RESULT_OK) return
        val uri = data?.data ?: return
        try {
            val selected = copySelectedFile(uri)
            showStatus("Abriendo ${selected.name}…")
            glView.openMap(selected.absolutePath)
        } catch (error: Exception) {
            showStatus("No se pudo copiar el archivo: ${error.message}")
        }
    }

    private fun copySelectedFile(uri: Uri): File {
        var name = "map_${System.currentTimeMillis()}.pak"
        val cursor: Cursor? = contentResolver.query(uri, null, null, null, null)
        cursor?.use {
            if (it.moveToFirst()) {
                val index = it.getColumnIndex(OpenableColumns.DISPLAY_NAME)
                if (index >= 0) name = it.getString(index) ?: name
            }
        }
        name = name.substringAfterLast('/').substringAfterLast('\\')
            .replace(Regex("[^A-Za-z0-9._-]"), "_")
        val folder = File(cacheDir, "imported_maps").apply { mkdirs() }
        val output = File(folder, name)
        contentResolver.openInputStream(uri).use { input ->
            requireNotNull(input) { "Android no pudo leer el documento seleccionado." }
            output.outputStream().use { target -> input.copyTo(target) }
        }
        return output
    }

    private fun showStatus(message: String) {
        runOnUiThread { if (::status.isInitialized) status.text = message }
    }

    override fun onResume() {
        super.onResume()
        if (::glView.isInitialized) glView.onResume()
    }

    override fun onPause() {
        if (::glView.isInitialized) glView.onPause()
        super.onPause()
    }

    private fun dp(value: Int) =
        (value * resources.displayMetrics.density).toInt()

    companion object {
        private const val REQUEST_OPEN_MAP = 4102
    }
}

private class MapGLSurfaceView(
    activity: Activity,
    private val python: PyObject,
    private val report: (String) -> Unit
) : GLSurfaceView(activity) {
    private var previousX = 0f
    private var previousY = 0f
    private var previousPinch = 0f

    init {
        setEGLContextClientVersion(3)
        preserveEGLContextOnPause = true
        setRenderer(object : GLSurfaceView.Renderer {
            override fun onSurfaceCreated(
                gl: javax.microedition.khronos.opengles.GL10?,
                config: javax.microedition.khronos.egl.EGLConfig?
            ) {
                try {
                    report(python.callAttr("surface_created").toString())
                } catch (error: Exception) {
                    report("Error al iniciar OpenGL ES 3.0: ${error.message}")
                }
            }

            override fun onSurfaceChanged(
                gl: javax.microedition.khronos.opengles.GL10?,
                width: Int, height: Int
            ) {
                try { python.callAttr("surface_changed", width, height) }
                catch (error: Exception) {
                    report("Error al cambiar el visor: ${error.message}")
                }
            }

            override fun onDrawFrame(gl: javax.microedition.khronos.opengles.GL10?) {
                try { python.callAttr("draw_frame") }
                catch (error: Exception) {
                    report("Error de renderizado: ${error.message}")
                }
            }
        })
        renderMode = RENDERMODE_CONTINUOUSLY
    }

    fun openMap(path: String) {
        queueEvent {
            try { report(python.callAttr("open_map", path).toString()) }
            catch (error: Exception) {
                report("No se pudo abrir el mapa: ${error.message}")
            }
        }
    }

    fun resetCamera() = queuePython("reset_camera")
    fun toggleGrid() = queuePython("toggle_grid")
    fun toggleCollision() = queuePython("toggle_collision")

    private fun queuePython(method: String) {
        queueEvent {
            try {
                val result = python.callAttr(method)
                if (method == "toggle_grid")
                    report("Cuadrícula: ${if (result.toString().equals("True", ignoreCase = true)) "visible" else "oculta"}")
                if (method == "toggle_collision")
                    report("Colisiones: ${if (result.toBoolean()) "visibles" else "ocultas"}")
            } catch (error: Exception) {
                report("Acción no disponible: ${error.message}")
            }
        }
    }

    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                previousX = event.x
                previousY = event.y
                return true
            }
            MotionEvent.ACTION_POINTER_DOWN -> {
                previousPinch = pointerDistance(event)
                previousX = pointerCenterX(event)
                previousY = pointerCenterY(event)
                return true
            }
            MotionEvent.ACTION_MOVE -> {
                if (event.pointerCount >= 2) {
                    val pinch = pointerDistance(event)
                    val delta = pinch - previousPinch
                    val centerX = pointerCenterX(event)
                    val centerY = pointerCenterY(event)
                    val panX = centerX - previousX
                    val panY = centerY - previousY
                    queueEvent {
                        python.callAttr("pinch_zoom", delta.toDouble())
                        python.callAttr("pan_touch", panX.toDouble(), panY.toDouble())
                    }
                    previousPinch = pinch
                    previousX = centerX
                    previousY = centerY
                } else {
                    val dx = event.x - previousX
                    val dy = event.y - previousY
                    queueEvent { python.callAttr("orbit_touch", dx.toDouble(), dy.toDouble()) }
                    previousX = event.x
                    previousY = event.y
                }
                return true
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL,
            MotionEvent.ACTION_POINTER_UP -> {
                previousPinch = 0f
                return true
            }
        }
        return true
    }

    private fun pointerDistance(event: MotionEvent): Float {
        if (event.pointerCount < 2) return 0f
        val dx = event.getX(0) - event.getX(1)
        val dy = event.getY(0) - event.getY(1)
        return kotlin.math.sqrt(dx * dx + dy * dy)
    }

    private fun pointerCenterX(event: MotionEvent) =
        if (event.pointerCount < 2) event.x else (event.getX(0) + event.getX(1)) * 0.5f

    private fun pointerCenterY(event: MotionEvent) =
        if (event.pointerCount < 2) event.y else (event.getY(0) + event.getY(1)) * 0.5f
}

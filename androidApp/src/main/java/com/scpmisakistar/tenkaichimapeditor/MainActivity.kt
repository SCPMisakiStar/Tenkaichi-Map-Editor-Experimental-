package com.scpmisakistar.tenkaichimapeditor

import android.app.Activity
import android.app.AlertDialog
import android.content.Intent
import android.content.ClipData
import android.content.ClipboardManager
import android.database.Cursor
import android.net.Uri
import android.os.Bundle
import android.provider.OpenableColumns
import android.view.Gravity
import android.view.MotionEvent
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.EditText
import android.text.InputType
import android.widget.FrameLayout
import android.view.WindowManager
import android.opengl.GLSurfaceView
import com.chaquo.python.PyObject
import com.chaquo.python.Python
import com.chaquo.python.android.AndroidPlatform
import java.io.File
import java.io.PrintWriter
import java.io.StringWriter
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class MainActivity : Activity() {
    private lateinit var glView: MapGLSurfaceView
    private lateinit var status: TextView
    private lateinit var python: PyObject

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        requestedOrientation = android.content.pm.ActivityInfo.SCREEN_ORIENTATION_LANDSCAPE
        window.setFlags(
            WindowManager.LayoutParams.FLAG_FULLSCREEN,
            WindowManager.LayoutParams.FLAG_FULLSCREEN
        )
        enterImmersiveMode()
        installCrashLogger()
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
        val root = FrameLayout(this).apply {
            setBackgroundColor(0xFF101318.toInt())
        }

        glView = MapGLSurfaceView(this, python) { showStatus(it) }
        root.addView(glView, FrameLayout.LayoutParams(
            FrameLayout.LayoutParams.MATCH_PARENT,
            FrameLayout.LayoutParams.MATCH_PARENT
        ))

        val menuButton = Button(this).apply {
            text = "☰"
            textSize = 25f
            isAllCaps = false
            minWidth = dp(52)
            minHeight = dp(48)
            setPadding(dp(8), 0, dp(8), 0)
            setTextColor(0xFFFFFFFF.toInt())
            setBackgroundColor(0xDD202833.toInt())
            contentDescription = "Abrir menú de interacción"
            setOnClickListener { showInteractionMenu() }
        }
        val menuParams = FrameLayout.LayoutParams(dp(56), dp(52), Gravity.TOP or Gravity.START)
        menuParams.setMargins(dp(12), dp(12), 0, 0)
        root.addView(menuButton, menuParams)

        status = TextView(this).apply {
            text = "Abre un mapa para comenzar"
            textSize = 12f
            setTextColor(0xFFF1F2F4.toInt())
            setPadding(dp(10), dp(7), dp(10), dp(7))
            setBackgroundColor(0xAA101318.toInt())
            maxLines = 2
        }
        val statusParams = FrameLayout.LayoutParams(
            FrameLayout.LayoutParams.WRAP_CONTENT,
            FrameLayout.LayoutParams.WRAP_CONTENT,
            Gravity.BOTTOM or Gravity.START
        )
        statusParams.setMargins(dp(12), 0, dp(12), dp(12))
        root.addView(status, statusParams)
        setContentView(root)
    }

    private fun showInteractionMenu() {
        val actions = arrayOf(
            "Abrir mapa…",
            "Exportar mapa…",
            "Centrar cámara",
            "Enfocar parte seleccionada",
            "Mover parte…",
            "Rotar parte…",
            "Escalar parte…",
            "Aislar parte seleccionada",
            "Mostrar todas las partes",
            "Ocultar / mostrar parte",
            "Parte anterior",
            "Parte siguiente",
            "Textura anterior",
            "Textura siguiente",
            "Mostrar / ocultar cuadrícula",
            "Mostrar / ocultar colisión",
            "Mostrar / ocultar texturas",
            "Mostrar / ocultar colores",
            "Cambiar proyección",
            "Alternar culling",
            "Registro de diagnóstico"
        )
        AlertDialog.Builder(this)
            .setTitle("Interacción · Herramientas del mapa")
            .setItems(actions) { _, which ->
                when (which) {
                    0 -> chooseMap()
                    1 -> exportMap()
                    2 -> glView.resetCamera()
                    3 -> glView.focusSelected()
                    4 -> showTransformDialog("move")
                    5 -> showTransformDialog("rotate")
                    6 -> showTransformDialog("scale")
                    7 -> glView.isolateSelected()
                    8 -> glView.showAllParts()
                    9 -> glView.toggleSelectedVisibility()
                    10 -> glView.selectPart(-1)
                    11 -> glView.selectPart(1)
                    12 -> glView.changeTexture(-1)
                    13 -> glView.changeTexture(1)
                    14 -> glView.toggleGrid()
                    15 -> glView.toggleCollision()
                    16 -> glView.toggleTextures()
                    17 -> glView.toggleVertexColors()
                    18 -> glView.toggleProjection()
                    19 -> glView.toggleCulling()
                    20 -> showCrashLog()
                }
            }
            .setNegativeButton("Cerrar", null)
            .show()
    }

    private fun showTransformDialog(mode: String) {
        val title = when (mode) {
            "move" -> "Mover parte · unidades del mapa"
            "rotate" -> "Rotar parte · grados"
            else -> "Escalar parte · factor por eje"
        }
        val fields = listOf("X", "Y", "Z").map { axis ->
            EditText(this).apply {
                hint = axis
                isSingleLine = true
                inputType = InputType.TYPE_CLASS_NUMBER or
                    InputType.TYPE_NUMBER_FLAG_DECIMAL or
                    InputType.TYPE_NUMBER_FLAG_SIGNED
                setText(if (mode == "scale") "1" else "0")
                textSize = 16f
                setEms(4)
            }
        }
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
            setPadding(dp(16), dp(12), dp(16), dp(4))
            fields.forEach { field ->
                addView(field, LinearLayout.LayoutParams(0, dp(52), 1f).apply {
                    setMargins(dp(4), 0, dp(4), 0)
                })
            }
        }
        AlertDialog.Builder(this)
            .setTitle(title)
            .setView(row)
            .setPositiveButton("Aplicar") { _, _ ->
                try {
                    val values = fields.map { it.text.toString().toFloat() }
                    glView.transformSelected(mode, values[0], values[1], values[2])
                } catch (error: Exception) {
                    showStatus("Valores no válidos: ${error.message}")
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }
    private fun enterImmersiveMode() {
        @Suppress("DEPRECATION")
        window.decorView.systemUiVisibility = (
            android.view.View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                or android.view.View.SYSTEM_UI_FLAG_FULLSCREEN
                or android.view.View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                or android.view.View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                or android.view.View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                or android.view.View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            )
    }

    private fun actionButton(label: String, action: () -> Unit) =
        Button(this).apply {
            text = label
            textSize = 10f
            isAllCaps = false
            minWidth = 0
            setPadding(dp(5), 0, dp(5), 0)
            setOnClickListener { action() }
        }

    private fun chooseMap() {
        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "*/*"
        }
        startActivityForResult(intent, REQUEST_OPEN_MAP)
    }

    private fun exportMap() {
        val intent = Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "application/octet-stream"
            putExtra(Intent.EXTRA_TITLE, "mapa_editado.pak")
        }
        startActivityForResult(intent, REQUEST_EXPORT_MAP)
    }

    @Deprecated("Kept compatible with the minimum Android API level")
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        if (resultCode != RESULT_OK) return
        val uri = data?.data ?: return
        when (requestCode) {
            REQUEST_OPEN_MAP -> try {
                val selected = copySelectedFile(uri)
                showStatus("Abriendo ${selected.name}…")
                glView.openMap(selected.absolutePath)
            } catch (error: Exception) {
                showStatus("No se pudo copiar el archivo: ${error.message}")
            }
            REQUEST_CRASH_LOG -> {
                val crashFile = File(filesDir, "diagnostics/last-crash.txt")
                try {
                    contentResolver.openOutputStream(uri, "wt").use { output ->
                        requireNotNull(output) { "Android no pudo crear el archivo." }
                        output.write((if (crashFile.isFile) crashFile.readText() else "Sin informe de fallos.").toByteArray(Charsets.UTF_8))
                    }
                    showStatus("Registro guardado correctamente.")
                } catch (error: Exception) {
                    showStatus("No se pudo guardar el registro: ${error.message}")
                }
            }
            REQUEST_EXPORT_MAP -> {
                val temp = File(cacheDir, "mapa_editado.pak")
                glView.exportMap(temp.absolutePath) { result ->
                    if (result.startsWith("ERROR:")) {
                        showStatus(result.removePrefix("ERROR:"))
                    } else try {
                        contentResolver.openOutputStream(uri, "wt").use { output ->
                            requireNotNull(output) { "Android no pudo crear el archivo." }
                            temp.inputStream().use { input -> input.copyTo(output) }
                        }
                        showStatus("Exportación completada.")
                    } catch (error: Exception) {
                        showStatus("No se pudo guardar el mapa: ${error.message}")
                    }
                }
            }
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


    private fun installCrashLogger() {
        val crashFile = File(filesDir, "diagnostics/last-crash.txt")
        val previousCrash = crashFile.takeIf { it.isFile }?.readText()
        Thread.setDefaultUncaughtExceptionHandler { thread, error ->
            try {
                crashFile.parentFile?.mkdirs()
                val writer = StringWriter()
                error.printStackTrace(PrintWriter(writer))
                val stamp = SimpleDateFormat("yyyy-MM-dd HH:mm:ss.SSS Z", Locale.US).format(Date())
                crashFile.writeText("Tenkaichi Map Editor crash report\nTime: $stamp\nThread: ${thread.name}\n\n$writer")
            } catch (_: Exception) {
                // Keep Android's crash handling intact if writing the report fails.
            }
            android.os.Process.killProcess(android.os.Process.myPid())
            kotlin.system.exitProcess(10)
        }
        if (!previousCrash.isNullOrBlank()) {
            window.decorView.post {
                AlertDialog.Builder(this)
                    .setTitle("Se detectó un cierre inesperado")
                    .setMessage("Hay un registro del último fallo. Puedes abrirlo desde Registro.")
                    .setPositiveButton("Ver registro") { _, _ -> showCrashLog() }
                    .setNegativeButton("Ahora no", null)
                    .setNeutralButton("Borrar registro") { _, _ -> crashFile.delete() }
                    .show()
            }
        }
    }

    private fun showCrashLog() {
        val crashFile = File(filesDir, "diagnostics/last-crash.txt")
        val content = if (crashFile.isFile) crashFile.readText()
            else "Todavía no hay cierres inesperados registrados."
        AlertDialog.Builder(this)
            .setTitle("Registro de diagnóstico")
            .setMessage(content.take(12000))
            .setPositiveButton("Cerrar", null)
            .setNeutralButton("Acciones") { _, _ -> showCrashLogActions(content, crashFile) }
            .show()
    }


    private fun showCrashLogActions(content: String, crashFile: File) {
        AlertDialog.Builder(this)
            .setTitle("Acciones del registro")
            .setItems(arrayOf("Copiar", "Compartir", "Guardar como…", "Borrar registro")) { _, which ->
                when (which) {
                    0 -> {
                        val clipboard = getSystemService(CLIPBOARD_SERVICE) as ClipboardManager
                        clipboard.setPrimaryClip(ClipData.newPlainText("Crash report", content))
                        showStatus("Registro copiado al portapapeles.")
                    }
                    1 -> {
                        val send = Intent(Intent.ACTION_SEND).apply {
                            type = "text/plain"
                            putExtra(Intent.EXTRA_SUBJECT, "Tenkaichi Map Editor crash report")
                            putExtra(Intent.EXTRA_TEXT, content)
                        }
                        startActivity(Intent.createChooser(send, "Compartir registro"))
                    }
                    2 -> {
                        val save = Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
                            addCategory(Intent.CATEGORY_OPENABLE)
                            type = "text/plain"
                            putExtra(Intent.EXTRA_TITLE, "tenkaichi-crash-report.txt")
                        }
                        startActivityForResult(save, REQUEST_CRASH_LOG)
                    }
                    3 -> {
                        crashFile.delete()
                        showStatus("Registro eliminado.")
                    }
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showStatus(message: String) {
        runOnUiThread { if (::status.isInitialized) status.text = message }
    }

    override fun onResume() {
        super.onResume()
        enterImmersiveMode()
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
        private const val REQUEST_EXPORT_MAP = 4103
        private const val REQUEST_CRASH_LOG = 4104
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
    private var downX = 0f
    private var downY = 0f
    private var moved = false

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
    fun toggleTextures() = queuePython("toggle_textures")
    fun toggleVertexColors() = queuePython("toggle_vertex_colors")
    fun toggleProjection() = queuePython("toggle_projection")
    fun toggleCulling() = queuePython("toggle_culling")
    fun focusSelected() = queuePython("focus_selected")
    fun isolateSelected() = queuePython("isolate_selected")
    fun showAllParts() = queuePython("show_all_parts")

    fun transformSelected(mode: String, x: Float, y: Float, z: Float) {
        queueEvent {
            try {
                report(python.callAttr("transform_selected", mode, x, y, z).toString())
            } catch (error: Exception) {
                report("No se pudo transformar la parte: ${error.message}")
            }
        }
    }
    fun toggleSelectedVisibility() = queuePython("toggle_selected_visibility")

    fun selectPart(delta: Int) {
        queueEvent {
            try { report(python.callAttr("select_part", delta).toString()) }
            catch (error: Exception) { report("Selección: ${error.message}") }
        }
    }

    fun changeTexture(delta: Int) {
        queueEvent {
            try { report(python.callAttr("change_texture", delta).toString()) }
            catch (error: Exception) { report("Textura: ${error.message}") }
        }
    }

    fun exportMap(path: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                python.callAttr("export_map", path).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    private fun queuePython(method: String) {
        queueEvent {
            try {
                val result = python.callAttr(method)
                if (method == "toggle_grid")
                    report("Cuadrícula: ${if (result.toString().equals("True", ignoreCase = true)) "visible" else "oculta"}")
                if (method == "toggle_collision")
                    report("Colisiones: ${if (result.toBoolean()) "visibles" else "ocultas"}")
                if (method == "toggle_textures")
                    report("Texturas: ${if (result.toBoolean()) "visibles" else "ocultas"}")
                if (method == "toggle_vertex_colors")
                    report("Colores de vértice: ${if (result.toBoolean()) "activos" else "desactivados"}")
                if (method == "toggle_projection")
                    report("Proyección: $result")
                if (method == "toggle_culling")
                    report("Back-face culling: ${if (result.toBoolean()) "activo" else "inactivo"}")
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
                downX = event.x
                downY = event.y
                moved = false
                return true
            }
            MotionEvent.ACTION_POINTER_DOWN -> {
                moved = true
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
                    if (kotlin.math.hypot((event.x - downX).toDouble(),
                            (event.y - downY).toDouble()) > 12.0) moved = true
                    if (moved) queueEvent { python.callAttr("orbit_touch", dx.toDouble(), dy.toDouble()) }
                    previousX = event.x
                    previousY = event.y
                }
                return true
            }
            MotionEvent.ACTION_UP -> {
                if (!moved && event.pointerCount == 1) {
                    val x = event.x
                    val y = event.y
                    queueEvent {
                        try { report(python.callAttr("select_at", x.toDouble(), y.toDouble()).toString()) }
                        catch (error: Exception) { report("Selección: ${error.message}") }
                    }
                }
                previousPinch = 0f
                return true
            }
            MotionEvent.ACTION_CANCEL, MotionEvent.ACTION_POINTER_UP -> {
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

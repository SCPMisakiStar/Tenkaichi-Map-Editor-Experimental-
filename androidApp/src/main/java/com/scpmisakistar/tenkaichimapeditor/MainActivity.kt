package com.scpmisakistar.tenkaichimapeditor

import android.app.Activity
import android.content.Context
import android.graphics.BitmapFactory
import android.util.Base64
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
import android.view.View
import android.widget.ScrollView
import android.widget.Button
import android.widget.CheckBox
import android.widget.Spinner
import android.widget.ArrayAdapter
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.ImageView
import android.widget.SeekBar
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
    private lateinit var rootLayout: FrameLayout
    private lateinit var drawerPanel: LinearLayout
    private lateinit var selectButton: Button
    private lateinit var deselectButton: Button
    private lateinit var cameraLockButton: Button
    private var cameraLocked = false
    private var drawerOpen = false
    private var lastDeselectButtonTap = 0L
    private var paintModeActive = false
    private val diagnosticLock = Any()
    private var pendingDiagnosticExport: String? = null
    private var vertexEditorActive = false
    private var pendingNewTextureWidth = 256
    private var pendingNewTextureHeight = 256
    private var pendingNewTextureColors = 256
    private var pendingTextureIndex = -1
    private var pendingObjectIndex = -1
    private var pendingObjectTextureIndex = -1
    private var pendingSpecialEntry = -1
    private var pendingSpecialTexture = -1

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        requestedOrientation = android.content.pm.ActivityInfo.SCREEN_ORIENTATION_LANDSCAPE
        window.setFlags(
            WindowManager.LayoutParams.FLAG_FULLSCREEN,
            WindowManager.LayoutParams.FLAG_FULLSCREEN
        )
        enterImmersiveMode()
        installCrashLogger()
        writeDiagnostic("INFO", "DEVICE", "Inicio de aplicación · ${android.os.Build.MANUFACTURER} ${android.os.Build.MODEL} · Android ${android.os.Build.VERSION.RELEASE} (SDK ${android.os.Build.VERSION.SDK_INT})")
        preparePython()
        buildInterface()
    }

    private fun preparePython() {
        if (!Python.isStarted()) Python.start(AndroidPlatform(this))
        python = Python.getInstance().getModule("app.android_bridge")
        val resourceRoot = File(filesDir, "editor_resources")
        val dataRoot = File(filesDir, "editor_data")
        copyAssets("", File(resourceRoot, "assets"))
        val diagnosticRoot = File(filesDir, "diagnostics")
        diagnosticRoot.mkdirs()
        python.callAttr("configure", dataRoot.absolutePath, resourceRoot.absolutePath, diagnosticRoot.absolutePath)
        writeDiagnostic("INFO", "PYTHON", "Bridge Chaquopy configurado")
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
        rootLayout = FrameLayout(this).apply { setBackgroundColor(0xFF101318.toInt()) }
        glView = MapGLSurfaceView(
            this, python, { showStatus(it) },
            { level, category, message -> writeDiagnostic(level, category, message) }
        ) { resetSelectionButtons() }
        rootLayout.addView(glView, FrameLayout.LayoutParams(FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT))
        val menuButton = actionButton("☰") { toggleDrawer() }.apply { textSize = 22f; setTextColor(0xFFFFFFFF.toInt()); setBackgroundColor(0xDD202833.toInt()); minWidth = 0; minHeight = 0; setPadding(0, 0, 0, 0); elevation = dp(13).toFloat() }
        val menuParams = FrameLayout.LayoutParams(dp(46), dp(44), Gravity.TOP or Gravity.START).apply { setMargins(dp(12), dp(12), 0, 0) }
        rootLayout.addView(menuButton, menuParams)
        selectButton = actionButton("Seleccionar") { activateTouchMode("select") }
        deselectButton = actionButton("Deseleccionar") { activateDeselectMode() }
        cameraLockButton = actionButton("Bloquear cámara") { toggleCameraLock() }
        val touchControls = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(4), dp(4), dp(4), dp(4))
            setBackgroundColor(0xCC202833.toInt())
            addView(selectButton, LinearLayout.LayoutParams(dp(132), dp(38)).apply { bottomMargin = dp(4) })
            addView(deselectButton, LinearLayout.LayoutParams(dp(132), dp(38)).apply { bottomMargin = dp(4) })
            addView(cameraLockButton, LinearLayout.LayoutParams(dp(138), dp(38)))
        }
        val touchParams = FrameLayout.LayoutParams(FrameLayout.LayoutParams.WRAP_CONTENT, FrameLayout.LayoutParams.WRAP_CONTENT, Gravity.TOP or Gravity.END).apply { setMargins(0, dp(12), dp(12), 0) }
        rootLayout.addView(touchControls, touchParams)
        status = TextView(this).apply { text = "Abre un mapa para comenzar"; textSize = 12f; setTextColor(0xFFF1F2F4.toInt()); setPadding(dp(10), dp(7), dp(10), dp(7)); setBackgroundColor(0xAA101318.toInt()); maxLines = 2 }
        val statusParams = FrameLayout.LayoutParams(FrameLayout.LayoutParams.WRAP_CONTENT, FrameLayout.LayoutParams.WRAP_CONTENT, Gravity.BOTTOM or Gravity.START).apply { setMargins(dp(12), 0, dp(12), dp(12)) }
        rootLayout.addView(status, statusParams)
        drawerPanel = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setPadding(dp(12), dp(72), dp(12), dp(12)); setBackgroundColor(0xF21A2029.toInt()); elevation = dp(12).toFloat() }
        val scroll = ScrollView(this).apply { isFillViewport = true }
        val content = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        scroll.addView(content)
        drawerPanel.addView(scroll, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.MATCH_PARENT))
        addDrawerCategory(content, "ARCHIVO") {
            addDrawerAction(this, "Abrir mapa…") { chooseMap() }
            addDrawerAction(this, "Exportar mapa…") { exportMap() }
        }
        addDrawerCategory(content, "CÁMARA Y SELECCIÓN") {
            addDrawerAction(this, "Centrar cámara") { glView.resetCamera() }
            addDrawerAction(this, "Enfocar selección") { glView.focusSelected() }
            addDrawerAction(this, "Quitar selección") { glView.clearSelection() }
        }
        addDrawerCategory(content, "TRANSFORMACIÓN") {
            addDrawerAction(this, "Mover") { activateTransform("move") }
            addDrawerAction(this, "Girar") { activateTransform("rotate") }
            addDrawerAction(this, "Tamaño") { activateTransform("scale") }
            addDrawerAction(this, "Terminar edición") { activateTransform("none") }
        }
        addDrawerCategory(content, "EDICIÓN DE PARTES") {
            addDrawerAction(this, "Seleccionar parte anterior") { glView.selectPart(-1) }
            addDrawerAction(this, "Seleccionar parte siguiente") { glView.selectPart(1) }
            addDrawerAction(this, "Seleccionar todas las partes") { glView.selectAllParts() }
            addDrawerAction(this, "Invertir selección") { glView.invertPartSelection() }
            addDrawerAction(this, "Alinear") { showAlignDialog() }
            addDrawerAction(this, "Duplicar") { glView.duplicateSelected() }
            addDrawerAction(this, "Reducir geometría seleccionada…") { glView.showVisualReductionDialog() }
            addDrawerAction(this, "Importar OBJ como geometría visual…") { chooseVisualObj() }
            addDrawerAction(this, "Centrar selección") { glView.centerSelected() }
            addDrawerAction(this, "Apoyar en suelo") { glView.groundSelected() }
            addDrawerAction(this, "Ajustar a cuadrícula") { showGridSnapDialog() }
            addDrawerAction(this, "Distribuir") { showDistributeDialog() }
            addDrawerAction(this, "Reflejar") { showReflectDialog() }
            addDrawerAction(this, "Editar vértice") { showVertexDialog() }
            addDrawerAction(this, "Solo selección") { glView.isolateSelected() }
            addDrawerAction(this, "Mostrar todo") { glView.showAllParts() }
            addDrawerAction(this, "Ocultar / mostrar") { glView.toggleSelectedVisibility() }
        }
        addDrawerCategory(content, "EDICIÓN DE VÉRTICES") {
            addDrawerAction(this, "Activar / desactivar editor") { toggleVertexEditor() }
            addDrawerAction(this, "Seleccionar por toque") { glView.setVertexEditMode("vertex-edit") }
            addDrawerAction(this, "Seleccionar por recuadro") { glView.setVertexEditMode("vertex-box") }
            addDrawerAction(this, "Seleccionar todos los vértices") { glView.vertexEditorAction("vertex_editor_select_all", false) }
            addDrawerAction(this, "Deseleccionar vértices") { glView.vertexEditorAction("vertex_editor_select_all", true) }
            addDrawerAction(this, "Imán de vértices: activar / desactivar") { glView.toggleVertexEditorSnap() }
            addDrawerAction(this, "Mover vértices…") { showVertexEditorTransformDialog("move") }
            addDrawerAction(this, "Rotar vértices…") { showVertexEditorTransformDialog("rotate") }
            addDrawerAction(this, "Escalar vértices…") { showVertexEditorTransformDialog("scale") }
            addDrawerAction(this, "Aplicar transformación") { glView.vertexEditorAction("vertex_editor_apply") }
            addDrawerAction(this, "Eliminar vértices seleccionados") {
                AlertDialog.Builder(this@MainActivity)
                    .setTitle("Eliminar vértices")
                    .setMessage("Se eliminarán los vértices seleccionados y se reconstruirá la geometría. ¿Continuar?")
                    .setPositiveButton("Eliminar") { _, _ -> glView.vertexEditorAction("vertex_editor_apply", true) }
                    .setNegativeButton("Cancelar", null)
                    .show()
            }
            addDrawerAction(this, "Cancelar previsualización") { glView.vertexEditorAction("vertex_editor_cancel") }
        }
        addDrawerCategory(content, "COLISIONES") {
            addDrawerAction(this, "Mostrar / ocultar colisión") { glView.toggleCollision() }
            addDrawerAction(this, "Modo de edición de colisiones") { glView.toggleCollisionEdit() }
            addDrawerAction(this, "Añadir forma") { glView.showCollisionBrushPresets() }
            addDrawerAction(this, "Ajustes de horneado") { glView.showCollisionBakeSettingsDialog() }
            addDrawerAction(this, "Editar colisión de destructible") { glView.showDestructibleCollisionTarget() }
            addDrawerAction(this, "Eliminar colisión del destructible") { glView.clearDestructibleCollision() }
            addDrawerAction(this, "Convertir selección en colisión") { glView.captureSelectedCollision() }
            addDrawerAction(this, "Importar OBJ como colisión…") { chooseCollisionObj() }
            addDrawerAction(this, "Reducir malla seleccionada") { glView.showCollisionReductionDialog() }
            addDrawerAction(this, "Iniciar recorte cilíndrico") { glView.startCollisionClip() }
            addDrawerAction(this, "Cortar y generar recorte") {
                AlertDialog.Builder(this@MainActivity)
                    .setTitle("Generar recorte cilíndrico")
                    .setMessage("Se recortará la geometría visual seleccionada usando el cilindro activo y se añadirá como una malla de colisión. ¿Continuar?")
                    .setPositiveButton("Generar") { _, _ -> glView.finishCollisionClip() }
                    .setNegativeButton("Cancelar", null)
                    .show()
            }
            addDrawerAction(this, "Editar vértices de colisión") { glView.showCollisionVertexEditor() }
            addDrawerAction(this, "Visibilidad de piezas") { glView.showCollisionVisibilityDialog() }
            addDrawerAction(this, "Renombrar pieza") { glView.showCollisionRenameDialog() }
            addDrawerAction(this, "Deshacer cambio de colisión") { glView.undoCollisionEdit() }
            addDrawerAction(this, "Cancelar cambios de colisión") { glView.cancelCollisionEdit() }
            addDrawerAction(this, "Seleccionar pieza") { glView.showCollisionBrushList() }
            addDrawerAction(this, "Seleccionar todas las piezas") { glView.selectAllCollisionBrushes() }
            addDrawerAction(this, "Invertir selección de piezas") { glView.invertCollisionBrushSelection() }
            addDrawerAction(this, "Mover / girar / escalar pieza") { glView.showCollisionTransform() }
            addDrawerAction(this, "Cambiar superficie") { glView.showCollisionSurface() }
            addDrawerAction(this, "Duplicar pieza") { glView.duplicateCollisionBrush() }
            addDrawerAction(this, "Aplicar colisiones") {
                AlertDialog.Builder(this@MainActivity)
                    .setTitle("Aplicar colisiones")
                    .setMessage("Se regenerará la colisión SP2 del mapa con las piezas visibles y los valores predeterminados del editor de PC. ¿Continuar?")
                    .setPositiveButton("Aplicar") { _, _ -> glView.applyCollisionBrushes() }
                    .setNegativeButton("Cancelar", null)
                    .show()
            }
            addDrawerAction(this, "Eliminar pieza") { glView.deleteCollisionBrush() }
            addDrawerAction(this, "Borrar colisión del mapa") {
                AlertDialog.Builder(this@MainActivity)
                    .setTitle("Borrar colisión")
                    .setMessage("Se quitará todo el suelo de colisión del mapa. ¿Continuar?")
                    .setPositiveButton("Borrar") { _, _ -> glView.clearCollision() }
                    .setNegativeButton("Cancelar", null)
                    .show()
            }
        }
        addDrawerCategory(content, "ZONAS (EXCLUSIVO TTT)") {
            addDrawerAction(this, "Abrir editor de zonas… · Exclusivo TTT") { showZonesEditor() }
        }
        addDrawerCategory(content, "AGUA / LAVA (EXCLUSIVO BT3)") {
            addDrawerAction(this, "Seleccionar capa tocando el visor") { glView.setWaterSelectMode(false) }
            addDrawerAction(this, "Añadir/quitar capas de la selección") { glView.setWaterSelectMode(true) }
            addDrawerAction(this, "Seleccionar todas las capas") {
                glView.waterSetSelection("all") { result -> showStatus(if (result.startsWith("ERROR:")) result else "Todas las capas de Agua/Lava seleccionadas.") }
            }
            addDrawerAction(this, "Invertir selección de capas") {
                glView.waterSetSelection("invert") { result -> showStatus(if (result.startsWith("ERROR:")) result else "Selección de capas invertida.") }
            }
            addDrawerAction(this, "Deseleccionar todas las capas") {
                glView.waterSetSelection("clear") { result -> showStatus(if (result.startsWith("ERROR:")) result else "Selección de Agua/Lava vaciada.") }
            }
            addDrawerAction(this, "Deshacer último cambio de Agua/Lava") {
                glView.waterUndoTransform { result -> showStatus(result) }
            }
            addDrawerAction(this, "Editor de capas de agua y lava… · Exclusivo BT3") { showWaterEditor() }
        }
        addDrawerCategory(content, "PINTURA DE VÉRTICES") {
            addDrawerAction(this, "Configurar pincel") { showPaintBrushDialog() }
            addDrawerAction(this, "Activar / terminar pincel táctil") { togglePaintMode() }
            addDrawerAction(this, "Aplicar color RGBA a la selección") { showVertexRgbaDialog() }
            addDrawerAction(this, "Restaurar tono base") { glView.resetSelectedVertexColor() }
        }
        addDrawerCategory(content, "ILUMINACIÓN") {
            addDrawerAction(this, "Activar modo de iluminación") { glView.lightingEnter() }
            addDrawerAction(this, "Añadir luz") { showLightingAddDialog() }
            addDrawerAction(this, "Administrar luces") { glView.showLightingLightList() }
            addDrawerAction(this, "Ambiente y opciones") { showLightingAmbientDialog() }
            addDrawerAction(this, "Ambientes predefinidos") { showLightingPresetDialog() }
            addDrawerAction(this, "Partes excluidas del horneado") { showLightingExcludedParts() }
            addDrawerAction(this, "Incluir / excluir cielo") { glView.lightingToggleSky() }
            addDrawerAction(this, "Hornear iluminación") {
                AlertDialog.Builder(this@MainActivity)
                    .setTitle("Hornear iluminación")
                    .setMessage("Se calcularán sombras, oclusión ambiental y rebote de color con el motor original. El resultado se escribirá en los vértices del mapa. Este cálculo puede tardar según el tamaño del escenario. ¿Continuar?")
                    .setPositiveButton("Hornear") { _, _ -> glView.lightingBake() }
                    .setNegativeButton("Cancelar", null)
                    .show()
            }
            addDrawerAction(this, "Cancelar vista previa") { glView.lightingCancel() }
        }
        addDrawerCategory(content, "EDITOR UV") {
            addDrawerAction(this, "Estado de UV de la parte") { glView.uvEditorStatus() }
            addDrawerAction(this, "Abrir lienzo UV táctil") { showUVCanvas() }
            addDrawerAction(this, "Mover UV por píxeles…") { showUVTransformDialog("move") }
            addDrawerAction(this, "Escalar UV…") { showUVTransformDialog("scale") }
            addDrawerAction(this, "Rotar UV…") { showUVTransformDialog("rotate") }
            addDrawerAction(this, "Espejo horizontal (U)") { glView.transformSelectedUV("mirror_u", 0f, 0f) }
            addDrawerAction(this, "Espejo vertical (V)") { glView.transformSelectedUV("mirror_v", 0f, 0f) }
            addDrawerAction(this, "Ajustar UV a píxel") { glView.transformSelectedUV("snap", 0f, 0f) }
        }
        addDrawerCategory(content, "TEXTURAS Y MATERIALES") {
            addDrawerAction(this, "Biblioteca / asignar textura…") { showTextureLibrary() }
            addDrawerAction(this, "Presets de cielo…") { showSkyPresets() }
            addDrawerAction(this, "Deshacer último cambio de textura") { glView.undoTextureEdit() }
            addDrawerAction(this, "Exportar todas las texturas (ZIP)…") { exportTextureArchive() }
            addDrawerAction(this, "Texturas de objetos animados…") { showObjectTextureLibrary() }
            addDrawerAction(this, "Texturas especiales del mapa…") { showSpecialTextureLibrary() }
            addDrawerAction(this, "Animaciones de texturas… (Exclusivo BT3)") { showTextureAnimations() }
            addDrawerAction(this, "Nueva textura…") { showCreateTextureDialog() }
            addDrawerAction(this, "Editar dimensiones / paleta de textura…") { showEditTextureDialog() }
            addDrawerAction(this, "Eliminar textura activa…") { showDeleteSelectedTextureDialog() }
            addDrawerAction(this, "Eliminar varias texturas…") { showDeleteMultipleTexturesDialog() }
            addDrawerAction(this, "Información de textura seleccionada") { glView.selectedTextureInfo() }
            addDrawerAction(this, "Reemplazar textura seleccionada…") { chooseTextureReplacement() }
            addDrawerAction(this, "Exportar textura seleccionada…") { exportSelectedTexture() }
            addDrawerAction(this, "Seleccionar partes que usan la textura activa") {
                glView.selectedTextureIndex { index ->
                    if (index >= 0) glView.selectPartsUsingTexture(index)
                    else showStatus("Selecciona primero una textura.")
                }
            }
            addDrawerAction(this, "Eliminar texturas no utilizadas") {
                AlertDialog.Builder(this@MainActivity)
                    .setTitle("Purgar texturas no utilizadas")
                    .setMessage("Se eliminarán las texturas sin referencias en partes y subgrupos. Se conservarán las utilizadas y se remapearán sus índices con el compactador original. ¿Continuar?")
                    .setNegativeButton("Cancelar", null)
                    .setPositiveButton("Eliminar") { _, _ ->
                        glView.purgeUnusedTextures { result -> showStatus(result) }
                    }
                    .show()
            }
        }
        addDrawerCategory(content, "VISUALIZACIÓN") {
            addDrawerAction(this, "Parte anterior") { glView.selectPart(-1) }
            addDrawerAction(this, "Parte siguiente") { glView.selectPart(1) }
            addDrawerAction(this, "Textura anterior") { glView.changeTexture(-1) }
            addDrawerAction(this, "Textura siguiente") { glView.changeTexture(1) }
            addDrawerAction(this, "Cuadrícula") { glView.toggleGrid() }
            addDrawerAction(this, "Texturas") { glView.toggleTextures() }
            addDrawerAction(this, "Colores") { glView.toggleVertexColors() }
            addDrawerAction(this, "Perspectiva / ortográfica") { glView.toggleProjection() }
            addDrawerAction(this, "Caras traseras") { glView.toggleCulling() }
        }
        addDrawerCategory(content, "AYUDA Y DIAGNÓSTICO") {
            addDrawerAction(this, "Registro de diagnóstico") { showCrashLog() }
        }
        drawerPanel.translationX = -dp(292).toFloat()
        drawerPanel.visibility = View.GONE
        rootLayout.addView(drawerPanel, FrameLayout.LayoutParams(dp(292), FrameLayout.LayoutParams.MATCH_PARENT, Gravity.START))
        touchControls.bringToFront()
        menuButton.bringToFront()
        setContentView(rootLayout)
    }

    private fun addDrawerCategory(parent: LinearLayout, title: String, buildItems: LinearLayout.() -> Unit) {
        val items = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; visibility = View.GONE }
        items.buildItems()
        lateinit var header: Button
        header = actionButton("▸  $title") {
            val expanded = items.visibility != View.VISIBLE
            items.visibility = if (expanded) View.VISIBLE else View.GONE
            header.text = (if (expanded) "▾  " else "▸  ") + title
        }.apply {
            gravity = Gravity.START or Gravity.CENTER_VERTICAL
            textSize = 12f
            setTextColor(0xFFB9CBE0.toInt())
            setBackgroundColor(0xFF202A36.toInt())
            minHeight = dp(48)
            setPadding(dp(12), 0, dp(8), 0)
        }
        parent.addView(header, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(48)).apply { bottomMargin = dp(5) })
        parent.addView(items, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT))
    }
    private fun addDrawerAction(parent: LinearLayout, title: String, action: () -> Unit) {
        val trackedAction: () -> Unit = {
            writeDiagnostic("INFO", "EDITOR_ACTION", "Pulsado: $title")
            try {
                action()
                writeDiagnostic("INFO", "EDITOR_ACTION", "Acción despachada: $title")
            } catch (error: Exception) {
                val trace = StringWriter()
                error.printStackTrace(PrintWriter(trace))
                writeDiagnostic("ERROR", "EDITOR_ACTION", "Falló '$title': ${error.message}\n$trace")
                showStatus("Error en $title: ${error.message}")
            }
        }
        parent.addView(actionButton(title, trackedAction).apply {
            gravity = Gravity.START or Gravity.CENTER_VERTICAL
            textSize = 13f
            setTextColor(0xFFF1F2F4.toInt())
            setBackgroundColor(0xFF293341.toInt())
            minHeight = dp(46)
            setPadding(dp(20), 0, dp(8), 0)
        }, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(46)).apply { bottomMargin = dp(4) })
    }
    private fun toggleDrawer() { drawerOpen = !drawerOpen; drawerPanel.visibility = View.VISIBLE; drawerPanel.animate().cancel(); drawerPanel.animate().translationX(if (drawerOpen) 0f else -dp(292).toFloat()).setDuration(230).withEndAction { if (!drawerOpen) drawerPanel.visibility = View.GONE }.start() }
    private fun activateTouchMode(mode: String) {
        paintModeActive = false
        glView.setPaintMode(false)
        glView.setTouchMode(mode)
        selectButton.text = if (mode == "select") "Seleccionar · activo" else "Seleccionar"
        deselectButton.text = "Deseleccionar"
        showStatus("Toca una parte para añadirla a la selección.")
    }
    private fun activateDeselectMode() {
        paintModeActive = false
        glView.setPaintMode(false)
        val now = android.os.SystemClock.uptimeMillis()
        if (now - lastDeselectButtonTap < 350L) {
            glView.clearSelection()
            glView.setTouchMode("none")
            resetSelectionButtons()
            lastDeselectButtonTap = 0L
            showStatus("Toda la selección fue eliminada.")
            return
        }
        lastDeselectButtonTap = now
        glView.setTouchMode("deselect")
        deselectButton.text = "Deseleccionar · activo"
        selectButton.text = "Seleccionar"
        showStatus("Toca una parte para quitarla. Doble toque aquí limpia toda la selección.")
    }
    private fun resetSelectionButtons() { runOnUiThread { lastDeselectButtonTap = 0L; if (::selectButton.isInitialized) selectButton.text = "Seleccionar"; if (::deselectButton.isInitialized) deselectButton.text = "Deseleccionar" } }
    private fun toggleCameraLock() {
        cameraLocked = !cameraLocked
        glView.setCameraLocked(cameraLocked)
        cameraLockButton.text = if (cameraLocked) "Desbloquear cámara" else "Bloquear cámara"
        showStatus(if (cameraLocked)
            "Cámara bloqueada: puedes seleccionar y editar objetos sin mover la vista."
        else
            "Cámara desbloqueada: vuelve a estar disponible la navegación táctil.")
    }


    private fun showWaterEditor() {
        if (!::glView.isInitialized) return
        glView.waterEditorPayload { payload ->
            try {
                val root = org.json.JSONObject(payload)
                if (!root.optBoolean("available", false)) {
                    showStatus(root.optString("message", "No hay capas de Agua/Lava en este mapa BT3."))
                    return@waterEditorPayload
                }
                val layers = root.getJSONArray("layers")
                if (layers.length() == 0) {
                    showStatus("El mapa no contiene capas de Agua/Lava.")
                    return@waterEditorPayload
                }
                val layerLabels = ArrayList<String>()
                for (i in 0 until layers.length()) {
                    val layer = layers.getJSONObject(i)
                    val kind = if (layer.optBoolean("relief")) " · relieve" else ""
                    layerLabels.add("Capa ${i + 1} · ${layer.optInt("triangles")} triángulos$kind")
                }
                val textureCount = root.optInt("textureCount", 0)
                val waterColors = root.optJSONObject("color") ?: org.json.JSONObject()
                val textureLabels = (0 until textureCount).map { "Textura ${it + 1}" }
                val content = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    setPadding(dp(14), dp(8), dp(14), dp(8))
                }
                val layerSpinner = Spinner(this).apply {
                    adapter = ArrayAdapter(this@MainActivity, android.R.layout.simple_spinner_dropdown_item, layerLabels)
                }
                content.addView(TextView(this).apply {
                    text = "Capas agrupadas por textura, velocidad y relieve."
                    textSize = 12f
                    setTextColor(0xFFD0D6DE.toInt())
                })
                content.addView(layerSpinner, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(46)
                ))
                content.addView(TextView(this).apply {
                    text = "Edición múltiple: selecciona capas desde el visor antes de abrir este panel. Si no hay selección en el visor, se usará la capa elegida aquí."
                    textSize = 11f
                    setTextColor(0xFFD0D6DE.toInt())
                })
                fun addSlider(label: String, max: Int, initial: Int): Pair<SeekBar, TextView> {
                    val row = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
                    val value = TextView(this).apply {
                        text = "$label: $initial"
                        textSize = 12f
                        setTextColor(0xFFD0D6DE.toInt())
                    }
                    val seek = SeekBar(this).apply {
                        this.max = max
                        progress = initial.coerceIn(0, max)
                    }
                    row.addView(value, LinearLayout.LayoutParams(dp(112), dp(42)))
                    row.addView(seek, LinearLayout.LayoutParams(0, dp(42), 1f))
                    content.addView(row)
                    seek.setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                        override fun onProgressChanged(seekBar: SeekBar?, progress: Int, fromUser: Boolean) {
                            value.text = "$label: $progress"
                        }
                        override fun onStartTrackingTouch(seekBar: SeekBar?) {}
                        override fun onStopTrackingTouch(seekBar: SeekBar?) {}
                    })
                    return seek to value
                }
                val velocityU = addSlider("Velocidad U ×1000", 400, 200)
                val velocityV = addSlider("Velocidad V ×1000", 400, 200)
                val brightness = addSlider("Brillo", 255, 0)
                val opacity = addSlider("Opacidad", 128, 0)
                val textureSpinner = Spinner(this).apply {
                    adapter = ArrayAdapter(this@MainActivity, android.R.layout.simple_spinner_dropdown_item, textureLabels)
                }
                content.addView(TextView(this).apply {
                    text = "Textura asignada"
                    textSize = 12f
                    setTextColor(0xFFD0D6DE.toInt())
                })
                content.addView(textureSpinner, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(44)
                ))
                val relief = CheckBox(this).apply {
                    text = "Relieve animado"
                    setTextColor(0xFFF1F2F4.toInt())
                }
                content.addView(relief)
                fun addWaterColorEditor(label: String, key: String) {
                    val current = waterColors.optJSONArray(key) ?: return
                    val button = Button(this).apply {
                        text = "$label · ${current.optInt(0)}, ${current.optInt(1)}, ${current.optInt(2)}"
                    }
                    button.setOnClickListener {
                        val latest = waterColors.optJSONArray(key) ?: current
                        val values = IntArray(4) { index -> latest.optInt(index, 255).coerceIn(0, 255) }
                        val editor = LinearLayout(this@MainActivity).apply {
                            orientation = LinearLayout.VERTICAL
                            setPadding(dp(18), dp(8), dp(18), dp(8))
                        }
                        val sliders = ArrayList<SeekBar>()
                        val channelNames = listOf("Rojo", "Verde", "Azul", "Alfa")
                        for (channel in 0..3) {
                            val row = LinearLayout(this@MainActivity).apply {
                                orientation = LinearLayout.HORIZONTAL
                            }
                            val valueLabel = TextView(this@MainActivity).apply {
                                text = "${channelNames[channel]}: ${values[channel]}"
                                textSize = 12f
                                setTextColor(0xFFD0D6DE.toInt())
                            }
                            val seek = SeekBar(this@MainActivity).apply {
                                max = 255
                                progress = values[channel]
                            }
                            seek.setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                                override fun onProgressChanged(seekBar: SeekBar?, progress: Int, fromUser: Boolean) {
                                    valueLabel.text = "${channelNames[channel]}: $progress"
                                }
                                override fun onStartTrackingTouch(seekBar: SeekBar?) {}
                                override fun onStopTrackingTouch(seekBar: SeekBar?) {}
                            })
                            row.addView(valueLabel, LinearLayout.LayoutParams(dp(86), dp(42)))
                            row.addView(seek, LinearLayout.LayoutParams(0, dp(42), 1f))
                            editor.addView(row)
                            sliders.add(seek)
                        }
                        AlertDialog.Builder(this@MainActivity)
                            .setTitle("Color · $label")
                            .setView(editor)
                            .setPositiveButton("Aplicar") { _, _ ->
                                val rgba = org.json.JSONArray()
                                sliders.forEach { rgba.put(it.progress) }
                                glView.waterSetColor(key, rgba.toString()) { result ->
                                    if (result.startsWith("ERROR:")) {
                                        showStatus(result)
                                    } else {
                                        val updated = org.json.JSONObject(result)
                                        val updatedColor = updated.optJSONObject("color")?.optJSONArray(key)
                                        if (updatedColor != null) {
                                            waterColors.put(key, updatedColor)
                                            button.text = "$label · ${updatedColor.optInt(0)}, ${updatedColor.optInt(1)}, ${updatedColor.optInt(2)}"
                                        }
                                        showStatus("Color de $label guardado en MAPD.")
                                    }
                                }
                            }
                            .setNegativeButton("Cancelar", null)
                            .show()
                    }
                    content.addView(button)
                }
                addWaterColorEditor("Color de superficie", "superficie")
                addWaterColorEditor("Color de olas / relieve", "relieve")
                val details = TextView(this).apply {
                    textSize = 11f
                    setTextColor(0xFFD0D6DE.toInt())
                }
                content.addView(TextView(this).apply {
                    text = "Transformación de capas seleccionadas"
                    textSize = 13f
                    setTextColor(0xFFFFC857.toInt())
                })
                content.addView(TextView(this).apply {
                    text = "Primero selecciona una o más superficies con el botón de selección del visor. Después elige una operación y arrastra un eje del gizmo."
                    textSize = 11f
                    setTextColor(0xFFD0D6DE.toInt())
                })
                val moveWater = Button(this).apply { text = "Mover · gizmo XYZ" }
                val rotateWater = Button(this).apply { text = "Girar · gizmo XYZ" }
                val scaleWater = Button(this).apply { text = "Escalar · gizmo XYZ" }
                val undoWater = Button(this).apply { text = "Deshacer último cambio de capa" }
                content.addView(moveWater)
                content.addView(rotateWater)
                content.addView(scaleWater)
                content.addView(undoWater)
                undoWater.setOnClickListener {
                    glView.waterUndoTransform { result ->
                        if (result.startsWith("ERROR:")) showStatus(result)
                        else showStatus(result)
                    }
                }
                content.addView(details)
                fun loadLayer(index: Int) {
                    val layer = layers.getJSONObject(index)
                    val velocity = layer.getJSONArray("velocity")
                    velocityU.first.progress = ((velocity.optDouble(0) * 1000.0).toInt() + 200).coerceIn(0, 400)
                    velocityV.first.progress = ((velocity.optDouble(1) * 1000.0).toInt() + 200).coerceIn(0, 400)
                    brightness.first.progress = layer.optDouble("brightness").toInt().coerceIn(0, 255)
                    opacity.first.progress = layer.optDouble("opacity").toInt().coerceIn(0, 128)
                    relief.isChecked = layer.optBoolean("relief")
                    if (textureCount > 0) textureSpinner.setSelection(layer.optInt("texture").coerceIn(0, textureCount - 1))
                    details.text = "Superficies: ${layer.getJSONArray("surfaces").length()} · Altura media: ${"%.2f".format(layer.optDouble("height"))}"
                }
                layerSpinner.setOnItemSelectedListener(object : android.widget.AdapterView.OnItemSelectedListener {
                    override fun onNothingSelected(parent: android.widget.AdapterView<*>?) {}
                    override fun onItemSelected(parent: android.widget.AdapterView<*>?, view: View?, position: Int, id: Long) {
                        loadLayer(position)
                    }
                })
                loadLayer(0)
                content.addView(TextView(this).apply {
                    text = "Los cambios se escriben en el MDL3 original. Las capas se muestran en el visor 3D con desplazamiento de textura y relieve animado."
                    textSize = 11f
                    setTextColor(0xFFFFC857.toInt())
                })
                val scroll = ScrollView(this).apply { addView(content) }
                val dialog = AlertDialog.Builder(this)
                    .setTitle("Editor de Agua/Lava · Exclusivo BT3")
                    .setView(scroll)
                    .setPositiveButton("Aplicar") { _, _ ->
                        val values = org.json.JSONObject()
                        values.put("velocity", org.json.JSONArray()
                            .put((velocityU.first.progress - 200) / 1000.0)
                            .put((velocityV.first.progress - 200) / 1000.0))
                        values.put("brightness", brightness.first.progress)
                        values.put("opacity", opacity.first.progress)
                        values.put("relief", relief.isChecked)
                        if (textureCount > 0) values.put("texture", textureSpinner.selectedItemPosition)
                        glView.waterApplySelected(values.toString(), layerSpinner.selectedItemPosition) { result ->
                            if (result.startsWith("ERROR:")) showStatus(result)
                            else showStatus("Propiedades aplicadas a las capas seleccionadas de Agua/Lava.")
                        }
                    }
                    .setNeutralButton("Eliminar capa(s) seleccionada(s)") { _, _ ->
                        glView.waterDeleteSelected(layerSpinner.selectedItemPosition) { result ->
                            if (result.startsWith("ERROR:")) showStatus(result)
                            else {
                                showStatus("Capas seleccionadas de Agua/Lava eliminadas.")
                                showWaterEditor()
                            }
                        }
                    }
                    .setNegativeButton("Cerrar", null)
                    .create()
                dialog.show()
                moveWater.setOnClickListener {
                    glView.setWaterTransformMode("move")
                    dialog.dismiss()
                    showStatus("Mover Agua/Lava: arrastra el eje rojo, verde o azul de la selección.")
                }
                rotateWater.setOnClickListener {
                    glView.setWaterTransformMode("rotate")
                    dialog.dismiss()
                    showStatus("Girar Agua/Lava: arrastra el eje rojo, verde o azul de la selección.")
                }
                scaleWater.setOnClickListener {
                    glView.setWaterTransformMode("scale")
                    dialog.dismiss()
                    showStatus("Escalar Agua/Lava: arrastra el eje rojo, verde o azul de la selección.")
                }
                dialog.window?.setLayout(dp(560), dp(650))
            } catch (error: Exception) {
                showStatus("No se pudo abrir Agua/Lava: ${error.message}")
            }
        }
    }

    private fun showZonesEditor() {
        if (!::glView.isInitialized) return
        glView.zoneEditorPayload { payload ->
            try {
                val root = org.json.JSONObject(payload)
                if (!root.optBoolean("available", false)) {
                    showStatus(root.optString("message", "Este mapa no contiene una tabla de Zonas TTT."))
                    return@zoneEditorPayload
                }
                val namesJson = root.getJSONArray("names")
                val paletteJson = root.getJSONArray("palette")
                val names = ArrayList<String>()
                val colors = IntArray(paletteJson.length())
                for (i in 0 until namesJson.length()) names.add(namesJson.getString(i))
                for (i in 0 until paletteJson.length()) {
                    val rgb = paletteJson.getJSONArray(i)
                    colors[i] = android.graphics.Color.rgb(
                        rgb.getInt(0), rgb.getInt(1), rgb.getInt(2)
                    )
                }
                val content = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    setPadding(dp(12), dp(8), dp(12), dp(8))
                }
                val palette = Spinner(this).apply {
                    adapter = ArrayAdapter(this@MainActivity,
                        android.R.layout.simple_spinner_dropdown_item, names)
                }
                val maskJson = root.getJSONArray("mask")
                val zoneMask = Array(64) { row ->
                    val values = maskJson.getJSONArray(row)
                    BooleanArray(64) { col -> values.optInt(col, 1) != 0 }
                }
                val areaJson = root.getJSONArray("area")
                val area = IntArray(4) { areaJson.getInt(it) }
                val boundsJson = root.optJSONArray("bounds")
                val bounds = if (boundsJson == null) null else FloatArray(4) { boundsJson.getDouble(it).toFloat() }
                val referenceBytes = try {
                    val encoded = root.optString("backgroundPng", "")
                    if (encoded.isBlank()) null else android.util.Base64.decode(encoded, android.util.Base64.DEFAULT)
                } catch (_: Exception) { null }
                val reference = referenceBytes?.let {
                    android.graphics.BitmapFactory.decodeByteArray(it, 0, it.size)
                }
                val canvasView = ZoneGridView(this, colors, zoneMask, area, reference, bounds) { grid ->
                    val data = org.json.JSONObject()
                    val rows = org.json.JSONArray()
                    grid.forEach { row ->
                        val cells = org.json.JSONArray()
                        row.forEach { cells.put(it) }
                        rows.put(cells)
                    }
                    data.put("grid", rows)
                    glView.saveZoneGrid(data.toString()) { result ->
                        if (result.startsWith("ERROR:")) showStatus(result)
                        else showStatus(result)
                    }
                }
                canvasView.setGrid(root.getJSONArray("grid"))
                val centerCol = (area[0] + area[2] / 2).coerceIn(0, 63)
                val centerRow = (area[1] + area[3] / 2).coerceIn(0, 63)
                canvasView.selectedValue = canvasView.grid[centerRow][centerCol]
                palette.setSelection(canvasView.selectedValue.coerceIn(0, names.lastIndex))
                palette.setOnItemSelectedListener(object : android.widget.AdapterView.OnItemSelectedListener {
                    override fun onNothingSelected(parent: android.widget.AdapterView<*>?) {}
                    override fun onItemSelected(parent: android.widget.AdapterView<*>?, view: View?, position: Int, id: Long) {
                        canvasView.selectedValue = position
                    }
                })
                content.addView(TextView(this).apply {
                    text = "Pinta sobre la cuadrícula para asignar el tipo de zona."
                    textSize = 12f
                    setTextColor(0xFFD0D6DE.toInt())
                })
                content.addView(palette, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(46)
                ))
                content.addView(canvasView, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(350)
                ))
                val brushRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
                val brushLabel = TextView(this).apply {
                    text = "Pincel 1"
                    textSize = 12f
                    setTextColor(0xFFF1F2F4.toInt())
                }
                val brush = SeekBar(this).apply {
                    max = 15
                    progress = 0
                    setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                        override fun onProgressChanged(seekBar: SeekBar?, progress: Int, fromUser: Boolean) {
                            canvasView.brushSize = progress + 1
                            brushLabel.text = "Pincel ${progress + 1}"
                        }
                        override fun onStartTrackingTouch(seekBar: SeekBar?) {}
                        override fun onStopTrackingTouch(seekBar: SeekBar?) {}
                    })
                }
                brushRow.addView(brushLabel, LinearLayout.LayoutParams(dp(76), dp(42)))
                brushRow.addView(brush, LinearLayout.LayoutParams(0, dp(42), 1f))
                content.addView(brushRow)
                val options = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
                val zonesToggle = CheckBox(this).apply { text = "Zonas"; isChecked = true; setTextColor(0xFFF1F2F4.toInt()); setOnCheckedChangeListener { _, checked -> canvasView.showZones = checked } }
                val outlineToggle = CheckBox(this).apply { text = "Contornos"; setTextColor(0xFFF1F2F4.toInt()); setOnCheckedChangeListener { _, checked -> canvasView.showOutline = checked } }
                val gridToggle = CheckBox(this).apply { text = "Guías"; isChecked = true; setTextColor(0xFFF1F2F4.toInt()); setOnCheckedChangeListener { _, checked -> canvasView.showGrid = checked } }
                val referenceToggle = CheckBox(this).apply { text = "Mapa base"; isChecked = reference != null; isEnabled = reference != null; setTextColor(0xFFF1F2F4.toInt()); setOnCheckedChangeListener { _, checked -> canvasView.showReference = checked } }
                options.addView(zonesToggle); options.addView(outlineToggle); options.addView(gridToggle); options.addView(referenceToggle)
                content.addView(options)
                val opacityRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
                val opacityLabel = TextView(this).apply { text = "Opacidad 100 %"; textSize = 12f; setTextColor(0xFFD0D6DE.toInt()) }
                val opacity = SeekBar(this).apply {
                    max = 90
                    progress = 90
                    setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                        override fun onProgressChanged(seekBar: SeekBar?, progress: Int, fromUser: Boolean) {
                            canvasView.zoneOpacity = (progress + 10) / 100f
                            opacityLabel.text = "Opacidad ${progress + 10} %"
                        }
                        override fun onStartTrackingTouch(seekBar: SeekBar?) {}
                        override fun onStopTrackingTouch(seekBar: SeekBar?) {}
                    })
                }
                opacityRow.addView(opacityLabel, LinearLayout.LayoutParams(dp(112), dp(42)))
                opacityRow.addView(opacity, LinearLayout.LayoutParams(0, dp(42), 1f))
                content.addView(opacityRow)
                val historyRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
                val undo = actionButton("Deshacer") {
                    glView.zoneHistoryAction("undo") { fresh ->
                        try { canvasView.setGrid(org.json.JSONObject(fresh).getJSONArray("grid")) }
                        catch (error: Exception) { showStatus("Deshacer Zonas: ${error.message}") }
                    }
                }
                val redo = actionButton("Rehacer") {
                    glView.zoneHistoryAction("redo") { fresh ->
                        try { canvasView.setGrid(org.json.JSONObject(fresh).getJSONArray("grid")) }
                        catch (error: Exception) { showStatus("Rehacer Zonas: ${error.message}") }
                    }
                }
                historyRow.addView(undo, LinearLayout.LayoutParams(0, dp(42), 1f))
                historyRow.addView(redo, LinearLayout.LayoutParams(0, dp(42), 1f))
                content.addView(historyRow)
                val counts = root.optJSONObject("counts")
                val summary = TextView(this).apply {
                    textSize = 11f
                    setTextColor(0xFFD0D6DE.toInt())
                    text = if (counts == null) "" else "Celdas por zona: " + names.indices
                        .filter { counts.has(it.toString()) }
                        .joinToString(" · ") { "${names[it]}: ${counts.optInt(it.toString())}" }
                }
                content.addView(summary)
                val scroll = ScrollView(this).apply { addView(content) }
                val dialog = AlertDialog.Builder(this)
                    .setTitle("Editor de Zonas · TTT")
                    .setView(scroll)
                    .setNegativeButton("Cerrar", null)
                    .create()
                dialog.show()
                dialog.window?.setLayout(dp(560), dp(610))
                showStatus("Editor de Zonas listo. Los trazos se aplican al paquete; exporta el mapa para guardarlos.")
            } catch (error: Exception) {
                showStatus("No se pudo abrir el editor de Zonas: ${error.message}")
            }
        }
    }

    private fun showAlignDialog() {
        AlertDialog.Builder(this)
            .setTitle("Alinear selección")
            .setItems(arrayOf("Eje X", "Eje Y", "Eje Z")) { _, which ->
                glView.alignSelected(arrayOf("x", "y", "z")[which])
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showGridSnapDialog() {
        val steps = arrayOf("1 unidad", "5 unidades", "10 unidades", "25 unidades", "50 unidades")
        val values = arrayOf(1f, 5f, 10f, 25f, 50f)
        AlertDialog.Builder(this)
            .setTitle("Ajustar a cuadrícula")
            .setItems(steps) { _, which -> glView.snapSelected(values[which]) }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showDistributeDialog() {
        AlertDialog.Builder(this)
            .setTitle("Distribuir partes")
            .setItems(arrayOf("Eje X", "Eje Y", "Eje Z")) { _, which ->
                glView.distributeSelected(arrayOf("x", "y", "z")[which])
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showReflectDialog() {
        AlertDialog.Builder(this)
            .setTitle("Reflejar selección")
            .setItems(arrayOf("Eje X", "Eje Y", "Eje Z")) { _, which ->
                glView.reflectSelected(arrayOf("x", "y", "z")[which])
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun togglePaintMode() {
        paintModeActive = !paintModeActive
        if (paintModeActive) glView.setTransformMode("none")
        glView.setPaintMode(paintModeActive)
        showStatus(
            if (paintModeActive)
                "Pincel activo: arrastra sobre la superficie para pintar. Abre el menú para terminar."
            else
                "Pincel desactivado."
        )
    }

    private fun showPaintBrushDialog() {
        fun numericField(label: String, value: String, allowDecimal: Boolean = false): EditText =
            EditText(this).apply {
                hint = label
                setSingleLine(true)
                inputType = if (allowDecimal)
                    InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL
                else InputType.TYPE_CLASS_NUMBER
                setText(value)
                textSize = 14f
                minHeight = dp(44)
            }
        val channels = arrayOf(
            numericField("R · Rojo (0–255)", "143"),
            numericField("G · Verde (0–255)", "143"),
            numericField("B · Azul (0–255)", "143")
        )
        val radius = numericField("Radio del pincel (6–400 px)", "60")
        val force = numericField("Fuerza (1–100 %)", "60")
        val opacity = numericField("Opacidad (0–100 %)", "100")
        val mode = Spinner(this).apply {
            adapter = ArrayAdapter(
                this@MainActivity,
                android.R.layout.simple_spinner_dropdown_item,
                arrayOf("Mezclar", "Aclarar", "Oscurecer", "Suavizar")
            )
        }
        val paintOpacity = CheckBox(this).apply {
            text = "Pintar también la opacidad"
            isChecked = false
        }
        opacity.isEnabled = false
        paintOpacity.setOnCheckedChangeListener { _, checked ->
            opacity.isEnabled = checked
        }
        val onlyFacing = CheckBox(this).apply {
            text = "Pintar solo las caras visibles"
            isChecked = true
        }
        val onlySelection = CheckBox(this).apply {
            text = "Limitar a las partes seleccionadas"
            isChecked = false
        }
        val panel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(20), dp(8), dp(20), dp(8))
            channels.forEach { addView(it) }
            addView(radius)
            addView(force)
            addView(TextView(this@MainActivity).apply {
                text = "Modo de mezcla"
                textSize = 13f
            })
            addView(mode, LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(48)
            ))
            addView(paintOpacity)
            addView(opacity)
            addView(onlyFacing)
            addView(onlySelection)
        }
        AlertDialog.Builder(this)
            .setTitle("Pincel de vértices")
            .setMessage("Color RGB; el alfa se controla por separado con «Pintar también la opacidad», igual que en el editor de PC. En BT3 el formato no almacena alfa de vértice.")
            .setView(ScrollView(this).apply { addView(panel) })
            .setPositiveButton("Guardar") { _, _ ->
                val rgba = channels.map { it.text.toString().toIntOrNull() }
                val r = radius.text.toString().toIntOrNull()
                val f = force.text.toString().toIntOrNull()
                val a = opacity.text.toString().toIntOrNull()
                if (rgba.any { it == null || it !in 0..255 } ||
                    r == null || r !in 6..400 ||
                    f == null || f !in 1..100 ||
                    a == null || a !in 0..100
                ) {
                    showStatus("Revisa RGB, radio, fuerza y opacidad: hay valores fuera de rango.")
                } else {
                    val modes = arrayOf("mezclar", "aclarar", "oscurecer", "suavizar")
                    glView.configurePaintBrush(
                        rgba[0]!!, rgba[1]!!, rgba[2]!!,
                        r, f, modes[mode.selectedItemPosition],
                        paintOpacity.isChecked, a,
                        onlyFacing.isChecked, onlySelection.isChecked
                    )
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showVertexRgbaDialog() {
        val labels = arrayOf("R · Rojo", "G · Verde", "B · Azul", "A · Alfa")
        val defaults = arrayOf("255", "255", "255", "255")
        val fields = Array(4) { index ->
            EditText(this).apply {
                hint = labels[index]
                setSingleLine(true)
                inputType = InputType.TYPE_CLASS_NUMBER
                setText(defaults[index])
                textSize = 15f
                minHeight = dp(46)
            }
        }
        val panel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(20), dp(8), dp(20), 0)
            fields.forEachIndexed { index, field ->
                addView(field, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(48)
                ))
            }
        }
        AlertDialog.Builder(this)
            .setTitle("Pintar vértices · RGBA")
            .setMessage("Aplica estos canales a todos los vértices de las partes seleccionadas. Cada canal acepta un entero de 0 a 255. En BT3 solo se guarda RGB.")
            .setView(panel)
            .setPositiveButton("Aplicar") { _, _ ->
                val values = fields.map { it.text.toString().toIntOrNull() }
                if (values.any { it == null || it !in 0..255 }) {
                    showStatus("Cada canal RGBA debe ser un entero entre 0 y 255.")
                } else {
                    glView.applyVertexRgba(
                        values[0]!!, values[1]!!, values[2]!!, values[3]!!
                    )
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showLightingAddDialog() {
        val labels = arrayOf("Punto", "Sol", "Foco", "Área")
        val keys = arrayOf("punto", "sol", "foco", "area")
        val type = Spinner(this).apply {
            adapter = ArrayAdapter(this@MainActivity,
                android.R.layout.simple_spinner_dropdown_item, labels)
        }
        val panel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(20), dp(8), dp(20), 0)
            addView(TextView(this@MainActivity).apply {
                text = "Tipo de luz"
                textSize = 14f
            })
            addView(type, LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(52)))
        }
        AlertDialog.Builder(this)
            .setTitle("Añadir luz")
            .setMessage("La luz se colocará inicialmente cerca del centro del escenario. Podrás ajustar el ambiente y aplicar presets.")
            .setView(panel)
            .setPositiveButton("Añadir") { _, _ ->
                glView.lightingAdd(keys[type.selectedItemPosition])
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showLightingAmbientDialog() {
        fun number(label: String, value: String): EditText =
            EditText(this).apply {
                hint = label
                setSingleLine(true)
                inputType = InputType.TYPE_CLASS_NUMBER
                setText(value)
                textSize = 14f
                minHeight = dp(44)
            }
        val fields = arrayOf(
            number("Ambiente R (0–255)", "46"),
            number("Ambiente G (0–255)", "50"),
            number("Ambiente B (0–255)", "58"),
            number("Intensidad ambiental (0–300 %)", "100"),
            number("Exposición (20–400 %)", "100"),
            number("Suavizado (0–100 %)", "50")
        )
        val ao = CheckBox(this).apply {
            text = "Oclusión ambiental (AO)"
            isChecked = true
        }
        val bounce = CheckBox(this).apply {
            text = "Rebote de color"
            isChecked = true
        }
        val distant = CheckBox(this).apply {
            text = "El escenario lejano proyecta sombra"
            isChecked = false
        }
        val panel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(20), dp(8), dp(20), 0)
            fields.forEach { addView(it) }
            addView(ao)
            addView(bounce)
            addView(distant)
        }
        AlertDialog.Builder(this)
            .setTitle("Ambiente e iluminación")
            .setMessage("Ajusta los canales ambientales, exposición, suavizado y cálculos globales.")
            .setView(panel)
            .setPositiveButton("Aplicar") { _, _ ->
                val v = fields.map { it.text.toString().toIntOrNull() }
                if (v.any { it == null }) {
                    showStatus("Introduce valores enteros válidos para la iluminación.")
                } else {
                    glView.lightingSetAmbient(
                        v[0]!!, v[1]!!, v[2]!!, v[3]!!, v[4]!!, v[5]!!,
                        ao.isChecked, bounce.isChecked, distant.isChecked
                    )
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showLightingExcludedParts() {
        glView.fetchLightingPartOptions { labels, checked ->
            if (labels.isEmpty()) {
                showStatus("El mapa no contiene partes para excluir.")
                return@fetchLightingPartOptions
            }
            AlertDialog.Builder(this)
                .setTitle("Partes excluidas del horneado")
                .setMultiChoiceItems(labels, checked) { _, which, isChecked ->
                    checked[which] = isChecked
                }
                .setPositiveButton("Aplicar") { _, _ ->
                    val excluded = ArrayList<Int>()
                    for (i in checked.indices) if (checked[i]) excluded.add(i)
                    glView.setLightingExcludedParts(excluded)
                }
                .setNeutralButton("Vaciar") { _, _ ->
                    glView.setLightingExcludedParts(ArrayList<Int>())
                }
                .setNegativeButton("Cancelar", null)
                .show()
        }
    }

    private fun showLightingPresetDialog() {
        val labels = arrayOf(
            "Mediodía", "Atardecer", "Noche", "Interior",
            "Lluvioso", "Como el mapa original"
        )
        val keys = arrayOf("mediodia", "atardecer", "noche",
            "interior", "lluvioso", "original")
        AlertDialog.Builder(this)
            .setTitle("Ambientes predefinidos")
            .setItems(labels) { _, which ->
                glView.lightingApplyPreset(keys[which])
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun toggleVertexEditor() {
        vertexEditorActive = !vertexEditorActive
        paintModeActive = false
        glView.setPaintMode(false)
        glView.vertexEditorEnable(vertexEditorActive)
        glView.setVertexEditMode(if (vertexEditorActive) "vertex-edit" else "none")
        showStatus(if (vertexEditorActive)
            "Editor de vértices activo: toca puntos para seleccionarlos."
            else "Editor de vértices desactivado.")
    }

    private fun showVertexEditorTransformDialog(mode: String) {
        val panel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(20), dp(8), dp(20), 0)
        }
        val numeric = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_SIGNED or InputType.TYPE_NUMBER_FLAG_DECIMAL
        fun field(label: String, value: String): EditText = EditText(this).apply {
            hint = label
            inputType = numeric
            setText(value)
            minHeight = dp(46)
        }
        val first = field(if (mode == "move") "Desplazamiento X" else if (mode == "rotate") "Ángulo en grados" else "Escala X", if (mode == "scale") "1" else "0")
        val second = field(if (mode == "scale") "Escala Y" else "Desplazamiento / escala Y", if (mode == "scale") "1" else "0")
        val third = field(if (mode == "scale") "Escala Z" else "Desplazamiento / escala Z", if (mode == "scale") "1" else "0")
        val axis = Spinner(this).apply {
            adapter = ArrayAdapter(this@MainActivity, android.R.layout.simple_spinner_dropdown_item, arrayOf("Eje X", "Eje Y", "Eje Z"))
            setSelection(2)
            visibility = if (mode == "rotate") View.VISIBLE else View.GONE
        }
        panel.addView(first)
        if (mode == "rotate") panel.addView(axis) else {
            panel.addView(second)
            panel.addView(third)
        }
        AlertDialog.Builder(this)
            .setTitle(when (mode) {
                "move" -> "Mover vértices seleccionados"
                "rotate" -> "Rotar vértices seleccionados"
                else -> "Escalar vértices seleccionados"
            })
            .setMessage("La operación usa el algoritmo de transformación del editor original. Pulsa «Aplicar transformación» para escribirla en el mapa.")
            .setView(panel)
            .setPositiveButton("Previsualizar") { _, _ ->
                val a = first.text.toString().toFloatOrNull()
                val b = if (mode == "rotate") 0f else second.text.toString().toFloatOrNull()
                val c = if (mode == "rotate") 0f else third.text.toString().toFloatOrNull()
                if (a == null || b == null || c == null) showStatus("Introduce valores numéricos válidos.")
                else glView.vertexEditorTransform(mode, a, b, c, axis.selectedItemPosition)
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showVertexDialog() {
        val fields = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(20), dp(8), dp(20), 0)
        }
        fun field(hint: String, type: Int, value: String): EditText =
            EditText(this).apply {
                this.hint = hint
                inputType = type
                setText(value)
                textSize = 15f
                minHeight = dp(48)
            }
        val vertex = field("Número de vértice (empieza en 1)", InputType.TYPE_CLASS_NUMBER, "1")
        val numberType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_SIGNED or InputType.TYPE_NUMBER_FLAG_DECIMAL
        val x = field("X", numberType, "")
        val y = field("Y", numberType, "")
        val z = field("Z", numberType, "")
        fields.addView(vertex)
        fields.addView(x)
        fields.addView(y)
        fields.addView(z)
        AlertDialog.Builder(this)
            .setTitle("Editar vértice")
            .setMessage("Coordenadas absolutas en los ejes del visor. Se modifica el vértice de la parte activa; deja los campos vacíos solo si cancelas.")
            .setView(fields)
            .setPositiveButton("Aplicar") { _, _ ->
                val vertexIndex = vertex.text.toString().toIntOrNull()
                val vx = x.text.toString().toFloatOrNull()
                val vy = y.text.toString().toFloatOrNull()
                val vz = z.text.toString().toFloatOrNull()
                if (vertexIndex == null || vx == null || vy == null || vz == null) {
                    showStatus("Introduce un número de vértice y tres coordenadas válidas.")
                } else glView.editSelectedVertex(vertexIndex, vx, vy, vz)
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun activateTransform(mode: String) {
        paintModeActive = false
        glView.setPaintMode(false)
        glView.setTransformMode(mode)
        val message = when (mode) {
            "move" -> "Mover: arrastra una flecha roja, verde o azul."
            "rotate" -> "Girar: arrastra el eje del color que quieras usar."
            "scale" -> "Tamaño: arrastra el eje para ampliar o reducir."
            else -> "Edición terminada. Ya puedes mover la cámara."
        }
        showStatus(message)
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


    private fun showSkyPresets() {
        glView.skyPresets { payload ->
            try {
                val root = org.json.JSONObject(payload)
                val moments = root.getJSONArray("moments")
                val presets = mutableListOf<org.json.JSONObject>()
                for (i in 0 until moments.length()) {
                    val group = moments.getJSONObject(i)
                    val moment = group.optString("moment")
                    val files = group.getJSONArray("files")
                    for (j in 0 until files.length()) {
                        val item = files.getJSONObject(j)
                        item.put("moment", moment)
                        presets.add(item)
                    }
                }
                if (presets.isEmpty()) {
                    showStatus("No se encontraron imágenes en la carpeta de cielos de la herramienta.")
                    return@skyPresets
                }
                val content = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    setPadding(dp(12), dp(8), dp(12), dp(8))
                }
                val rows = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
                val details = TextView(this).apply {
                    textSize = 12f
                    setTextColor(0xFFF1F2F4.toInt())
                    setPadding(dp(8), dp(8), dp(8), dp(8))
                }
                var selected = 0
                fun updateSelection(index: Int) {
                    selected = index
                    val item = presets[index]
                    details.text = "${item.optString("moment")} · ${item.optString("label")}\n" +
                        "${item.optInt("width")} × ${item.optInt("height")} px"
                    for (i in 0 until rows.childCount) {
                        rows.getChildAt(i).setBackgroundColor(
                            if (i == index) 0xFF34465A.toInt() else 0xFF202A36.toInt()
                        )
                    }
                }
                presets.forEachIndexed { index, item ->
                    val row = LinearLayout(this).apply {
                        orientation = LinearLayout.HORIZONTAL
                        gravity = Gravity.CENTER_VERTICAL
                        setPadding(dp(6), dp(5), dp(6), dp(5))
                        setBackgroundColor(if (index == 0) 0xFF34465A.toInt() else 0xFF202A36.toInt())
                    }
                    val encoded = item.optString("preview")
                    if (encoded.isNotEmpty()) {
                        val bytes = Base64.decode(encoded, Base64.DEFAULT)
                        val bitmap = BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
                        if (bitmap != null) row.addView(ImageView(this).apply {
                            setImageBitmap(bitmap)
                            scaleType = ImageView.ScaleType.FIT_CENTER
                        }, LinearLayout.LayoutParams(dp(112), dp(72)))
                    }
                    row.addView(TextView(this).apply {
                        text = "${item.optString("moment")} · ${item.optString("label")}\n" +
                            "${item.optInt("width")} × ${item.optInt("height")} px"
                        textSize = 12f
                        setTextColor(0xFFF1F2F4.toInt())
                        setPadding(dp(10), 0, dp(4), 0)
                    }, LinearLayout.LayoutParams(0, dp(72), 1f))
                    row.setOnClickListener { updateSelection(index) }
                    rows.addView(row, LinearLayout.LayoutParams(
                        LinearLayout.LayoutParams.MATCH_PARENT, dp(82)).apply { bottomMargin = dp(4) })
                }
                updateSelection(0)
                content.addView(ScrollView(this).apply { addView(rows) },
                    LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(340)))
                content.addView(details)
                content.addView(actionButton("Aplicar preset…") {
                    val textures = root.optJSONArray("textures") ?: org.json.JSONArray()
                    if (textures.length() == 0) {
                        showStatus("El mapa no contiene texturas para reemplazar.")
                    } else {
                        val labels = Array(textures.length()) { index ->
                            val texture = textures.getJSONObject(index)
                            val skyMark = if (texture.optBoolean("sky")) " · cielo" else ""
                            "Textura ${index + 1} · ${texture.optInt("width")}×${texture.optInt("height")} px · ${texture.optInt("users")} partes$skyMark"
                        }
                        val skyIndices = root.optJSONArray("sky_indices") ?: org.json.JSONArray()
                        val preferred = if (skyIndices.length() > 0) skyIndices.optInt(0, 0) else 0
                        AlertDialog.Builder(this@MainActivity)
                            .setTitle("Elegir textura de destino")
                            .setSingleChoiceItems(labels, preferred) { dialog, target ->
                                val item = presets[selected]
                                glView.applySkyPreset(target, item.optString("file")) { result ->
                                    showStatus(result)
                                }
                                dialog.dismiss()
                            }
                            .setNegativeButton("Cancelar", null)
                            .show()
                    }
                }, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(48)))
                val dialog = AlertDialog.Builder(this)
                    .setTitle("Presets de cielo · ${presets.size}")
                    .setView(content)
                    .setNegativeButton("Cerrar", null)
                    .create()
                dialog.show()
                dialog.window?.setLayout(dp(520), WindowManager.LayoutParams.WRAP_CONTENT)
            } catch (error: Exception) {
                showStatus("No se pudieron cargar los presets de cielo: ${error.message}")
            }
        }
    }

    private fun showTextureLibrary() {
        glView.textureLibrary { payload ->
            try {
                val textures = org.json.JSONObject(payload).getJSONArray("textures")
                if (textures.length() == 0) {
                    showStatus("Este mapa no contiene texturas estándar.")
                    return@textureLibrary
                }
                val selected = intArrayOf(0)
                val details = TextView(this).apply {
                    textSize = 12f
                    setTextColor(0xFFF1F2F4.toInt())
                    setPadding(dp(10), dp(8), dp(10), dp(8))
                    text = textureDescription(textures.getJSONObject(0))
                }
                val list = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
                val rows = ArrayList<View>()
                for (i in 0 until textures.length()) {
                    val item = textures.getJSONObject(i)
                    val row = LinearLayout(this).apply {
                        orientation = LinearLayout.HORIZONTAL
                        gravity = Gravity.CENTER_VERTICAL
                        setPadding(dp(7), dp(5), dp(7), dp(5))
                        setBackgroundColor(if (i == 0) 0xFF35465B.toInt() else 0xFF202833.toInt())
                    }
                    val encoded = item.optString("preview", "")
                    val preview = ImageView(this).apply {
                        layoutParams = LinearLayout.LayoutParams(dp(76), dp(76))
                        scaleType = ImageView.ScaleType.FIT_CENTER
                        if (encoded.isNotEmpty()) {
                            val bytes = Base64.decode(encoded, Base64.DEFAULT)
                            setImageBitmap(BitmapFactory.decodeByteArray(bytes, 0, bytes.size))
                        }
                    }
                    val label = TextView(this).apply {
                        textSize = 12f
                        setTextColor(0xFFF1F2F4.toInt())
                        setPadding(dp(10), 0, dp(4), 0)
                        text = "Textura ${i + 1}\n${item.optInt("width")} × ${item.optInt("height")} px\n${item.optInt("colors")} colores · ${item.optInt("users")} partes"
                    }
                    row.addView(preview)
                    row.addView(label, LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f))
                    row.setOnClickListener {
                        selected[0] = i
                        details.text = textureDescription(item)
                        rows.forEachIndexed { rowIndex, view ->
                            view.setBackgroundColor(if (rowIndex == i) 0xFF35465B.toInt() else 0xFF202833.toInt())
                        }
                    }
                    rows.add(row)
                    list.addView(row, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(88)).apply {
                        bottomMargin = dp(4)
                    })
                }
                val content = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    addView(details)
                    val scroll = ScrollView(this@MainActivity).apply {
                        addView(list)
                        isFillViewport = false
                    }
                    addView(scroll, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(300)))
                    val actions = LinearLayout(this@MainActivity).apply {
                        orientation = LinearLayout.HORIZONTAL
                        val export = actionButton("Exportar PNG") {
                            exportTextureAt(selected[0])
                        }
                        val replace = actionButton("Reemplazar imagen") {
                            pendingTextureIndex = selected[0]
                            chooseTextureReplacement()
                        }
                        addView(export, LinearLayout.LayoutParams(0, dp(48), 1f))
                        addView(replace, LinearLayout.LayoutParams(0, dp(48), 1f))
                    }
                    addView(actions)
                }
                val dialog = AlertDialog.Builder(this)
                    .setTitle("Biblioteca de texturas · ${textures.length()}")
                    .setView(content)
                    .setNegativeButton("Cerrar", null)
                    .setPositiveButton("Asignar a selección", null)
                    .create()
                dialog.setOnShowListener {
                    dialog.getButton(AlertDialog.BUTTON_POSITIVE).setOnClickListener {
                        glView.assignTexture(selected[0])
                        dialog.dismiss()
                    }
                }
                dialog.show()
                dialog.window?.setLayout(dp(520), WindowManager.LayoutParams.WRAP_CONTENT)
            } catch (error: Exception) {
                showStatus("No se pudo cargar la biblioteca: ${error.message}")
            }
        }
    }




    private fun showTextureAnimations() {
        glView.textureAnimationLibrary { payload ->
            try {
                val root = org.json.JSONObject(payload)
                val textures = root.getJSONArray("textures")
                val cycles = root.getJSONArray("cycles")
                if (textures.length() == 0) {
                    showStatus("El mapa BT3 no contiene texturas.")
                    return@textureAnimationLibrary
                }
                val content = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    setPadding(dp(12), dp(8), dp(12), dp(8))
                }
                val cyclePicker = Spinner(this)
                val frameRows = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
                val frameScroll = ScrollView(this).apply { addView(frameRows) }
                val details = TextView(this).apply {
                    textSize = 12f
                    setTextColor(0xFFF1F2F4.toInt())
                    setPadding(dp(8), dp(6), dp(8), dp(6))
                }
                val durationLabel = TextView(this).apply {
                    textSize = 12f
                    setTextColor(0xFFD0D6DE.toInt())
                }
                val duration = SeekBar(this).apply { max = 150; progress = 50 }
                val mode = Spinner(this).apply {
                    adapter = ArrayAdapter(this@MainActivity,
                        android.R.layout.simple_spinner_dropdown_item,
                        listOf("En bucle", "Boomerang"))
                }
                var selectedCycle = if (cycles.length() > 0) 0 else -1
                var selectedFrame = 0
                var previewFrame = -1
                var previewPlaying = false
                var previewStep = 0
                var rendering = false
                var dirty = false
                val previewHandler = android.os.Handler(android.os.Looper.getMainLooper())
                lateinit var previewButton: Button
                var previewButtonReady = false
                fun currentCycle(): org.json.JSONObject? =
                    if (selectedCycle in 0 until cycles.length()) cycles.optJSONObject(selectedCycle) else null
                val previewTick = object : Runnable {
                    override fun run() {
                        if (!previewPlaying) return
                        val cycle = currentCycle()
                        if (cycle == null) {
                            previewPlaying = false
                            previewFrame = -1
                            previewButton.text = "▶ Vista previa"
                            return
                        }
                        val refs = cycle.optJSONArray("refs") ?: org.json.JSONArray()
                        val count = refs.length()
                        if (count < 2) {
                            previewPlaying = false
                            previewFrame = -1
                            previewButton.text = "▶ Vista previa"
                            return
                        }
                        val kind = cycle.optInt("kind", 1)
                        val period = if (kind == 1) count else (2 * count - 2)
                        val step = previewStep % period
                        previewFrame = if (kind == 1 || step < count) step else period - step
                        previewStep++
                        for (i in 0 until frameRows.childCount) {
                            frameRows.getChildAt(i).setBackgroundColor(
                                if (i == previewFrame) 0xFF526B86.toInt() else 0xFF202A36.toInt()
                            )
                        }
                        val delay = (cycle.optDouble("value", 0.5) * 0.25 * 1000.0)
                            .toLong().coerceIn(20L, 1500L)
                        previewHandler.postDelayed(this, delay)
                    }
                }
                fun stopPreview() {
                    previewPlaying = false
                    previewHandler.removeCallbacks(previewTick)
                    previewFrame = -1
                    if (previewButtonReady) previewButton.text = "▶ Vista previa"
                    for (i in 0 until frameRows.childCount) {
                        frameRows.getChildAt(i).setBackgroundColor(
                            if (i == selectedFrame) 0xFF34465A.toInt() else 0xFF202A36.toInt()
                        )
                    }
                }
                fun refreshCycleLabels() {
                    val labels = ArrayList<String>()
                    for (i in 0 until cycles.length()) {
                        val item = cycles.getJSONObject(i)
                        labels.add("Animación ${i + 1} · ${item.getJSONArray("refs").length()} imágenes")
                    }
                    cyclePicker.adapter = ArrayAdapter(this@MainActivity,
                        android.R.layout.simple_spinner_dropdown_item, labels)
                    if (selectedCycle >= 0 && selectedCycle < labels.size) cyclePicker.setSelection(selectedCycle)
                }
                fun renderFrames() {
                    rendering = true
                    frameRows.removeAllViews()
                    val cycle = currentCycle()
                    if (cycle == null) {
                        details.text = "Todavía no hay ciclos UTX. Crea una animación con una textura inicial."
                        duration.isEnabled = false
                        mode.isEnabled = false
                        durationLabel.text = ""
                        rendering = false
                        return
                    }
                    val refs = cycle.getJSONArray("refs")
                    if (selectedFrame !in 0 until refs.length()) selectedFrame = 0
                    for (i in 0 until refs.length()) {
                        val textureIndex = refs.optInt(i, -1)
                        val texture = textures.optJSONObject(textureIndex)
                        val row = LinearLayout(this).apply {
                            orientation = LinearLayout.VERTICAL
                            gravity = Gravity.CENTER_HORIZONTAL
                            setPadding(dp(5), dp(5), dp(5), dp(5))
                            setBackgroundColor(if (i == (if (previewFrame >= 0) previewFrame else selectedFrame))
                                0xFF34465A.toInt() else 0xFF202A36.toInt())
                        }
                        if (texture != null) {
                            val encoded = texture.optString("preview", "")
                            if (encoded.isNotEmpty()) {
                                val bytes = Base64.decode(encoded, Base64.DEFAULT)
                                val bitmap = BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
                                if (bitmap != null) row.addView(ImageView(this).apply {
                                    setImageBitmap(bitmap)
                                    scaleType = ImageView.ScaleType.FIT_CENTER
                                }, LinearLayout.LayoutParams(dp(72), dp(72)))
                            }
                            row.addView(TextView(this).apply {
                                text = if (i == 0) "Primera" else "Imagen ${i + 1}"
                                textSize = 11f
                                setTextColor(0xFFF1F2F4.toInt())
                            })
                            row.setOnClickListener {
                                stopPreview()
                                selectedFrame = i
                                renderFrames()
                            }
                            frameRows.addView(row, LinearLayout.LayoutParams(dp(92), dp(104)).apply {
                                rightMargin = dp(5)
                            })
                        }
                    }
                    val seconds = cycle.optDouble("value", 0.5) * 0.25
                    duration.progress = (seconds * 100.0).toInt().coerceIn(2, 150)
                    duration.isEnabled = true
                    durationLabel.text = "Duración por imagen: ${"%.2f".format(Locale.US, seconds)} s"
                    mode.setSelection(if (cycle.optInt("kind", 1) == 1) 0 else 1)
                    val source = cycle.optInt("sourceIndex", -1)
                    details.text = "${refs.length()} imágenes · ${if (source >= 0) "UTX ${source + 1}" else "sin guardar"} · " +
                        "máximo 16 · todas deben tener las mismas dimensiones"
                    rendering = false
                }
                cyclePicker.onItemSelectedListener = object : android.widget.AdapterView.OnItemSelectedListener {
                    override fun onNothingSelected(parent: android.widget.AdapterView<*>?) {}
                    override fun onItemSelected(parent: android.widget.AdapterView<*>?, view: View?, position: Int, id: Long) {
                        if (position != selectedCycle) {
                            stopPreview()
                            selectedCycle = position
                            selectedFrame = 0
                            renderFrames()
                        }
                    }
                }
                duration.setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                    override fun onStartTrackingTouch(seekBar: SeekBar?) {}
                    override fun onStopTrackingTouch(seekBar: SeekBar?) {}
                    override fun onProgressChanged(seekBar: SeekBar?, progress: Int, fromUser: Boolean) {
                        val cycle = currentCycle() ?: return
                        val safe = progress.coerceIn(2, 150)
                        if (fromUser && !rendering) {
                            cycle.put("value", (safe / 100.0) / 0.25)
                            dirty = true
                            durationLabel.text = "Duración por imagen: ${"%.2f".format(Locale.US, safe / 100.0)} s"
                        }
                    }
                })
                mode.onItemSelectedListener = object : android.widget.AdapterView.OnItemSelectedListener {
                    override fun onNothingSelected(parent: android.widget.AdapterView<*>?) {}
                    override fun onItemSelected(parent: android.widget.AdapterView<*>?, view: View?, position: Int, id: Long) {
                        val cycle = currentCycle() ?: return
                        if (!rendering) {
                            cycle.put("kind", if (position == 0) 1 else 0)
                            dirty = true
                        }
                    }
                }
                val frameActions = LinearLayout(this).apply {
                    orientation = LinearLayout.HORIZONTAL
                    addView(actionButton("◀") {
                        val cycle = currentCycle() ?: return@actionButton
                        val refs = cycle.getJSONArray("refs")
                        if (selectedFrame > 1) {
                            val value = refs.getInt(selectedFrame)
                            refs.put(selectedFrame, refs.getInt(selectedFrame - 1))
                            refs.put(selectedFrame - 1, value)
                            selectedFrame--
                            dirty = true
                            renderFrames()
                        }
                    }, LinearLayout.LayoutParams(dp(48), dp(46)))
                    addView(actionButton("▶") {
                        val cycle = currentCycle() ?: return@actionButton
                        val refs = cycle.getJSONArray("refs")
                        if (selectedFrame in 1 until refs.length() - 1) {
                            val value = refs.getInt(selectedFrame)
                            refs.put(selectedFrame, refs.getInt(selectedFrame + 1))
                            refs.put(selectedFrame + 1, value)
                            selectedFrame++
                            dirty = true
                            renderFrames()
                        }
                    }, LinearLayout.LayoutParams(dp(48), dp(46)))
                    addView(actionButton("Añadir imagen") {
                        val cycle = currentCycle() ?: return@actionButton
                        val refs = cycle.getJSONArray("refs")
                        if (refs.length() >= 16) {
                            showStatus("Una animación admite un máximo de 16 imágenes.")
                            return@actionButton
                        }
                        val first = textures.optJSONObject(refs.optInt(0)) ?: return@actionButton
                        val width = first.optInt("width")
                        val height = first.optInt("height")
                        val candidates = (0 until textures.length()).filter {
                            val item = textures.getJSONObject(it)
                            item.optInt("width") == width && item.optInt("height") == height
                        }
                        val labels = candidates.map {
                            val item = textures.getJSONObject(it)
                            "Textura ${it + 1} · ${item.optInt("width")}×${item.optInt("height")}"
                        }.toTypedArray()
                        AlertDialog.Builder(this@MainActivity)
                            .setTitle("Añadir imagen compatible")
                            .setItems(labels) { _, which ->
                                refs.put(candidates[which])
                                selectedFrame = refs.length() - 1
                                dirty = true
                                renderFrames()
                            }.setNegativeButton("Cancelar", null).show()
                    }, LinearLayout.LayoutParams(0, dp(46), 1f))
                    addView(actionButton("Quitar") {
                        val cycle = currentCycle() ?: return@actionButton
                        val refs = cycle.getJSONArray("refs")
                        if (selectedFrame > 0 && refs.length() > 2) {
                            val updatedRefs = org.json.JSONArray()
                            for (i in 0 until refs.length()) if (i != selectedFrame) updatedRefs.put(refs.getInt(i))
                            cycle.put("refs", updatedRefs)
                            selectedFrame--
                            dirty = true
                            renderFrames()
                        } else {
                            showStatus("La primera imagen es la textura base y el ciclo debe conservar al menos dos imágenes para quitar una.")
                        }
                    }, LinearLayout.LayoutParams(0, dp(46), 1f))
                }
                val cycleActions = LinearLayout(this).apply {
                    orientation = LinearLayout.HORIZONTAL
                    addView(actionButton("Nueva") {
                        if (dirty) {
                            showStatus("Guarda los cambios del ciclo actual antes de crear otro.")
                            return@actionButton
                        }
                        val labels = (0 until textures.length()).map {
                            val item = textures.getJSONObject(it)
                            "Textura ${it + 1} · ${item.optInt("width")}×${item.optInt("height")}"
                        }.toTypedArray()
                        AlertDialog.Builder(this@MainActivity)
                            .setTitle("Textura inicial")
                            .setItems(labels) { _, which ->
                                glView.createTextureAnimation(which) { result ->
                                    showStatus(result)
                                    glView.textureAnimationLibrary { fresh ->
                                        try {
                                            val updatedRoot = org.json.JSONObject(fresh)
                                            val updatedCycles = updatedRoot.getJSONArray("cycles")
                                            cycles.apply {
                                                for (i in length() - 1 downTo 0) remove(i)
                                                for (i in 0 until updatedCycles.length()) put(updatedCycles.getJSONObject(i))
                                            }
                                            selectedCycle = cycles.length() - 1
                                            selectedFrame = 0
                                            refreshCycleLabels()
                                            renderFrames()
                                        } catch (error: Exception) {
                                            showStatus("No se pudo actualizar la lista UTX: ${error.message}")
                                        }
                                    }
                                }
                            }.setNegativeButton("Cancelar", null).show()
                    }, LinearLayout.LayoutParams(0, dp(46), 1f))
                    addView(actionButton("Eliminar") {
                        if (dirty) {
                            showStatus("Guarda los cambios del ciclo actual antes de eliminar una animación.")
                            return@actionButton
                        }
                        val cycle = currentCycle() ?: return@actionButton
                        val source = cycle.optInt("sourceIndex", -1)
                        if (source < 0) {
                            showStatus("Guarda primero la animación nueva.")
                            return@actionButton
                        }
                        glView.deleteTextureAnimation(source) { result ->
                            showStatus(result)
                            glView.textureAnimationLibrary { fresh ->
                                try {
                                    val updated = org.json.JSONObject(fresh).getJSONArray("cycles")
                                    cycles.apply {
                                        for (i in length() - 1 downTo 0) remove(i)
                                        for (i in 0 until updated.length()) put(updated.getJSONObject(i))
                                    }
                                    selectedCycle = (selectedCycle - 1).coerceAtLeast(0)
                                    selectedFrame = 0
                                    refreshCycleLabels()
                                    renderFrames()
                                } catch (error: Exception) {
                                    showStatus("No se pudo actualizar la lista UTX: ${error.message}")
                                }
                            }
                        }
                    }, LinearLayout.LayoutParams(0, dp(46), 1f))
                }
                content.addView(TextView(this).apply {
                    text = "Ciclos UTX"
                    setTextColor(0xFFFFC857.toInt())
                })
                content.addView(cyclePicker)
                content.addView(frameScroll, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(118)))
                previewButton = actionButton("▶ Vista previa") {
                    if (previewPlaying) {
                        stopPreview()
                    } else {
                        val cycle = currentCycle()
                        val refs = cycle?.optJSONArray("refs")
                        if (refs == null || refs.length() < 2) {
                            showStatus("Añade al menos dos imágenes para reproducir la vista previa.")
                        } else {
                            previewPlaying = true
                            previewStep = 0
                            previewFrame = -1
                            previewButton.text = "Ⅱ Pausar vista previa"
                            previewHandler.removeCallbacks(previewTick)
                            previewTick.run()
                        }
                    }
                }
                previewButtonReady = true
                content.addView(previewButton, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(44)))
                content.addView(frameActions)
                content.addView(durationLabel)
                content.addView(duration)
                content.addView(TextView(this).apply {
                    text = "Tipo de animación"
                    setTextColor(0xFFD0D6DE.toInt())
                })
                content.addView(mode)
                content.addView(details)
                content.addView(cycleActions)
                val assignActions = LinearLayout(this).apply {
                    orientation = LinearLayout.HORIZONTAL
                    addView(actionButton("Animar selección") {
                        if (selectedCycle < 0) return@actionButton
                        val cycle = currentCycle() ?: return@actionButton
                        val source = cycle.optInt("sourceIndex", -1)
                        if (dirty || source < 0) {
                            showStatus("Guarda los cambios antes de asignar la animación.")
                            return@actionButton
                        }
                        glView.assignTextureAnimation(source) { showStatus(it) }
                    }, LinearLayout.LayoutParams(0, dp(46), 1f))
                    addView(actionButton("Dejar de animar") {
                        if (dirty) {
                            showStatus("Guarda los cambios del ciclo actual antes de cambiar la asignación.")
                            return@actionButton
                        }
                        glView.unassignTextureAnimation { showStatus(it) }
                    }, LinearLayout.LayoutParams(0, dp(46), 1f))
                }
                content.addView(assignActions)
                refreshCycleLabels()
                renderFrames()
                val dialog = AlertDialog.Builder(this)
                    .setTitle("Animaciones de texturas · Exclusivo BT3")
                    .setView(content)
                    .setNegativeButton("Cerrar", null)
                    .setPositiveButton("Guardar cambios", null)
                    .create()
                dialog.setOnDismissListener { stopPreview() }
                dialog.setOnShowListener {
                    dialog.getButton(AlertDialog.BUTTON_POSITIVE).setOnClickListener {
                        val data = org.json.JSONObject(root.toString())
                        data.put("cycles", cycles)
                        glView.saveTextureAnimations(data.toString()) { result ->
                            showStatus(result)
                            if (!result.startsWith("ERROR:")) dialog.dismiss()
                        }
                    }
                }
                dialog.show()
                dialog.window?.setLayout(dp(560), WindowManager.LayoutParams.WRAP_CONTENT)
            } catch (error: Exception) {
                showStatus("No se pudieron cargar las animaciones UTX: ${error.message}")
            }
        }
    }

    private fun showSpecialTextureLibrary() {
        glView.specialTextureLibrary { payload ->
            try {
                val root = org.json.JSONObject(payload)
                val format = root.optString("format", "BT3")
                val textures = root.getJSONArray("textures")
                if (textures.length() == 0) {
                    showStatus("Este mapa no contiene texturas especiales decodificables.")
                    return@specialTextureLibrary
                }
                val content = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    setPadding(dp(12), dp(8), dp(12), dp(8))
                }
                val details = TextView(this).apply {
                    textSize = 12f
                    setTextColor(0xFFF1F2F4.toInt())
                    setPadding(dp(8), dp(8), dp(8), dp(8))
                }
                val rows = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
                var selected = 0
                fun updateSelection(index: Int) {
                    selected = index
                    val item = textures.getJSONObject(index)
                    details.text = "${item.optString("name")} · entrada ${item.optInt("entry")} · textura ${item.optInt("texture") + 1}\n" +
                        "${item.optInt("width")} × ${item.optInt("height")} px · ${item.optInt("colors")} colores · ${item.optInt("bytes") / 1024} KB" +
                        if (item.optString("error").isEmpty()) "" else "\nVista previa: ${item.optString("error")}"
                    for (i in 0 until rows.childCount) {
                        rows.getChildAt(i).setBackgroundColor(
                            if (i == index) 0xFF34465A.toInt() else 0xFF202A36.toInt()
                        )
                    }
                }
                for (i in 0 until textures.length()) {
                    val item = textures.getJSONObject(i)
                    val row = LinearLayout(this).apply {
                        orientation = LinearLayout.HORIZONTAL
                        gravity = Gravity.CENTER_VERTICAL
                        setPadding(dp(6), dp(5), dp(6), dp(5))
                        setBackgroundColor(if (i == 0) 0xFF34465A.toInt() else 0xFF202A36.toInt())
                    }
                    val encoded = item.optString("preview", "")
                    if (encoded.isNotEmpty()) {
                        val bytes = Base64.decode(encoded, Base64.DEFAULT)
                        val bitmap = BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
                        if (bitmap != null) row.addView(ImageView(this).apply {
                            setImageBitmap(bitmap)
                            scaleType = ImageView.ScaleType.FIT_CENTER
                        }, LinearLayout.LayoutParams(dp(72), dp(72)))
                    }
                    row.addView(TextView(this).apply {
                        text = "${item.optString("name")}\n${item.optInt("width")} × ${item.optInt("height")} px · ${item.optInt("colors")} colores"
                        textSize = 12f
                        setTextColor(0xFFF1F2F4.toInt())
                        setPadding(dp(10), 0, dp(4), 0)
                    }, LinearLayout.LayoutParams(0, dp(72), 1f))
                    row.setOnClickListener { updateSelection(i) }
                    rows.addView(row, LinearLayout.LayoutParams(
                        LinearLayout.LayoutParams.MATCH_PARENT, dp(82)).apply { bottomMargin = dp(4) })
                }
                updateSelection(0)
                val scroll = ScrollView(this).apply { addView(rows) }
                content.addView(scroll, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(300)))
                content.addView(details)
                val actions = LinearLayout(this).apply {
                    orientation = LinearLayout.HORIZONTAL
                    addView(actionButton("Exportar PNG") {
                        val item = textures.getJSONObject(selected)
                        exportSpecialTextureAt(item.optInt("entry"), item.optInt("texture"))
                    }, LinearLayout.LayoutParams(0, dp(48), 1f))
                    addView(actionButton("Reemplazar imagen") {
                        val item = textures.getJSONObject(selected)
                        chooseSpecialTextureReplacement(item.optInt("entry"), item.optInt("texture"))
                    }, LinearLayout.LayoutParams(0, dp(48), 1f))
                    if (format == "TTT") addView(actionButton("Editar medidas/paleta") {
                        val item = textures.getJSONObject(selected)
                        showEditSpecialTextureDialog(
                            item.optInt("entry"), item.optInt("texture"),
                            item.optInt("width"), item.optInt("height"),
                            item.optInt("colors")
                        )
                    }, LinearLayout.LayoutParams(0, dp(48), 1f))
                    addView(actionButton("Eliminar entrada") {
                        val item = textures.getJSONObject(selected)
                        val entry = item.optInt("entry")
                        AlertDialog.Builder(this@MainActivity)
                            .setTitle("Eliminar textura especial")
                            .setMessage("Se eliminará la entrada completa «${item.optString("name")}». Si es Relieve, la operación se rechazará cuando Agua/Lava todavía lo utilice.")
                            .setNegativeButton("Cancelar", null)
                            .setPositiveButton("Eliminar") { _, _ ->
                                glView.deleteSpecialTextureEntry(entry) { result ->
                                    showStatus(result)
                                    if (!result.startsWith("ERROR:")) showSpecialTextureLibrary()
                                }
                            }
                            .show()
                    }, LinearLayout.LayoutParams(0, dp(48), 1f))
                }
                content.addView(actions)
                val dialog = AlertDialog.Builder(this)
                    .setTitle("Texturas especiales · ${textures.length()}")
                    .setView(content)
                    .setNegativeButton("Cerrar", null)
                    .create()
                dialog.show()
                dialog.window?.setLayout(dp(520), WindowManager.LayoutParams.WRAP_CONTENT)
            } catch (error: Exception) {
                showStatus("No se pudieron cargar las texturas especiales: ${error.message}")
            }
        }
    }

    private fun showEditSpecialTextureDialog(
        entryIndex: Int, textureIndex: Int, currentWidth: Int, currentHeight: Int, currentColors: Int
    ) {
        val palettes = when (entryIndex) {
            10 -> intArrayOf(16)
            else -> texturePaletteValues("TTT")
        }
        val width = EditText(this).apply {
            hint = "Ancho"
            setText((if (entryIndex == 20) 64 else currentWidth).toString())
            inputType = InputType.TYPE_CLASS_NUMBER
            setSingleLine(true)
            if (entryIndex == 20) isEnabled = false
        }
        val height = EditText(this).apply {
            hint = "Alto"
            setText((if (entryIndex == 20) 64 else currentHeight).toString())
            inputType = InputType.TYPE_CLASS_NUMBER
            setSingleLine(true)
            if (entryIndex == 20) isEnabled = false
        }
        val palette = Spinner(this).apply {
            adapter = ArrayAdapter(this@MainActivity,
                android.R.layout.simple_spinner_dropdown_item,
                palettes.map { "$it colores" })
            val existing = palettes.indexOf(currentColors)
            setSelection(if (existing >= 0) existing else 0)
        }
        val panel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(20), dp(8), dp(20), dp(8))
            addView(width, LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(48)))
            addView(height, LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(48)))
            addView(TextView(this@MainActivity).apply {
                text = "Paleta"
                textSize = 13f
            })
            addView(palette, LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(48)))
        }
        AlertDialog.Builder(this)
            .setTitle("Editar textura especial")
            .setMessage(when (entryIndex) {
                10 -> "Partículas de ambiente: la paleta está fijada a 16 colores."
                20 -> "La Barrera del mapa conserva sus dimensiones obligatorias de 64×64."
                else -> "Se volverá a codificar la imagen actual con las dimensiones y paleta elegidas."
            })
            .setView(panel)
            .setPositiveButton("Aplicar") { _, _ ->
                val w = width.text.toString().toIntOrNull()
                val h = height.text.toString().toIntOrNull()
                val colors = palettes.getOrElse(palette.selectedItemPosition) { palettes.first() }
                if (w == null || h == null || !validTextureSettings(w, h, colors, "TTT")) {
                    showStatus("Medidas o paleta no admitidas para esta textura especial.")
                } else {
                    glView.editSpecialTextureAt(entryIndex, textureIndex, w, h, colors) { result ->
                        showStatus(result)
                        if (!result.startsWith("ERROR:")) showSpecialTextureLibrary()
                    }
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun chooseSpecialTextureReplacement(entryIndex: Int, textureIndex: Int) {
        pendingSpecialEntry = entryIndex
        pendingSpecialTexture = textureIndex
        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "image/*"
        }
        startActivityForResult(intent, REQUEST_REPLACE_SPECIAL_TEXTURE)
    }

    private fun exportSpecialTextureAt(entryIndex: Int, textureIndex: Int) {
        pendingSpecialEntry = entryIndex
        pendingSpecialTexture = textureIndex
        val intent = Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "image/png"
            putExtra(Intent.EXTRA_TITLE, "textura_especial_${entryIndex}_${textureIndex + 1}.png")
        }
        startActivityForResult(intent, REQUEST_EXPORT_SPECIAL_TEXTURE)
    }

    private fun showObjectTextureLibrary() {
        glView.objectTextureLibrary { payload ->
            try {
                val objects = org.json.JSONObject(payload).getJSONArray("objects")
                if (objects.length() == 0) {
                    showStatus("Este paquete BT3 no contiene objetos animados con texturas.")
                    return@objectTextureLibrary
                }
                val content = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    setPadding(dp(12), dp(8), dp(12), dp(8))
                }
                val labels = ArrayList<String>()
                for (i in 0 until objects.length()) {
                    val item = objects.getJSONObject(i)
                    labels.add("Objeto ${item.optInt("index") + 1}")
                }
                val objectPicker = Spinner(this).apply {
                    adapter = ArrayAdapter(this@MainActivity,
                        android.R.layout.simple_spinner_dropdown_item, labels)
                }
                val details = TextView(this).apply {
                    textSize = 12f
                    setTextColor(0xFFF1F2F4.toInt())
                    setPadding(dp(8), dp(8), dp(8), dp(8))
                }
                val rows = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
                val scroll = ScrollView(this).apply {
                    addView(rows)
                }
                var selectedObject = 0
                var selectedTexture = 0
                fun renderObject(objectIndex: Int) {
                    selectedObject = objectIndex
                    selectedTexture = 0
                    rows.removeAllViews()
                    val textures = objects.getJSONObject(objectIndex).getJSONArray("textures")
                    for (i in 0 until textures.length()) {
                        val texture = textures.getJSONObject(i)
                        val row = LinearLayout(this).apply {
                            orientation = LinearLayout.HORIZONTAL
                            gravity = Gravity.CENTER_VERTICAL
                            setPadding(dp(6), dp(5), dp(6), dp(5))
                            setBackgroundColor(if (i == selectedTexture) 0xFF34465A.toInt() else 0xFF202A36.toInt())
                        }
                        val encoded = texture.optString("preview", "")
                        if (encoded.isNotEmpty()) {
                            val bytes = Base64.decode(encoded, Base64.DEFAULT)
                            val bitmap = BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
                            if (bitmap != null) {
                                row.addView(ImageView(this).apply {
                                    setImageBitmap(bitmap)
                                    scaleType = ImageView.ScaleType.FIT_CENTER
                                }, LinearLayout.LayoutParams(dp(72), dp(72)))
                            }
                        }
                        val label = TextView(this).apply {
                            text = "Textura ${i + 1}\n${texture.optInt("width")} × ${texture.optInt("height")} px · " +
                                "${texture.optInt("colors")} colores · ${texture.optInt("bytes") / 1024} KB"
                            textSize = 12f
                            setTextColor(0xFFF1F2F4.toInt())
                            setPadding(dp(10), 0, dp(4), 0)
                        }
                        row.addView(label, LinearLayout.LayoutParams(0, dp(72), 1f))
                        row.setOnClickListener {
                            selectedTexture = i
                            details.text = "Objeto ${selectedObject + 1} · textura ${selectedTexture + 1}"
                            renderObjectSelection(textures, rows, selectedTexture)
                        }
                        rows.addView(row, LinearLayout.LayoutParams(
                            LinearLayout.LayoutParams.MATCH_PARENT, dp(82)).apply { bottomMargin = dp(4) })
                    }
                    details.text = if (textures.length() == 0) "Este objeto no contiene texturas."
                        else "Objeto ${selectedObject + 1} · textura 1 de ${textures.length()}"
                }
                objectPicker.onItemSelectedListener = object : android.widget.AdapterView.OnItemSelectedListener {
                    override fun onNothingSelected(parent: android.widget.AdapterView<*>?) {}
                    override fun onItemSelected(parent: android.widget.AdapterView<*>?, view: View?, position: Int, id: Long) {
                        renderObject(position)
                    }
                }
                content.addView(objectPicker)
                content.addView(scroll, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(300)))
                content.addView(details)
                val actions = LinearLayout(this).apply {
                    orientation = LinearLayout.HORIZONTAL
                    addView(actionButton("Exportar PNG") {
                        if (selectedTexture >= 0) exportObjectTextureAt(selectedObject, selectedTexture)
                    }, LinearLayout.LayoutParams(0, dp(48), 1f))
                    addView(actionButton("Reemplazar imagen") {
                        if (selectedTexture >= 0) chooseObjectTextureReplacement(selectedObject, selectedTexture)
                    }, LinearLayout.LayoutParams(0, dp(48), 1f))
                }
                content.addView(actions)
                val dialog = AlertDialog.Builder(this)
                    .setTitle("Texturas de objetos animados")
                    .setView(content)
                    .setNegativeButton("Cerrar", null)
                    .create()
                dialog.show()
                dialog.window?.setLayout(dp(520), WindowManager.LayoutParams.WRAP_CONTENT)
            } catch (error: Exception) {
                showStatus("No se pudo cargar las texturas de objetos: ${error.message}")
            }
        }
    }

    private fun renderObjectSelection(
        textures: org.json.JSONArray,
        rows: LinearLayout,
        selectedTexture: Int
    ) {
        for (i in 0 until rows.childCount) {
            rows.getChildAt(i).setBackgroundColor(
                if (i == selectedTexture) 0xFF34465A.toInt() else 0xFF202A36.toInt()
            )
        }
    }

    private fun chooseObjectTextureReplacement(objectIndex: Int, textureIndex: Int) {
        pendingObjectIndex = objectIndex
        pendingObjectTextureIndex = textureIndex
        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "image/*"
        }
        startActivityForResult(intent, REQUEST_REPLACE_OBJECT_TEXTURE)
    }

    private fun exportObjectTextureAt(objectIndex: Int, textureIndex: Int) {
        pendingObjectIndex = objectIndex
        pendingObjectTextureIndex = textureIndex
        val intent = Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "image/png"
            putExtra(Intent.EXTRA_TITLE, "objeto_${objectIndex + 1}_textura_${textureIndex + 1}.png")
        }
        startActivityForResult(intent, REQUEST_EXPORT_OBJECT_TEXTURE)
    }

    private fun textureDescription(item: org.json.JSONObject): String {
        val error = item.optString("error", "")
        val status = if (error.isEmpty()) "" else "\nVista previa no disponible: $error"
        return "Textura ${item.optInt("index") + 1} · ${item.optInt("width")} × ${item.optInt("height")} px · " +
            "${item.optInt("colors")} colores · ${item.optInt("bytes") / 1024} KB · " +
            "usada por ${item.optInt("users")} partes$status"
    }

    private fun chooseTextureReplacement() {
        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "image/*"
        }
        startActivityForResult(intent, if (pendingTextureIndex >= 0) REQUEST_REPLACE_TEXTURE_INDEX else REQUEST_REPLACE_TEXTURE)
    }

    private fun exportSelectedTexture() {
        val intent = Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "image/png"
            putExtra(Intent.EXTRA_TITLE, "textura.png")
        }
        startActivityForResult(intent, REQUEST_EXPORT_TEXTURE)
    }

    private fun exportTextureArchive() {
        val intent = Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "application/zip"
            putExtra(Intent.EXTRA_TITLE, "texturas_mapa.zip")
        }
        startActivityForResult(intent, REQUEST_EXPORT_TEXTURE_ARCHIVE)
    }

    private fun exportTextureAt(index: Int) {
        val intent = Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "image/png"
            putExtra(Intent.EXTRA_TITLE, "textura_${index + 1}.png")
        }
        pendingTextureIndex = index
        startActivityForResult(intent, REQUEST_EXPORT_TEXTURE_INDEX)
    }

    private fun texturePaletteValues(format: String): IntArray =
        if (format == "BT3") intArrayOf(16, 256) else intArrayOf(8, 16, 32, 64, 128, 256)

    private fun validTextureSettings(width: Int, height: Int, colors: Int, format: String): Boolean {
        val allowed = if (format == "BT3")
            setOf(8, 16, 32, 64, 128, 256, 512, 1024)
        else setOf(8, 16, 32, 64, 128, 256, 512)
        if (width !in allowed || height !in allowed || width <= 0 || height <= 0) return false
        val larger = maxOf(width, height)
        val smaller = minOf(width, height)
        if (larger % smaller != 0 || larger / smaller !in setOf(1, 2, 4)) return false
        if (format == "BT3") {
            if (width < 32 || height < 32) return false
            if (colors == 16 && !(width >= 128 && height >= 128 || width == height && width >= 32)) return false
            if (colors == 256 && width < 16) return false
        }
        return colors in texturePaletteValues(format)
    }

    private fun showCreateTextureDialog() {
        glView.textureLibrary { payload ->
            val format = try { org.json.JSONObject(payload).optString("format", "TTT") }
                catch (_: Exception) { "TTT" }
            val palettes = texturePaletteValues(format)
            fun numeric(label: String, value: String): EditText = EditText(this).apply {
                hint = label
                setText(value)
                setSingleLine(true)
                inputType = InputType.TYPE_CLASS_NUMBER
                minHeight = dp(46)
            }
            val maxSize = if (format == "BT3") 1024 else 512
            val width = numeric("Ancho (8–$maxSize)", "256")
            val height = numeric("Alto (8–$maxSize)", "256")
            val palette = Spinner(this).apply {
                adapter = ArrayAdapter(this@MainActivity,
                    android.R.layout.simple_spinner_dropdown_item,
                    palettes.map { "$it colores" })
                setSelection(palettes.indexOf(256).coerceAtLeast(0))
            }
            val panel = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                setPadding(dp(20), dp(8), dp(20), dp(8))
                addView(width)
                addView(height)
                addView(TextView(this@MainActivity).apply { text = "Paleta"; textSize = 13f })
                addView(palette, LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, dp(48)))
            }
            AlertDialog.Builder(this)
                .setTitle("Crear textura")
                .setMessage("La imagen se ajustará al tamaño indicado y se codificará con el formato nativo del mapa.")
                .setView(panel)
                .setPositiveButton("Elegir imagen") { _, _ ->
                    val w = width.text.toString().toIntOrNull()
                    val h = height.text.toString().toIntOrNull()
                    val colors = palettes.getOrElse(palette.selectedItemPosition) { palettes.last() }
                    if (w == null || h == null || !validTextureSettings(w, h, colors, format)) {
                        showStatus("Medidas o paleta no admitidas. Usa proporción 1:1, 1:2 o 1:4 y valores válidos para $format.")
                    } else {
                        pendingNewTextureWidth = w
                        pendingNewTextureHeight = h
                        pendingNewTextureColors = colors
                        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
                            addCategory(Intent.CATEGORY_OPENABLE)
                            type = "image/*"
                        }
                        startActivityForResult(intent, REQUEST_CREATE_TEXTURE)
                    }
                }
                .setNegativeButton("Cancelar", null)
                .show()
        }
    }

    private fun showEditTextureDialog() {
        glView.textureLibrary { payload ->
            try {
                val root = org.json.JSONObject(payload)
                val format = root.optString("format", "TTT")
                val textures = root.getJSONArray("textures")
                glView.selectedTextureIndex { selected ->
                    if (selected !in 0 until textures.length()) {
                        showStatus("Selecciona primero una textura del mapa.")
                        return@selectedTextureIndex
                    }
                    val current = textures.getJSONObject(selected)
                    val width = EditText(this).apply {
                        hint = "Ancho"
                        setText(current.optInt("width").toString())
                        inputType = InputType.TYPE_CLASS_NUMBER
                        setSingleLine(true)
                    }
                    val height = EditText(this).apply {
                        hint = "Alto"
                        setText(current.optInt("height").toString())
                        inputType = InputType.TYPE_CLASS_NUMBER
                        setSingleLine(true)
                    }
                    val palettes = texturePaletteValues(format)
                    val palette = Spinner(this).apply {
                        adapter = ArrayAdapter(this@MainActivity,
                            android.R.layout.simple_spinner_dropdown_item,
                            palettes.map { "$it colores" })
                        val existing = palettes.indexOf(current.optInt("colors"))
                        setSelection(if (existing >= 0) existing else palettes.lastIndex)
                    }
                    val panel = LinearLayout(this).apply {
                        orientation = LinearLayout.VERTICAL
                        setPadding(dp(20), dp(8), dp(20), dp(8))
                        addView(width, LinearLayout.LayoutParams(
                            LinearLayout.LayoutParams.MATCH_PARENT, dp(48)))
                        addView(height, LinearLayout.LayoutParams(
                            LinearLayout.LayoutParams.MATCH_PARENT, dp(48)))
                        addView(TextView(this@MainActivity).apply {
                            text = "Paleta de color"
                            textSize = 13f
                        })
                        addView(palette, LinearLayout.LayoutParams(
                            LinearLayout.LayoutParams.MATCH_PARENT, dp(48)))
                    }
                    AlertDialog.Builder(this)
                        .setTitle("Editar textura ${selected + 1}")
                        .setMessage("Se conservará la imagen actual y se volverá a codificar con las nuevas dimensiones y paleta.")
                        .setView(panel)
                        .setPositiveButton("Aplicar") { _, _ ->
                            val w = width.text.toString().toIntOrNull()
                            val h = height.text.toString().toIntOrNull()
                            val colors = palettes.getOrElse(palette.selectedItemPosition) { palettes.last() }
                            if (w == null || h == null || !validTextureSettings(w, h, colors, format)) {
                                showStatus("Medidas o paleta no admitidas para $format.")
                            } else {
                                glView.editTextureAt(selected, w, h, colors) { result ->
                                    showStatus(result)
                                }
                            }
                        }
                        .setNegativeButton("Cancelar", null)
                        .show()
                }
            } catch (error: Exception) {
                showStatus("No se pudo abrir el editor de textura: ${error.message}")
            }
        }
    }

    private fun showDeleteMultipleTexturesDialog() {
        glView.textureLibrary { payload ->
            try {
                val textures = org.json.JSONObject(payload).getJSONArray("textures")
                if (textures.length() <= 1) {
                    showStatus("El mapa debe conservar al menos una textura.")
                    return@textureLibrary
                }
                val labels = Array(textures.length()) { index -> "Textura ${index + 1}" }
                val checked = BooleanArray(textures.length())
                AlertDialog.Builder(this)
                    .setTitle("Selecciona las texturas que se eliminarán")
                    .setMultiChoiceItems(labels, checked) { _, which, selected ->
                        checked[which] = selected
                    }
                    .setNegativeButton("Cancelar", null)
                    .setPositiveButton("Continuar") { _, _ ->
                        val remove = checked.indices.filter { checked[it] }
                        if (remove.isEmpty()) {
                            showStatus("No seleccionaste texturas.")
                        } else if (remove.size >= textures.length()) {
                            showStatus("Debe quedar al menos una textura.")
                        } else {
                            val candidates = (0 until textures.length()).filter { it !in remove }
                            val replacements = candidates.map { "Textura ${it + 1}" }.toTypedArray()
                            AlertDialog.Builder(this)
                                .setTitle("Textura sustituta")
                                .setMessage("Las referencias de las texturas eliminadas pasarán a esta textura.")
                                .setItems(replacements) { _, which ->
                                    glView.deleteTextures(remove, candidates[which]) { result ->
                                        showStatus(result)
                                    }
                                }
                                .setNegativeButton("Cancelar", null)
                                .show()
                        }
                    }
                    .show()
            } catch (error: Exception) {
                showStatus("No se pudo preparar la eliminación múltiple: ${error.message}")
            }
        }
    }

    private fun showDeleteSelectedTextureDialog() {
        glView.textureLibrary { payload ->
            try {
                val textures = org.json.JSONObject(payload).getJSONArray("textures")
                glView.selectedTextureIndex { selected ->
                    if (textures.length() <= 1) {
                        showStatus("El mapa debe conservar al menos una textura.")
                        return@selectedTextureIndex
                    }
                    val candidates = (0 until textures.length()).filter { it != selected }
                    val labels = candidates.map { "Textura " + (it + 1) }.toTypedArray()
                    AlertDialog.Builder(this)
                        .setTitle("Eliminar textura " + (selected + 1))
                        .setMessage("Las partes que la utilizan pasarán a la textura sustituta.")
                        .setItems(labels) { _, which ->
                            glView.deleteTexture(selected, candidates[which])
                        }
                        .setNegativeButton("Cancelar", null)
                        .show()
                }
            } catch (error: Exception) {
                showStatus("No se pudo preparar la eliminación: " + error.message)
            }
        }
    }

    private fun chooseVisualObj() {
        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "*/*"
        }
        startActivityForResult(intent, REQUEST_IMPORT_VISUAL_OBJ)
    }

    private fun chooseCollisionObj() {
        val intent = Intent(Intent.ACTION_OPEN_DOCUMENT).apply {
            addCategory(Intent.CATEGORY_OPENABLE)
            type = "*/*"
        }
        startActivityForResult(intent, REQUEST_IMPORT_COLLISION_OBJ)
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
        if (resultCode != RESULT_OK) {
            if (requestCode == REQUEST_CRASH_LOG) pendingDiagnosticExport = null
            if (requestCode == REQUEST_REPLACE_TEXTURE_INDEX || requestCode == REQUEST_EXPORT_TEXTURE_INDEX) pendingTextureIndex = -1
            if (requestCode == REQUEST_REPLACE_OBJECT_TEXTURE || requestCode == REQUEST_EXPORT_OBJECT_TEXTURE) {
                pendingObjectIndex = -1
                pendingObjectTextureIndex = -1
            }
            if (requestCode == REQUEST_REPLACE_SPECIAL_TEXTURE || requestCode == REQUEST_EXPORT_SPECIAL_TEXTURE) {
                pendingSpecialEntry = -1
                pendingSpecialTexture = -1
            }
            return
        }
        val uri = data?.data ?: run {
            if (requestCode == REQUEST_CRASH_LOG) pendingDiagnosticExport = null
            return
        }
        when (requestCode) {
            REQUEST_OPEN_MAP -> try {
                writeDiagnostic("INFO", "MAP_LOAD", "Documento SAF seleccionado; copiando archivo")
                val selected = copySelectedFile(uri)
                writeDiagnostic("INFO", "MAP_LOAD", "Copia temporal lista: ${selected.name}, bytes=${selected.length()}")
                showStatus("Abriendo ${selected.name}…")
                glView.openMap(selected.absolutePath)
            } catch (error: Exception) {
                writeDiagnostic("ERROR", "MAP_LOAD", "No se pudo copiar el archivo: ${error.message}")
                showStatus("No se pudo copiar el archivo: ${error.message}")
            }
            REQUEST_CREATE_TEXTURE -> try {
                val selected = copySelectedFile(uri)
                glView.createTexture(selected.absolutePath, pendingNewTextureWidth,
                    pendingNewTextureHeight, pendingNewTextureColors)
            } catch (error: Exception) {
                showStatus("No se pudo crear la textura: " + error.message)
            }
            REQUEST_REPLACE_TEXTURE_INDEX -> try {
                val index = pendingTextureIndex
                pendingTextureIndex = -1
                val selected = copySelectedFile(uri)
                glView.replaceTextureAt(index, selected.absolutePath)
            } catch (error: Exception) {
                showStatus("No se pudo reemplazar la textura: ${error.message}")
            }
            REQUEST_EXPORT_TEXTURE_INDEX -> {
                val index = pendingTextureIndex
                pendingTextureIndex = -1
                val temp = File(cacheDir, "textura_${index + 1}.png")
                glView.exportTextureAt(index, temp.absolutePath) { result ->
                    if (result.startsWith("ERROR:")) showStatus(result.removePrefix("ERROR:"))
                    else try {
                        contentResolver.openOutputStream(uri, "wt").use { output ->
                            requireNotNull(output) { "Android no pudo crear el archivo." }
                            temp.inputStream().use { input -> input.copyTo(output) }
                        }
                        showStatus(result)
                    } catch (error: Exception) {
                        showStatus("No se pudo guardar el PNG: ${error.message}")
                    }
                }
            }
            REQUEST_REPLACE_SPECIAL_TEXTURE -> try {
                val entryIndex = pendingSpecialEntry
                val textureIndex = pendingSpecialTexture
                pendingSpecialEntry = -1
                pendingSpecialTexture = -1
                val selected = copySelectedFile(uri)
                glView.replaceSpecialTextureAt(entryIndex, textureIndex, selected.absolutePath)
            } catch (error: Exception) {
                showStatus("No se pudo reemplazar la textura especial: ${error.message}")
            }
            REQUEST_EXPORT_SPECIAL_TEXTURE -> {
                val entryIndex = pendingSpecialEntry
                val textureIndex = pendingSpecialTexture
                pendingSpecialEntry = -1
                pendingSpecialTexture = -1
                val temp = File(cacheDir, "textura_especial_${entryIndex}_${textureIndex + 1}.png")
                glView.exportSpecialTextureAt(entryIndex, textureIndex, temp.absolutePath) { result ->
                    if (result.startsWith("ERROR:")) showStatus(result.removePrefix("ERROR:"))
                    else try {
                        contentResolver.openOutputStream(uri, "wt").use { output ->
                            requireNotNull(output) { "Android no pudo crear el archivo." }
                            temp.inputStream().use { input -> input.copyTo(output) }
                        }
                        showStatus(result)
                    } catch (error: Exception) {
                        showStatus("No se pudo guardar el PNG especial: ${error.message}")
                    }
                }
            }
            REQUEST_REPLACE_OBJECT_TEXTURE -> try {
                val objectIndex = pendingObjectIndex
                val textureIndex = pendingObjectTextureIndex
                pendingObjectIndex = -1
                pendingObjectTextureIndex = -1
                val selected = copySelectedFile(uri)
                glView.replaceObjectTextureAt(objectIndex, textureIndex, selected.absolutePath)
            } catch (error: Exception) {
                showStatus("No se pudo reemplazar la textura del objeto: ${error.message}")
            }
            REQUEST_EXPORT_OBJECT_TEXTURE -> {
                val objectIndex = pendingObjectIndex
                val textureIndex = pendingObjectTextureIndex
                pendingObjectIndex = -1
                pendingObjectTextureIndex = -1
                val temp = File(cacheDir, "objeto_${objectIndex + 1}_textura_${textureIndex + 1}.png")
                glView.exportObjectTextureAt(objectIndex, textureIndex, temp.absolutePath) { result ->
                    if (result.startsWith("ERROR:")) showStatus(result.removePrefix("ERROR:"))
                    else try {
                        contentResolver.openOutputStream(uri, "wt").use { output ->
                            requireNotNull(output) { "Android no pudo crear el archivo." }
                            temp.inputStream().use { input -> input.copyTo(output) }
                        }
                        showStatus(result)
                    } catch (error: Exception) {
                        showStatus("No se pudo guardar el PNG del objeto: ${error.message}")
                    }
                }
            }
            REQUEST_REPLACE_TEXTURE -> try {
                val selected = copySelectedFile(uri)
                glView.replaceSelectedTexture(selected.absolutePath)
            } catch (error: Exception) {
                showStatus("No se pudo reemplazar la textura: ${error.message}")
            }
            REQUEST_EXPORT_TEXTURE_ARCHIVE -> {
                val temp = File(cacheDir, "texturas_mapa.zip")
                glView.exportTextureArchive(temp.absolutePath) { result ->
                    if (result.startsWith("ERROR:")) {
                        showStatus(result.removePrefix("ERROR:"))
                    } else try {
                        contentResolver.openOutputStream(uri, "wt").use { output ->
                            requireNotNull(output) { "Android no pudo crear el archivo." }
                            temp.inputStream().use { input -> input.copyTo(output) }
                        }
                        showStatus(result)
                    } catch (error: Exception) {
                        showStatus("No se pudo guardar el ZIP: ${error.message}")
                    }
                }
            }
            REQUEST_EXPORT_TEXTURE -> {
                val temp = File(cacheDir, "textura_exportada.png")
                glView.exportSelectedTexture(temp.absolutePath) { result ->
                    if (result.startsWith("ERROR:")) {
                        showStatus(result.removePrefix("ERROR:"))
                    } else try {
                        contentResolver.openOutputStream(uri, "wt").use { output ->
                            requireNotNull(output) { "Android no pudo crear el archivo." }
                            temp.inputStream().use { input -> input.copyTo(output) }
                        }
                        showStatus(result)
                    } catch (error: Exception) {
                        showStatus("No se pudo guardar la textura: ${error.message}")
                    }
                }
            }
            REQUEST_IMPORT_VISUAL_OBJ -> try {
                val selected = copySelectedFile(uri)
                glView.importVisualObj(selected.absolutePath)
            } catch (error: Exception) {
                showStatus("No se pudo importar la geometría OBJ: ${error.message}")
            }
            REQUEST_IMPORT_COLLISION_OBJ -> try {
                val selected = copySelectedFile(uri)
                glView.importCollisionObj(selected.absolutePath)
            } catch (error: Exception) {
                showStatus("No se pudo importar el OBJ: ${error.message}")
            }
            REQUEST_CRASH_LOG -> {
                val exportContent = pendingDiagnosticExport ?: run {
                    val crashFile = File(filesDir, "diagnostics/last-crash.txt")
                    if (crashFile.isFile) crashFile.readText() else "Sin informe de fallos."
                }
                pendingDiagnosticExport = null
                try {
                    contentResolver.openOutputStream(uri, "wt").use { output ->
                        requireNotNull(output) { "Android no pudo crear el archivo." }
                        output.write(exportContent.toByteArray(Charsets.UTF_8))
                    }
                    writeDiagnostic("INFO", "DIAGNOSTICS", "Registro completo exportado")
                    showStatus("Registro guardado correctamente.")
                } catch (error: Exception) {
                    writeDiagnostic("ERROR", "DIAGNOSTICS", "No se pudo exportar el registro: ${error.message}")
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
                        writeDiagnostic("INFO", "MAP_EXPORT", "Archivo PAK guardado mediante SAF: ${temp.length()} bytes")
                        showStatus("Exportación completada.")
                    } catch (error: Exception) {
                        writeDiagnostic("ERROR", "MAP_EXPORT", "Falló escritura SAF: ${error.message}")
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
        val sessionFile = File(filesDir, "diagnostics/editor-session.log")
        val pythonFile = File(filesDir, "diagnostics/renderer-python.log")
        val sections = listOf(
            "=== EVENTOS ANDROID / ACCIONES ===" to sessionFile,
            "=== DIAGNÓSTICO PYTHON / RENDERER ===" to pythonFile,
            "=== ÚLTIMO CRASH ===" to crashFile
        )
        val content = sections.joinToString("\n\n") { (heading, file) ->
            "$heading\n" + if (file.isFile) file.readText() else "(sin eventos)"
        }
        AlertDialog.Builder(this)
            .setTitle("Registro de diagnóstico")
            .setMessage(content.takeLast(24000))
            .setPositiveButton("Cerrar", null)
            .setNeutralButton("Acciones") { _, _ -> showCrashLogActions(content, crashFile, sessionFile, pythonFile) }
            .show()
    }


    private fun showCrashLogActions(content: String, crashFile: File, sessionFile: File, pythonFile: File) {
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
                            putExtra(Intent.EXTRA_SUBJECT, "Tenkaichi Map Editor - diagnóstico")
                            putExtra(Intent.EXTRA_TEXT, content)
                        }
                        startActivity(Intent.createChooser(send, "Compartir registro"))
                    }
                    2 -> {
                        val save = Intent(Intent.ACTION_CREATE_DOCUMENT).apply {
                            addCategory(Intent.CATEGORY_OPENABLE)
                            type = "text/plain"
                            putExtra(Intent.EXTRA_TITLE, "tenkaichi-editor-diagnostics.txt")
                        }
                        pendingDiagnosticExport = content
                        startActivityForResult(save, REQUEST_CRASH_LOG)
                    }
                    3 -> {
                        crashFile.delete()
                        sessionFile.delete()
                        pythonFile.delete()
                        writeDiagnostic("INFO", "DIAGNOSTICS", "Registros anteriores borrados por el usuario")
                        showStatus("Registros de diagnóstico eliminados.")
                    }
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun writeDiagnostic(level: String, category: String, message: String) {
        try {
            val file = File(filesDir, "diagnostics/editor-session.log")
            val stamp = SimpleDateFormat("yyyy-MM-dd HH:mm:ss.SSS Z", Locale.US).format(Date())
            val safe = message.replace("\r", "").replace("\n", "\n    ")
            synchronized(diagnosticLock) {
                file.parentFile?.mkdirs()
                file.appendText("[$stamp] [$level] [$category] $safe\n", Charsets.UTF_8)
                if (file.length() > 1_500_000L) {
                    val tail = file.readBytes().takeLast(1_000_000).toByteArray()
                    file.writeBytes(tail)
                }
            }
        } catch (_: Exception) {
            // El registro no debe bloquear la interfaz ni el visor.
        }
    }

    private fun showStatus(message: String) {
        runOnUiThread { if (::status.isInitialized) status.text = message }
    }

    private fun showUVCanvas() {
        glView.fetchUVPayload { payload ->
            if (payload.startsWith("ERROR:")) {
                showStatus(payload.removePrefix("ERROR:"))
                return@fetchUVPayload
            }
            try {
                val root = org.json.JSONObject(payload)
                fun makeView(data: org.json.JSONObject): UVEditorView {
                    val bytes = android.util.Base64.decode(data.getString("image"), android.util.Base64.DEFAULT)
                    val bitmap = android.graphics.BitmapFactory.decodeByteArray(bytes, 0, bytes.size)
                        ?: throw IllegalStateException("No se pudo decodificar la textura UV.")
                    val pointsJson = data.getJSONArray("points")
                    val points = ArrayList<android.graphics.PointF>(pointsJson.length())
                    for (i in 0 until pointsJson.length()) {
                        val point = pointsJson.getJSONArray(i)
                        points.add(android.graphics.PointF(point.getDouble(0).toFloat(), point.getDouble(1).toFloat()))
                    }
                    val edgeJson = data.getJSONArray("edges")
                    val edges = ArrayList<Pair<Int, Int>>(edgeJson.length())
                    for (i in 0 until edgeJson.length()) {
                        val edge = edgeJson.getJSONArray(i)
                        edges.add(edge.getInt(0) to edge.getInt(1))
                    }
                    return UVEditorView(this, bitmap, points, edges)
                }
                val canvasView = makeView(root)
                val info = TextView(this).apply {
                    text = "Parte ${root.getInt("part") + 1} · Textura ${root.getInt("texture") + 1} · ${root.getInt("width")}×${root.getInt("height")} · ${root.getString("format")}"
                    setTextColor(0xFFE6EAF0.toInt())
                    textSize = 12f
                    setPadding(dp(12), dp(8), dp(12), dp(8))
                }
                val actions = LinearLayout(this).apply {
                    orientation = LinearLayout.HORIZONTAL
                    setPadding(dp(6), dp(4), dp(6), dp(4))
                }
                fun reload(method: String) {
                    glView.uvHistoryAction(method) { updated ->
                        if (updated.startsWith("ERROR:")) showStatus(updated.removePrefix("ERROR:"))
                        else try {
                            val next = org.json.JSONObject(updated)
                            val replacement = makeView(next)
                            canvasView.replaceData(replacement.bitmap, replacement.points, replacement.edges)
                            info.text = "Parte ${next.getInt("part") + 1} · Textura ${next.getInt("texture") + 1} · ${next.getInt("width")}×${next.getInt("height")} · ${next.getString("format")}"
                        } catch (error: Exception) { showStatus("Lienzo UV: ${error.message}") }
                    }
                }
                actions.addView(actionButton("Deshacer") { if (!canvasView.undo()) reload("uv_editor_undo") }, LinearLayout.LayoutParams(0, dp(46), 1f))
                actions.addView(actionButton("Rehacer") { if (!canvasView.redo()) reload("uv_editor_redo") }, LinearLayout.LayoutParams(0, dp(46), 1f))
                actions.addView(actionButton("Encuadrar") { canvasView.frameAll() }, LinearLayout.LayoutParams(0, dp(46), 1f))
                lateinit var boxButton: Button
                boxButton = actionButton("Recuadro: OFF") {
                    val active = canvasView.toggleBoxSelectMode()
                    boxButton.text = if (active) "Recuadro: ON" else "Recuadro: OFF"
                }
                actions.addView(boxButton, LinearLayout.LayoutParams(0, dp(46), 1f))
                actions.addView(actionButton("Limpiar selección") { canvasView.clearSelection() }, LinearLayout.LayoutParams(0, dp(46), 1f))
                val content = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    setBackgroundColor(0xFF15191F.toInt())
                    addView(info)
                    addView(canvasView, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f))
                    addView(actions)
                }
                val dialog = AlertDialog.Builder(this)
                    .setTitle("Editor UV · lienzo táctil")
                    .setView(content)
                    .setPositiveButton("Aplicar", null)
                    .setNegativeButton("Cerrar", null)
                    .create()
                dialog.setOnShowListener {
                    dialog.getButton(AlertDialog.BUTTON_POSITIVE).setOnClickListener {
                        glView.saveUVPoints(canvasView.pointsJson()) { saved ->
                            if (saved.startsWith("ERROR:")) showStatus(saved.removePrefix("ERROR:"))
                            else {
                                try {
                                    val next = org.json.JSONObject(saved)
                                    val replacement = makeView(next)
                                    canvasView.replaceData(replacement.bitmap, replacement.points, replacement.edges)
                                    info.text = "UV aplicadas · ${next.getInt("width")}×${next.getInt("height")}"
                                    showStatus("Coordenadas UV aplicadas al mapa.")
                                } catch (error: Exception) { showStatus("Aplicación UV: ${error.message}") }
                            }
                        }
                    }
                }
                dialog.show()
                dialog.window?.setLayout(
                    (resources.displayMetrics.widthPixels * 0.92f).toInt(),
                    (resources.displayMetrics.heightPixels * 0.88f).toInt()
                )
            } catch (error: Exception) {
                showStatus("No se pudo abrir el lienzo UV: ${error.message}")
            }
        }
    }

    private fun showUVTransformDialog(mode: String) {
        val first = EditText(this).apply {
            inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL or
                InputType.TYPE_NUMBER_FLAG_SIGNED
            setSingleLine(true)
            hint = if (mode == "move") "Desplazamiento U (píxeles)" else
                if (mode == "scale") "Escala U (ej. 1.0)" else "Grados"
            setText(if (mode == "scale") "1.0" else "0")
        }
        val second = EditText(this).apply {
            inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL or
                InputType.TYPE_NUMBER_FLAG_SIGNED
            setSingleLine(true)
            hint = if (mode == "move") "Desplazamiento V (píxeles)" else "Escala V (ej. 1.0)"
            setText(if (mode == "scale") "1.0" else "0")
        }
        val panel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(20), dp(8), dp(20), dp(4))
            addView(first, LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(52)).apply { bottomMargin = dp(6) })
            if (mode != "rotate") addView(second, LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(52)))
        }
        AlertDialog.Builder(this)
            .setTitle(when (mode) {
                "move" -> "Mover coordenadas UV"
                "scale" -> "Escalar coordenadas UV"
                else -> "Rotar coordenadas UV"
            })
            .setMessage("Se editarán las UV de la parte activa. En BT3 los valores se guardan como flotantes; en TTT se convierten al formato UV de 16 bits.")
            .setView(panel)
            .setPositiveButton("Aplicar") { _, _ ->
                val x = first.text.toString().toFloatOrNull()
                val y = if (mode == "rotate") 0f else second.text.toString().toFloatOrNull()
                if (x == null || y == null) {
                    showStatus("Introduce valores numéricos válidos.")
                } else {
                    glView.transformSelectedUV(mode, x, y)
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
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
        private const val REQUEST_IMPORT_COLLISION_OBJ = 4105
        private const val REQUEST_REPLACE_TEXTURE = 4106
        private const val REQUEST_EXPORT_TEXTURE = 4107
        private const val REQUEST_IMPORT_VISUAL_OBJ = 4108
        private const val REQUEST_CREATE_TEXTURE = 4109
        private const val REQUEST_EXPORT_TEXTURE_ARCHIVE = 4110
        private const val REQUEST_REPLACE_TEXTURE_INDEX = 4111
        private const val REQUEST_EXPORT_TEXTURE_INDEX = 4112
        private const val REQUEST_REPLACE_OBJECT_TEXTURE = 4113
        private const val REQUEST_EXPORT_OBJECT_TEXTURE = 4114
        private const val REQUEST_REPLACE_SPECIAL_TEXTURE = 4115
        private const val REQUEST_EXPORT_SPECIAL_TEXTURE = 4116
    }
}

private class ZoneGridView(
    context: Context,
    private val zoneColors: IntArray,
    private val zoneMask: Array<BooleanArray>,
    private val area: IntArray,
    private val reference: android.graphics.Bitmap?,
    private val worldBounds: FloatArray?,
    private val onCommit: (Array<IntArray>) -> Unit
) : View(context) {
    var grid: Array<IntArray> = Array(64) { IntArray(64) }
        private set
    var selectedValue = 0
    var brushSize = 1
    var showZones = true
        set(value) { field = value; invalidate() }
    var showOutline = false
        set(value) { field = value; invalidate() }
    var showGrid = true
        set(value) { field = value; invalidate() }
    var showReference = true
        set(value) { field = value; invalidate() }
    var zoneOpacity = 1f
        set(value) { field = value.coerceIn(0.1f, 1f); invalidate() }
    private val fill = android.graphics.Paint().apply { style = android.graphics.Paint.Style.FILL; isAntiAlias = false }
    private val bitmapPaint = android.graphics.Paint().apply { isFilterBitmap = true; alpha = 220 }
    private val line = android.graphics.Paint().apply { style = android.graphics.Paint.Style.STROKE; strokeWidth = 1f; isAntiAlias = false }
    private var dirty = false
    private var cell = 1f
    private var originX = 0f
    private var originY = 0f
    private var zoom = 1f
    private var panX = 0f
    private var panY = 0f
    private var lastX = 0f
    private var lastY = 0f
    private var lastSpan = 0f
    private var multiTouch = false
    private val areaCol get() = area.getOrElse(0) { 0 }.coerceIn(0, 63)
    private val areaRow get() = area.getOrElse(1) { 0 }.coerceIn(0, 63)
    private val areaWidth get() = area.getOrElse(2) { 64 }.coerceIn(1, 64 - areaCol)
    private val areaHeight get() = area.getOrElse(3) { 64 }.coerceIn(1, 64 - areaRow)

    fun setGrid(source: org.json.JSONArray) {
        grid = Array(64) { row ->
            val values = source.getJSONArray(row)
            IntArray(64) { col -> values.getInt(col).coerceIn(0, 15) }
        }
        invalidate()
    }

    private fun layoutGrid() {
        val base = kotlin.math.min(
            (width.toFloat() - dp(16)).coerceAtLeast(1f) / areaWidth,
            (height.toFloat() - dp(16)).coerceAtLeast(1f) / areaHeight
        )
        cell = base * zoom
        originX = (width.toFloat() - cell * areaWidth) * 0.5f + panX
        originY = (height.toFloat() - cell * areaHeight) * 0.5f + panY
    }

    private fun dp(value: Int): Float = value * resources.displayMetrics.density

    override fun onDraw(canvas: android.graphics.Canvas) {
        super.onDraw(canvas)
        layoutGrid()
        canvas.drawColor(0xFF141518.toInt())
        val right = originX + cell * areaWidth
        val bottom = originY + cell * areaHeight
        val clip = android.graphics.RectF(originX, originY, right, bottom)
        val save = canvas.save()
        canvas.clipRect(clip)
        if (showReference && reference != null && worldBounds != null && worldBounds.size >= 4) {
            val left = originX + (worldBounds[0] / 100f - areaCol) * cell
            val imageRight = originX + (worldBounds[2] / 100f - areaCol) * cell
            val top = originY + (64f - worldBounds[3] / 100f - areaRow) * cell
            val imageBottom = originY + (64f - worldBounds[1] / 100f - areaRow) * cell
            bitmapPaint.alpha = 220
            canvas.drawBitmap(reference, null,
                android.graphics.RectF(left, top, imageRight, imageBottom), bitmapPaint)
        }
        if (showZones) {
            fill.alpha = (zoneOpacity * 255f).toInt()
            for (row in areaRow until areaRow + areaHeight) for (col in areaCol until areaCol + areaWidth) {
                if (!zoneMask[row][col]) continue
                fill.color = zoneColors.getOrElse(grid[row][col]) { 0xFFFF00FF.toInt() }
                val left = originX + (col - areaCol) * cell
                val top = originY + (row - areaRow) * cell
                canvas.drawRect(left, top, left + cell + 0.5f, top + cell + 0.5f, fill)
            }
            fill.alpha = 255
        }
        if (showOutline) {
            line.color = 0xFFFFFFFF.toInt()
            line.strokeWidth = kotlin.math.max(1f, cell * 0.12f)
            for (row in areaRow until areaRow + areaHeight) for (col in areaCol until areaCol + areaWidth) {
                if (!zoneMask[row][col]) continue
                val value = grid[row][col]
                val left = originX + (col - areaCol) * cell
                val top = originY + (row - areaRow) * cell
                if (col == 0 || !zoneMask[row][col - 1] || grid[row][col - 1] != value) canvas.drawLine(left, top, left, top + cell, line)
                if (col == 63 || !zoneMask[row][col + 1] || grid[row][col + 1] != value) canvas.drawLine(left + cell, top, left + cell, top + cell, line)
                if (row == 0 || !zoneMask[row - 1][col] || grid[row - 1][col] != value) canvas.drawLine(left, top, left + cell, top, line)
                if (row == 63 || !zoneMask[row + 1][col] || grid[row + 1][col] != value) canvas.drawLine(left, top + cell, left + cell, top + cell, line)
            }
        }
        if (showGrid && cell >= 4f) {
            line.color = 0x55FFFFFF
            line.strokeWidth = 1f
            for (i in 0..areaWidth) {
                val x = originX + i * cell
                canvas.drawLine(x, originY, x, bottom, line)
            }
            for (i in 0..areaHeight) {
                val y = originY + i * cell
                canvas.drawLine(originX, y, right, y, line)
            }
        }
        canvas.restoreToCount(save)
        line.color = 0xFFFFC857.toInt()
        line.strokeWidth = 2f
        canvas.drawRect(clip, line)
    }

    private fun cellAt(x: Float, y: Float): Pair<Int, Int>? {
        if (cell <= 0f || x < originX || y < originY ||
            x >= originX + cell * areaWidth || y >= originY + cell * areaHeight) return null
        val col = areaCol + ((x - originX) / cell).toInt()
        val row = areaRow + ((y - originY) / cell).toInt()
        if (row !in 0..63 || col !in 0..63 || !zoneMask[row][col]) return null
        return col to row
    }

    private fun paintAt(x: Float, y: Float) {
        val cellPos = cellAt(x, y) ?: return
        val col = cellPos.first
        val row = cellPos.second
        val low = (brushSize - 1) / 2
        val high = brushSize / 2
        for (r in (row - low)..(row + high)) for (c in (col - low)..(col + high)) {
            if (r in 0..63 && c in 0..63 && zoneMask[r][c] && grid[r][c] != selectedValue) {
                grid[r][c] = selectedValue
                dirty = true
            }
        }
        invalidate()
    }

    private fun span(event: MotionEvent): Float {
        if (event.pointerCount < 2) return 0f
        val dx = event.getX(0) - event.getX(1)
        val dy = event.getY(0) - event.getY(1)
        return kotlin.math.sqrt(dx * dx + dy * dy)
    }

    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                multiTouch = false
                dirty = false
                lastX = event.x
                lastY = event.y
                paintAt(event.x, event.y)
                return true
            }
            MotionEvent.ACTION_POINTER_DOWN -> {
                multiTouch = true
                lastSpan = span(event)
                lastX = (event.getX(0) + event.getX(1)) * 0.5f
                lastY = (event.getY(0) + event.getY(1)) * 0.5f
                return true
            }
            MotionEvent.ACTION_MOVE -> {
                if (event.pointerCount >= 2) {
                    multiTouch = true
                    val currentSpan = span(event)
                    val centerX = (event.getX(0) + event.getX(1)) * 0.5f
                    val centerY = (event.getY(0) + event.getY(1)) * 0.5f
                    if (lastSpan > 0f && currentSpan > 0f) {
                        val nextZoom = (zoom * (currentSpan / lastSpan)).coerceIn(0.5f, 24f)
                        val ratio = nextZoom / zoom
                        val baseCell = cell / zoom
                        val oldLeft = (width - cell * areaWidth) * 0.5f + panX
                        val oldTop = (height - cell * areaHeight) * 0.5f + panY
                        val nextCell = baseCell * nextZoom
                        val nextLeft = (width - nextCell * areaWidth) * 0.5f
                        val nextTop = (height - nextCell * areaHeight) * 0.5f
                        panX = centerX - (centerX - oldLeft) * ratio - nextLeft
                        panY = centerY - (centerY - oldTop) * ratio - nextTop
                        zoom = nextZoom
                    }
                    panX = (panX + centerX - lastX).coerceIn(-width * 4f, width * 4f)
                    panY = (panY + centerY - lastY).coerceIn(-height * 4f, height * 4f)
                    lastSpan = currentSpan
                    lastX = centerX
                    lastY = centerY
                    invalidate()
                } else if (!multiTouch) {
                    paintAt(event.x, event.y)
                }
                return true
            }
            MotionEvent.ACTION_POINTER_UP -> {
                lastSpan = 0f
                return true
            }
            MotionEvent.ACTION_UP -> {
                if (!multiTouch && dirty) onCommit(Array(64) { grid[it].copyOf() })
                dirty = false
                multiTouch = false
                performClick()
                return true
            }
            MotionEvent.ACTION_CANCEL -> {
                dirty = false
                multiTouch = false
                return true
            }
        }
        return true
    }

    override fun performClick(): Boolean {
        super.performClick()
        return true
    }
}

class MapGLSurfaceView(
    activity: Activity,
    private val python: PyObject,
    private val report: (String) -> Unit,
    private val diagnostic: (String, String, String) -> Unit,
    private val onTouchModeConsumed: () -> Unit
) : GLSurfaceView(activity) {
    private var lastDrawErrorSignature = ""
    private var lastDrawErrorAt = 0L
    @Volatile private var touchMode: String = "none"
    @Volatile private var cameraLocked: Boolean = false
    @Volatile private var vertexEditorSnapActive: Boolean = false
    fun setTouchMode(mode: String) {
        if (touchMode != mode) diagnostic("INFO", "INPUT_MODE", "Modo táctil: $touchMode -> $mode")
        touchMode = mode
    }
    fun setCameraLocked(locked: Boolean) {
        if (cameraLocked != locked) diagnostic("INFO", "CAMERA", if (locked) "Cámara bloqueada" else "Cámara desbloqueada")
        cameraLocked = locked
    }
    fun setTransformMode(mode: String) {
        queueEvent {
            try { report(callPython("set_transform_mode", mode).toString()) }
            catch (error: Exception) { report("Edición: ${error.message}") }
        }
        touchMode = if (mode == "none") "none" else "gizmo:$mode"
    }
    fun clearSelection() = queuePython("clear_selection")

    private var previousX = 0f
    private var previousY = 0f
    private var previousPinch = 0f
    // Tras terminar un gesto multitáctil no reinterpretar el dedo restante
    // como un nuevo giro: evita saltos de cámara al levantar un dedo.
    private var suppressCameraUntilNextDown = false
    private var downX = 0f
    private var downY = 0f
    private var moved = false
    private var touchStartedAt = 0L
    private var touchStartMode = "none"
    private var gestureKind = "tap"
    private var gestureMaxPointers = 1
    private var gestureMaxDistance = 0.0
    private var lightGizmoAxis = -1

    init {
        setEGLContextClientVersion(3)
        preserveEGLContextOnPause = true
        setRenderer(object : GLSurfaceView.Renderer {
            override fun onSurfaceCreated(
                gl: javax.microedition.khronos.opengles.GL10?,
                config: javax.microedition.khronos.egl.EGLConfig?
            ) {
                diagnostic("INFO", "GLES", "Contexto EGL creado; inicializando renderer GLES 3.0")
                try {
                    val result = callPython("surface_created").toString()
                    diagnostic("INFO", "GLES", "Renderer inicializado: $result")
                    report(result)
                } catch (error: Exception) {
                    val trace = StringWriter()
                    error.printStackTrace(PrintWriter(trace))
                    diagnostic("ERROR", "GLES", "Fallo al iniciar OpenGL ES 3.0: ${error.message}\n$trace")
                    report("Error al iniciar OpenGL ES 3.0: ${error.message}")
                }
            }

            override fun onSurfaceChanged(
                gl: javax.microedition.khronos.opengles.GL10?,
                width: Int, height: Int
            ) {
                diagnostic("INFO", "GLES", "Cambio de superficie: ${width}x${height}")
                try { callPython("surface_changed", width, height) }
                catch (error: Exception) {
                    val trace = StringWriter()
                    error.printStackTrace(PrintWriter(trace))
                    diagnostic("ERROR", "GLES", "Error al cambiar viewport: ${error.message}\n$trace")
                    report("Error al cambiar el visor: ${error.message}")
                }
            }

            override fun onDrawFrame(gl: javax.microedition.khronos.opengles.GL10?) {
                try {
                    callPython("draw_frame")
                    lastDrawErrorSignature = ""
                } catch (error: Exception) {
                    val signature = "${error.javaClass.name}:${error.message}"
                    val now = android.os.SystemClock.elapsedRealtime()
                    if (signature != lastDrawErrorSignature || now - lastDrawErrorAt >= 5000L) {
                        val trace = StringWriter()
                        error.printStackTrace(PrintWriter(trace))
                        diagnostic("ERROR", "GLES", "Excepción en onDrawFrame: $signature\n$trace")
                        report("Error de renderizado: ${error.message}")
                        lastDrawErrorSignature = signature
                        lastDrawErrorAt = now
                    }
                }
            }
        })
        renderMode = RENDERMODE_CONTINUOUSLY
    }

    fun openMap(path: String) {
        queueEvent {
            val started = android.os.SystemClock.elapsedRealtime()
            diagnostic("INFO", "MAP_LOAD", "Inicio de carga de mapa: ${File(path).name}, bytes=${File(path).length()}")
            try {
                val result = callPython("open_map", path).toString()
                diagnostic("INFO", "MAP_LOAD", "Carga de mapa terminada en ${android.os.SystemClock.elapsedRealtime() - started} ms: $result")
                report(result)
            } catch (error: Exception) {
                val trace = StringWriter()
                error.printStackTrace(PrintWriter(trace))
                diagnostic("ERROR", "MAP_LOAD", "Falló open_map: ${error.message}\n$trace")
                report("No se pudo abrir el mapa: ${error.message}")
            }
        }
    }

    fun resetCamera() = queuePython("reset_camera")
    fun toggleGrid() = queuePython("toggle_grid")
    fun toggleCollision() = queuePython("toggle_collision")
    fun clearCollision() = queuePython("clear_collision")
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
                report(callPython("transform_selected", mode, x, y, z).toString())
            } catch (error: Exception) {
                report("No se pudo transformar la parte: ${error.message}")
            }
        }
    }
    fun toggleSelectedVisibility() = queuePython("toggle_selected_visibility")
    fun duplicateSelected() = queuePython("duplicate_selected")

    fun showVisualReductionDialog() {
        val field = EditText(context).apply {
            inputType = InputType.TYPE_CLASS_NUMBER
            setText("50")
            hint = "Porcentaje restante (1–100)"
        }
        AlertDialog.Builder(context)
            .setTitle("Reducir geometría visual")
            .setMessage("Porcentaje de triángulos que se conservará en las partes seleccionadas.")
            .setView(field)
            .setPositiveButton("Reducir") { _, _ ->
                val percent = field.text.toString().toIntOrNull()
                if (percent == null || percent !in 1..100) report("Introduce un porcentaje entre 1 y 100.")
                else queueEvent {
                    try { report(callPython("reduce_selected_geometry", percent).toString()) }
                    catch (error: Exception) { report("Reducción de geometría: ${error.message}") }
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    fun importVisualObj(path: String) {
        val scale = EditText(context).apply {
            inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL
            setText("1")
            hint = "Escala"
        }
        AlertDialog.Builder(context).setTitle("Escala del OBJ").setView(scale)
            .setPositiveButton("Orientación") { _, _ ->
                val factor = scale.text.toString().toFloatOrNull()
                if (factor == null || factor <= 0f) report("La escala debe ser mayor que cero.")
                else AlertDialog.Builder(context).setTitle("Eje vertical del OBJ")
                    .setItems(arrayOf("Y arriba (conversión habitual)", "Z arriba (conservar ejes)")) { _, axis ->
                        queueEvent {
                            try { report(callPython("import_visual_obj", path, factor.toDouble(), if (axis == 0) "Y" else "Z").toString()) }
                            catch (error: Exception) { report("Importación OBJ visual: ${error.message}") }
                        }
                    }.setNegativeButton("Cancelar", null).show()
            }.setNegativeButton("Cancelar", null).show()
    }

    fun reflectSelected(axis: String) = queuePythonArg("reflect_selected", axis)

    fun editSelectedVertex(vertex: Int, x: Float, y: Float, z: Float) {
        queueEvent {
            try {
                report(callPython("edit_selected_vertex", vertex, x, y, z).toString())
            } catch (error: Exception) {
                report("Vértice: ${error.message}")
            }
        }
    }

    fun setPaintMode(active: Boolean) {
        val wasPainting = touchMode == "paint"
        touchMode = if (active) "paint" else "none"
        if (wasPainting && !active) {
            queueEvent {
                try {
                    val result = callPython("end_paint_stroke").toString()
                    if (result.isNotBlank()) report(result)
                } catch (error: Exception) {
                    report("Pincel: ${error.message}")
                }
            }
        }
    }

    fun configurePaintBrush(
        red: Int, green: Int, blue: Int,
        radius: Int, force: Int, mode: String,
        paintOpacity: Boolean, opacity: Int,
        onlyFacing: Boolean, onlySelection: Boolean
    ) {
        queueEvent {
            try {
                report(callPython(
                    "configure_paint_brush",
                    red, green, blue, radius, force, mode,
                    paintOpacity, opacity, onlyFacing, onlySelection
                ).toString())
            } catch (error: Exception) {
                report("Configuración del pincel: ${error.message}")
            }
        }
    }

    fun applyVertexRgba(red: Int, green: Int, blue: Int, alpha: Int) {
        queueEvent {
            try {
                report(callPython("apply_vertex_rgba", red, green, blue, alpha).toString())
            } catch (error: Exception) {
                report("Pintura RGBA: ${error.message}")
            }
        }
    }

    fun fetchLightingPartOptions(callback: (Array<String>, BooleanArray) -> Unit) {
        queueEvent {
            try {
                val count = callPython("lighting_part_count").toInt()
                val labels = Array(count) { i ->
                    callPython("lighting_part_label", i).toString()
                }
                val checked = BooleanArray(count) { i ->
                    callPython("lighting_part_excluded", i).toBoolean()
                }
                post { callback(labels, checked) }
            } catch (error: Exception) {
                post {
                    report("Lista de partes: ${error.message}")
                    callback(emptyArray(), BooleanArray(0))
                }
            }
        }
    }

    fun setLightingExcludedParts(indices: ArrayList<Int>) {
        queueEvent {
            try {
                report(callPython("lighting_set_excluded_parts", indices).toString())
            } catch (error: Exception) {
                report("Exclusiones: ${error.message}")
            }
        }
    }

    fun lightingToggleSky() {
        queueEvent {
            try { report(callPython("lighting_set_include_sky",
                !callPython("lighting_get_include_sky").toBoolean()).toString()) }
            catch (error: Exception) { report("Cielo: ${error.message}") }
        }
    }

    private fun setLightingGizmoMode(index: Int) {
        queueEvent {
            try {
                report(callPython("lighting_select_light", index).toString())
                post {
                    touchMode = "light-gizmo"
                    lightGizmoAxis = -1
                    report("Gizmo de luz activo · arrastra uno de los ejes X/Y/Z.")
                }
            } catch (error: Exception) {
                post { report("No se pudo activar el gizmo de luz: ${error.message}") }
            }
        }
    }

    fun lightingEnter() = queuePython("lighting_enter")
    fun lightingCancel() = queuePython("lighting_cancel")
    fun lightingBake() {
        queueEvent {
            report("Calculando iluminación final… el proceso puede tardar.")
            try { report(callPython("lighting_bake").toString()) }
            catch (error: Exception) { report("No se pudo hornear la iluminación: ${error.message}") }
        }
    }
    fun lightingAdd(kind: String) {
        queueEvent {
            try { report(callPython("lighting_add_light", kind).toString()) }
            catch (error: Exception) { report("No se pudo añadir la luz: ${error.message}") }
        }
    }
    fun lightingSetAmbient(red: Int, green: Int, blue: Int,
        intensity: Int, exposure: Int, smoothing: Int,
        ao: Boolean, bounce: Boolean, distant: Boolean) {
        queueEvent {
            try {
                report(callPython("lighting_set_ambient",
                    red, green, blue, intensity, exposure, smoothing,
                    ao, bounce, distant).toString())
            } catch (error: Exception) {
                report("Ajustes de iluminación: ${error.message}")
            }
        }
    }
    fun lightingApplyPreset(key: String) {
        queueEvent {
            try { report(callPython("lighting_apply_preset", key).toString()) }
            catch (error: Exception) { report("Ambiente: ${error.message}") }
        }
    }
    fun showLightingLightList() {
        queueEvent {
            try {
                val count = callPython("lighting_light_count").toInt()
                if (count == 0) {
                    post { report("No hay luces. Activa iluminación y añade una luz o un ambiente.") }
                    return@queueEvent
                }
                val labels = Array(count) { i ->
                    callPython("lighting_light_label", i).toString()
                }
                post {
                    AlertDialog.Builder(context)
                        .setTitle("Luces del escenario")
                        .setItems(labels) { _, which ->
                            AlertDialog.Builder(context)
                                .setTitle(labels[which])
                                 .setItems(arrayOf("Mover con gizmo táctil", "Editar posición y parámetros", "Eliminar luz")) { _, action ->
                                    when (action) {
                                        0 -> setLightingGizmoMode(which)
                                        1 -> showLightingLightEditor(which)
                                        else -> queueEvent {
                                            try { report(callPython("lighting_remove_light", which).toString()) }
                                            catch (error: Exception) { report("No se pudo eliminar la luz: ${error.message}") }
                                        }
                                    }
                                }
                                .setNegativeButton("Cancelar", null)
                                .show()
                        }
                        .setNegativeButton("Cerrar", null)
                        .show()
                }
            } catch (error: Exception) {
                post { report("Lista de luces: ${error.message}") }
            }
        }
    }

    private fun showLightingLightEditor(index: Int) {
        queueEvent {
            try {
                val current = callPython("lighting_light_values", index)
                    .toString().split(",")
                if (current.size != 13) throw IllegalStateException("Parámetros de luz incompletos.")
                post {
                    val labels = arrayOf(
                        "Posición X", "Posición Y", "Posición Z",
                        "Rojo (0–255)", "Verde (0–255)", "Azul (0–255)",
                        "Energía (5–600 %)", "Alcance (10–20000)",
                        "Suavidad de sombra (0–400)", "Ángulo (5–120°)",
                        "Ancho (5–10000)", "Alto (5–10000)"
                    )
                    val fields = Array(12) { i ->
                        EditText(context).apply {
                            hint = labels[i]
                            setSingleLine(true)
                            inputType = InputType.TYPE_CLASS_NUMBER or
                                InputType.TYPE_NUMBER_FLAG_DECIMAL or
                                InputType.TYPE_NUMBER_FLAG_SIGNED
                            setText(current[i])
                            textSize = 14f
                            minHeight = viewDp(44)
                        }
                    }
                    val castsShadow = CheckBox(context).apply {
                        text = "Proyecta sombra"
                        isChecked = current[12] == "1"
                    }
                    val content = LinearLayout(context).apply {
                        orientation = LinearLayout.VERTICAL
                        setPadding(viewDp(20), viewDp(8), viewDp(20), 0)
                        fields.forEach { addView(it) }
                        addView(castsShadow)
                    }
                    val scroll = ScrollView(context).apply { addView(content) }
                    AlertDialog.Builder(context)
                        .setTitle("Configurar luz")
                        .setView(scroll)
                        .setPositiveButton("Aplicar") { _, _ ->
                            val v = fields.map { it.text.toString().toFloatOrNull() }
                            if (v.any { it == null }) {
                                report("Introduce valores numéricos válidos para la luz.")
                            } else {
                                queueEvent {
                                    try {
                                        report(callPython(
                                            "lighting_configure_light", index,
                                            v[0]!!.toDouble(), v[1]!!.toDouble(), v[2]!!.toDouble(),
                                            v[3]!!.toInt(), v[4]!!.toInt(), v[5]!!.toInt(),
                                            v[6]!!.toInt(), v[7]!!.toDouble(), v[8]!!.toDouble(),
                                            v[9]!!.toDouble(), v[10]!!.toDouble(), v[11]!!.toDouble(),
                                            castsShadow.isChecked
                                        ).toString())
                                    } catch (error: Exception) {
                                        report("No se pudo configurar la luz: ${error.message}")
                                    }
                                }
                            }
                        }
                        .setNegativeButton("Cancelar", null)
                        .show()
                }
            } catch (error: Exception) {
                post { report("Configuración de luz: ${error.message}") }
            }
        }
    }

    fun vertexEditorEnable(enabled: Boolean) {
        if (enabled) vertexEditorSnapActive = false
        queueEvent {
            try { report(callPython("vertex_editor_enable", enabled).toString()) }
            catch (error: Exception) { report("Editor de vértices: \${error.message}") }
        }
    }

    fun setVertexEditMode(mode: String) { touchMode = mode }

    fun vertexEditorAction(method: String, argument: Boolean? = null) {
        queueEvent {
            try {
                val result = if (argument == null) callPython(method) else callPython(method, argument)
                report(result.toString())
            } catch (error: Exception) { report("Editor de vértices: \${error.message}") }
        }
    }

    fun vertexEditorTransform(mode: String, x: Float, y: Float, z: Float, axis: Int) {
        queueEvent {
            try {
                report(callPython("vertex_editor_transform", mode, x.toDouble(), y.toDouble(), z.toDouble(), axis).toString())
            } catch (error: Exception) { report("Transformación de vértices: \${error.message}") }
        }
    }

    fun toggleVertexEditorSnap() {
        vertexEditorSnapActive = !vertexEditorSnapActive
        queueEvent {
            try { report(callPython("vertex_editor_set_snap", vertexEditorSnapActive).toString()) }
            catch (error: Exception) { report("Imán de vértices: \${error.message}") }
        }
    }

    fun resetSelectedVertexColor() = queuePython("reset_selected_vertex_color")

    fun centerSelected() = queuePython("center_selected")
    fun groundSelected() = queuePython("ground_selected")
    fun snapSelected(step: Float) = queuePythonArg("snap_selected", step)
    fun distributeSelected(axis: String) = queuePythonArg("distribute_selected", axis)

    fun alignSelected(axis: String) {
        queueEvent {
            try { report(callPython("align_selected", axis).toString()) }
            catch (error: Exception) { report("No se pudo alinear la selección: ${error.message}") }
        }
    }

    fun selectPart(delta: Int) {
        queueEvent {
            try { report(callPython("select_part", delta).toString()) }
            catch (error: Exception) { report("Selección: ${error.message}") }
        }
    }

    fun selectAllParts() = queuePython("select_all_parts")
    fun invertPartSelection() = queuePython("invert_part_selection")



    fun setWaterSelectMode(additive: Boolean = false) {
        touchMode = if (additive) "water-select-add" else "water-select"
        report(if (additive)
            "Toca capas para añadirlas o quitarlas de la selección múltiple."
        else
            "Toca una superficie de Agua/Lava para seleccionarla.")
    }

    fun setWaterTransformMode(mode: String) {
        touchMode = "water-gizmo"
        queueEvent {
            try {
                report(callPython("water_set_transform_mode", mode).toString())
            } catch (error: Exception) {
                touchMode = "none"
                report("Gizmo Agua/Lava: ${error.message}")
            }
        }
    }

    fun waterGizmoTransform(startX: Float, startY: Float, endX: Float, endY: Float) {
        queueEvent {
            try {
                report(callPython(
                    "water_gizmo_transform",
                    startX.toDouble(), startY.toDouble(),
                    endX.toDouble(), endY.toDouble()
                ).toString())
            } catch (error: Exception) {
                report("Transformación Agua/Lava: ${error.message}")
            } finally {
                try { callPython("water_set_transform_mode", "none") }
                catch (_: Exception) {}
                touchMode = "none"
            }
        }
    }

    fun waterUndoTransform(callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("water_undo_transform").toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun waterSelectAt(x: Float, y: Float, additive: Boolean, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("water_select_at", x.toDouble(), y.toDouble(), additive).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun waterSetSelection(action: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("water_set_selection", action).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun waterEditorPayload(callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("water_editor_payload").toString() }
            catch (error: Exception) {
                org.json.JSONObject().put("available", false)
                    .put("message", error.message ?: "No hay datos de Agua/Lava.").toString()
            }
            post { callback(result) }
        }
    }

    fun waterApplySelected(payload: String, fallbackIndex: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("water_apply_selected", payload, fallbackIndex).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun waterDeleteSelected(fallbackIndex: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("water_delete_selected", fallbackIndex).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun waterApplyGroup(index: Int, payload: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("water_apply_group", index, payload).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun waterDeleteGroup(index: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("water_delete_group", index).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun waterSetColor(kind: String, payload: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("water_set_color", kind, payload).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun zoneEditorPayload(callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("zone_editor_payload").toString() }
            catch (error: Exception) {
                org.json.JSONObject().put("available", false)
                    .put("message", error.message ?: "No hay datos de Zonas.").toString()
            }
            post { callback(result) }
        }
    }

    fun saveZoneGrid(payload: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("set_zone_grid_json", payload).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun zoneHistoryAction(action: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("zone_editor_history", action).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun fetchUVPayload(callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("uv_editor_payload").toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun saveUVPoints(payload: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("set_uv_points_json", payload).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun uvHistoryAction(method: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython(method).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun uvEditorStatus() {
        queueEvent {
            try { report(callPython("uv_editor_status").toString()) }
            catch (error: Exception) { report("Editor UV: ${error.message}") }
        }
    }

    fun transformSelectedUV(mode: String, x: Float, y: Float) {
        queueEvent {
            try {
                report(callPython("transform_selected_uv", mode, x.toDouble(), y.toDouble()).toString())
            } catch (error: Exception) {
                report("Edición UV: ${error.message}")
            }
        }
    }



    fun textureAnimationLibrary(callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("texture_animation_payload").toString()
            } catch (error: Exception) {
                """{"cycles":[],"textures":[],"error":"${error.message}"}"""
            }
            post { callback(result) }
        }
    }

    fun saveTextureAnimations(payload: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("save_texture_animations", payload).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun createTextureAnimation(textureIndex: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("create_texture_animation", textureIndex).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun assignTextureAnimation(cycleIndex: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("assign_texture_animation", cycleIndex).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun unassignTextureAnimation(callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("unassign_texture_animation").toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun deleteTextureAnimation(cycleIndex: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("delete_texture_animation", cycleIndex).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun specialTextureLibrary(callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("special_texture_library_payload").toString()
            } catch (error: Exception) {
                """{"textures":[],"error":"${error.message}"}"""
            }
            post { callback(result) }
        }
    }

    fun editSpecialTextureAt(entryIndex: Int, textureIndex: Int, width: Int, height: Int, colors: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("edit_special_texture_at", entryIndex, textureIndex, width, height, colors).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun deleteSpecialTextureEntry(entryIndex: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("delete_special_texture_entry", entryIndex).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun replaceSpecialTextureAt(entryIndex: Int, textureIndex: Int, path: String) {
        queueEvent {
            try {
                report(callPython("replace_special_texture_at", entryIndex, textureIndex, path).toString())
            } catch (error: Exception) {
                report("Reemplazo de textura especial: ${error.message}")
            }
        }
    }

    fun exportSpecialTextureAt(entryIndex: Int, textureIndex: Int, path: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("export_special_texture_at", entryIndex, textureIndex, path).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun objectTextureLibrary(callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("object_texture_library_payload").toString()
            } catch (error: Exception) {
                """{"objects":[],"error":"${error.message}"}"""
            }
            post { callback(result) }
        }
    }

    fun replaceObjectTextureAt(objectIndex: Int, textureIndex: Int, path: String) {
        queueEvent {
            try {
                report(callPython("replace_object_texture_at", objectIndex, textureIndex, path).toString())
            } catch (error: Exception) {
                report("Reemplazo de textura del objeto: ${error.message}")
            }
        }
    }

    fun exportObjectTextureAt(objectIndex: Int, textureIndex: Int, path: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("export_object_texture_at", objectIndex, textureIndex, path).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun skyPresets(callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("sky_presets_payload").toString() }
            catch (error: Exception) {
                org.json.JSONObject().put("moments", org.json.JSONArray())
                    .put("error", error.message ?: "No se pudieron leer los cielos.").toString()
            }
            post { callback(result) }
        }
    }

    fun applySkyPreset(textureIndex: Int, filename: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("apply_sky_preset", textureIndex, filename).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun undoTextureEdit() {
        queueEvent {
            try { report(callPython("undo_texture_edit").toString()) }
            catch (error: Exception) { report("Deshacer textura: ${error.message}") }
        }
    }
    fun textureLibrary(callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("texture_library_payload").toString()
            } catch (error: Exception) {
                """{"textures":[],"error":"${error.message}"}"""
            }
            post { callback(result) }
        }
    }

    fun assignTexture(index: Int) {
        queueEvent {
            try { report(callPython("assign_texture_to_selection", index).toString()) }
            catch (error: Exception) { report("Asignación de textura: ${error.message}") }
        }
    }

    fun selectedTextureInfo() {
        queueEvent {
            try { report(callPython("selected_texture_info").toString()) }
            catch (error: Exception) { report("Textura: ${error.message}") }
        }
    }

    fun selectPartsUsingTexture(index: Int) {
        queueEvent {
            try { report(callPython("select_parts_using_texture", index).toString()) }
            catch (error: Exception) { report("Seleccionar partes por textura: ${error.message}") }
        }
    }

    fun purgeUnusedTextures(callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("purge_unused_textures").toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun selectedTextureIndex(callback: (Int) -> Unit) {
        queueEvent {
            val index = try { callPython("selected_texture_index").toInt() }
            catch (error: Exception) { -1 }
            post { callback(index) }
        }
    }

    fun createTexture(path: String, width: Int, height: Int, colors: Int) {
        queueEvent {
            try { report(callPython("create_texture", path, width, height, colors).toString()) }
            catch (error: Exception) { report("Crear textura: " + error.message) }
        }
    }

    fun deleteTexture(index: Int, replacement: Int) {
        queueEvent {
            try { report(callPython("delete_texture_at", index, replacement).toString()) }
            catch (error: Exception) { report("Eliminar textura: " + error.message) }
        }
    }

    fun deleteTextures(indices: List<Int>, replacement: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                val values = org.json.JSONArray()
                indices.forEach { values.put(it) }
                callPython("delete_textures", values.toString(), replacement).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun editTextureAt(index: Int, width: Int, height: Int, colors: Int, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("edit_texture_at", index, width, height, colors).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun replaceSelectedTexture(path: String) {
        queueEvent {
            try { report(callPython("replace_selected_texture", path).toString()) }
            catch (error: Exception) { report("Reemplazo de textura: ${error.message}") }
        }
    }

    fun exportSelectedTexture(path: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("export_selected_texture", path).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun exportTextureArchive(path: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("export_texture_archive", path).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun replaceTextureAt(index: Int, path: String) {
        queueEvent {
            try { report(callPython("replace_texture_at", index, path).toString()) }
            catch (error: Exception) { report("Reemplazo de textura: ${error.message}") }
        }
    }

    fun exportTextureAt(index: Int, path: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try { callPython("export_texture_at", index, path).toString() }
            catch (error: Exception) { "ERROR: ${error.message}" }
            post { callback(result) }
        }
    }

    fun changeTexture(delta: Int) {
        queueEvent {
            try { report(callPython("change_texture", delta).toString()) }
            catch (error: Exception) { report("Textura: ${error.message}") }
        }
    }

    fun exportMap(path: String, callback: (String) -> Unit) {
        queueEvent {
            val result = try {
                callPython("export_map", path).toString()
            } catch (error: Exception) {
                "ERROR: ${error.message}"
            }
            post { callback(result) }
        }
    }

    fun toggleCollisionEdit() = queuePython("toggle_collision_edit")
    fun applyCollisionBrushes() = queuePython("apply_collision_brushes")
    fun captureSelectedCollision() {
        queueEvent {
            try { report(callPython("capture_selected_collision").toString()) }
            catch (error: Exception) { report("Conversión a colisión: ${error.message}") }
        }
    }
    fun importCollisionObj(path: String) {
        val scale = EditText(context).apply {
            inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL
            setText("1")
            hint = "Escala"
        }
        AlertDialog.Builder(context).setTitle("Escala del OBJ").setView(scale)
            .setPositiveButton("Orientación") { _, _ ->
                val factor = scale.text.toString().toFloatOrNull()
                if (factor == null || factor <= 0f) report("La escala debe ser mayor que cero.")
                else AlertDialog.Builder(context).setTitle("Eje vertical del OBJ")
                    .setItems(arrayOf("Y arriba (conversión habitual)", "Z arriba (conservar ejes)")) { _, axis ->
                        queueEvent {
                            try { report(callPython("import_collision_obj", path, factor.toDouble(), if (axis == 0) "Y" else "Z").toString()) }
                            catch (error: Exception) { report("OBJ de colisión: ${error.message}") }
                        }
                    }.setNegativeButton("Cancelar", null).show()
            }.setNegativeButton("Cancelar", null).show()
    }
    fun startCollisionClip() {
        queueEvent {
            try { report(callPython("start_collision_clip").toString()) }
            catch (error: Exception) { report("Recorte: ${error.message}") }
        }
    }
    fun finishCollisionClip() {
        queueEvent {
            try { report(callPython("finish_collision_clip").toString()) }
            catch (error: Exception) { report("Recorte: ${error.message}") }
        }
    }
    fun showCollisionReductionDialog() {
        val field = EditText(context).apply {
            inputType = InputType.TYPE_CLASS_NUMBER
            setText("50")
            hint = "Porcentaje restante (1–100)"
        }
        AlertDialog.Builder(context)
            .setTitle("Reducir malla de colisión")
            .setMessage("Indica qué porcentaje de triángulos conservar.")
            .setView(field)
            .setPositiveButton("Reducir") { _, _ ->
                val percent = field.text.toString().toIntOrNull()
                if (percent == null || percent !in 1..100) report("Introduce un porcentaje entre 1 y 100.")
                else queueEvent {
                    try { report(callPython("reduce_collision_mesh", percent).toString()) }
                    catch (error: Exception) { report("Reducción: ${error.message}") }
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }
    fun showCollisionVertexEditor() {
        queueEvent {
            try {
                val count = callPython("collision_vertex_count").toInt()
                if (count <= 0) { post { report("Selecciona una pieza de colisión de tipo malla.") }; return@queueEvent }
                val labels = Array(count) { i -> callPython("collision_vertex_label", i).toString() }
                post {
                    val checked = BooleanArray(count)
                    AlertDialog.Builder(context).setTitle("Seleccionar vértices de colisión")
                        .setMultiChoiceItems(labels, checked) { _, which, isChecked -> checked[which] = isChecked }
                        .setPositiveButton("Mover") { _, _ ->
                            val selected = checked.indices.filter { checked[it] }
                            if (selected.isEmpty()) report("Selecciona al menos un vértice.") else showCollisionVertexOperation(selected)
                        }
                        .setNeutralButton("Eliminar") { _, _ ->
                            val selected = checked.indices.filter { checked[it] }
                            if (selected.isEmpty()) report("Selecciona al menos un vértice.") else queueEvent {
                                try { report(callPython("delete_collision_vertices", selected).toString()) }
                                catch (error: Exception) { report("Eliminar vértices: ${error.message}") }
                            }
                        }.setNegativeButton("Cerrar", null).show()
                }
            } catch (error: Exception) { post { report("Vértices: ${error.message}") } }
        }
    }

    private fun showCollisionVertexOperation(indices: List<Int>) {
        AlertDialog.Builder(context).setTitle("Transformar vértices")
            .setItems(arrayOf("Mover", "Rotar", "Escalar")) { _, which ->
                showCollisionVertexTransform(indices, arrayOf("move", "rotate", "scale")[which])
            }.setNegativeButton("Cancelar", null).show()
    }

    private fun showCollisionVertexTransform(indices: List<Int>, mode: String) {
        val fields = Array(3) { i -> EditText(context).apply {
            inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL or InputType.TYPE_NUMBER_FLAG_SIGNED
            hint = when (mode) { "rotate" -> "Ángulo ${"XYZ"[i]}°"; "scale" -> "Factor ${"XYZ"[i]}"; else -> "Desplazamiento ${"XYZ"[i]}" }
            setText(if (mode == "scale") "1" else "0")
        } }
        val magnet = CheckBox(context).apply { text = "Imán · unir a otro vértice cercano"; isChecked = false; visibility = if (mode == "move") View.VISIBLE else View.GONE }
        val panel = LinearLayout(context).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(viewDp(18), viewDp(8), viewDp(18), viewDp(4))
            val row = LinearLayout(context).apply { orientation = LinearLayout.HORIZONTAL; fields.forEach { addView(it, LinearLayout.LayoutParams(0, viewDp(48), 1f)) } }
            addView(row); addView(magnet)
        }
        AlertDialog.Builder(context).setTitle("${if (mode == "rotate") "Rotar" else if (mode == "scale") "Escalar" else "Mover"} ${indices.size} vértices").setView(panel)
            .setPositiveButton("Aplicar") { _, _ ->
                val values = fields.map { it.text.toString().toFloatOrNull() }
                if (values.any { it == null }) report("Introduce tres desplazamientos numéricos.") else queueEvent {
                    try { report(callPython("transform_collision_vertices", indices, values[0]!!.toDouble(), values[1]!!.toDouble(), values[2]!!.toDouble(), magnet.isChecked, mode).toString()) }
                    catch (error: Exception) { report("Edición de vértices: ${error.message}") }
                }
            }.setNegativeButton("Cancelar", null).show()
    }
    fun showDestructibleCollisionTarget() {
        queueEvent {
            try {
                val count = callPython("collision_destructible_count").toInt()
                if (count <= 0) { post { report("Este mapa no contiene entradas de destructibles.") }; return@queueEvent }
                val labels = Array(count) { i -> callPython("collision_destructible_label", i).toString() }
                post {
                    AlertDialog.Builder(context).setTitle("Elegir destructible").setItems(labels) { _, exIndex ->
                        AlertDialog.Builder(context).setTitle("Estado de la colisión")
                            .setItems(arrayOf("En pie", "Roto")) { _, state -> queueEvent {
                                try { report(callPython("select_collision_destructible_target", exIndex, state).toString()) }
                                catch (error: Exception) { report("Destructible: ${error.message}") }
                            } }.setNegativeButton("Cancelar", null).show()
                    }.setNegativeButton("Cancelar", null).show()
                }
            } catch (error: Exception) { post { report("Destructibles: ${error.message}") } }
        }
    }

    fun clearDestructibleCollision() = queuePython("clear_destructible_collision")

    fun showCollisionVisibilityDialog() {
        queueEvent {
            try {
                val count = callPython("collision_brush_count").toInt()
                val labels = Array(count) { i -> callPython("collision_brush_label", i).toString() }
                val checked = BooleanArray(count) { i -> callPython("collision_brush_visible", i).toBoolean() }
                post { AlertDialog.Builder(context).setTitle("Visibilidad de piezas").setMultiChoiceItems(labels, checked) { _, which, value ->
                    checked[which] = value
                    queueEvent { try { report(callPython("collision_set_brush_visibility", which, value).toString()) } catch (error: Exception) { report("Visibilidad: ${error.message}") } }
                }.setNegativeButton("Cerrar", null).show() }
            } catch (error: Exception) { post { report("Visibilidad: ${error.message}") } }
        }
    }

    fun showCollisionRenameDialog() {
        queueEvent {
            try {
                val count = callPython("collision_brush_count").toInt()
                val labels = Array(count) { i -> callPython("collision_brush_label", i).toString() }
                post { AlertDialog.Builder(context).setTitle("Renombrar pieza").setItems(labels) { _, index ->
                    val field = EditText(context).apply { setText(labels[index].substringAfter(". ", labels[index])) }
                    AlertDialog.Builder(context).setTitle("Nuevo nombre").setView(field)
                        .setPositiveButton("Guardar") { _, _ -> queueEvent {
                            try { report(callPython("collision_rename_brush", index, field.text.toString()).toString()) }
                            catch (error: Exception) { report("Nombre: ${error.message}") }
                        } }.setNegativeButton("Cancelar", null).show()
                }.setNegativeButton("Cerrar", null).show() }
            } catch (error: Exception) { post { report("Renombrar: ${error.message}") } }
        }
    }

    fun undoCollisionEdit() = queuePython("undo_collision_edit")
    fun cancelCollisionEdit() = queuePython("cancel_collision_edit")

    private var collisionBakeSlope = 60.0
    private var collisionBakeDetail = 15.0
    private var collisionBakeMaxFaces = 0
    private var collisionBakeHeight = 0.0
    private var collisionBakeWalls = true
    private var collisionBakeProcessOriginal = true
    private var collisionBakeSkipAlpha = true
    private var collisionBakeFlatten = false
    private var collisionBakeCompensate = false

    fun showCollisionBakeSettingsDialog() {
        val slope = EditText(context).apply { inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL; setText(collisionBakeSlope.toString()); hint = "Pendiente máxima (0–90°)" }
        val detail = EditText(context).apply { inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL; setText(collisionBakeDetail.toString()); hint = "Simplificación (0–45°)" }
        val maxFaces = EditText(context).apply { inputType = InputType.TYPE_CLASS_NUMBER; setText(collisionBakeMaxFaces.toString()); hint = "Máximo de caras (0 = automático)" }
        val height = EditText(context).apply { inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL or InputType.TYPE_NUMBER_FLAG_SIGNED; setText(collisionBakeHeight.toString()); hint = "Desplazamiento vertical" }
        val walls = CheckBox(context).apply { text = "Marcar paredes"; isChecked = collisionBakeWalls }
        val original = CheckBox(context).apply { text = "Procesar colisión original"; isChecked = collisionBakeProcessOriginal }
        val alpha = CheckBox(context).apply { text = "Ignorar partes con alfa"; isChecked = collisionBakeSkipAlpha }
        val flatten = CheckBox(context).apply { text = "Aplanar colisión generada"; isChecked = collisionBakeFlatten }
        val compensate = CheckBox(context).apply { text = "Compensar hundimiento"; isChecked = collisionBakeCompensate }
        val panel = LinearLayout(context).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(viewDp(20), viewDp(8), viewDp(20), viewDp(4))
            listOf(slope, detail, maxFaces, height, walls, original, alpha, flatten, compensate).forEach { addView(it) }
        }
        AlertDialog.Builder(context).setTitle("Ajustes de horneado de colisiones").setView(panel)
            .setPositiveButton("Guardar ajustes") { _, _ ->
                val sl = slope.text.toString().toDoubleOrNull()
                val de = detail.text.toString().toDoubleOrNull()
                val mf = maxFaces.text.toString().toIntOrNull()
                val he = height.text.toString().toDoubleOrNull()
                if (sl == null || de == null || mf == null || he == null || sl < 0 || sl > 90 || de < 0 || de > 45 || mf < 0 || mf > 20000 || he < -2000 || he > 2000) {
                    report("Revisa los rangos: pendiente 0–90, simplificación 0–45, caras 0–20000 y altura ±2000.")
                } else {
                    collisionBakeSlope = sl
                    collisionBakeDetail = de
                    collisionBakeMaxFaces = mf
                    collisionBakeHeight = he
                    collisionBakeWalls = walls.isChecked
                    collisionBakeProcessOriginal = original.isChecked
                    collisionBakeSkipAlpha = alpha.isChecked
                    collisionBakeFlatten = flatten.isChecked
                    collisionBakeCompensate = compensate.isChecked
                    queueEvent {
                    try { report(callPython("configure_collision_bake", sl, de, mf, walls.isChecked, original.isChecked, alpha.isChecked, he, flatten.isChecked, compensate.isChecked).toString()) }
                    catch (error: Exception) { report("Ajustes de colisión: ${error.message}") }
                    }
                }
            }.setNegativeButton("Cancelar", null).show()
    }

    fun duplicateCollisionBrush() = queuePython("duplicate_collision_brush")
    fun deleteCollisionBrush() = queuePython("delete_collision_brush")

    fun addCollisionBrush(kind: String) = queuePythonArg("add_collision_brush", kind)

    fun showCollisionBrushPresets() {
        val names = arrayOf("Cubo", "Rampa", "Plano", "Plano circular",
            "Esfera", "Domo", "Cápsula", "Cilindro")
        val keys = arrayOf("cubo", "rampa", "plano", "plano circular",
            "esfera", "domo", "capsula", "cilindro")
        AlertDialog.Builder(context)
            .setTitle("Formas originales de colisión")
            .setItems(names) { _, which -> addCollisionBrush(keys[which]) }
            .setNegativeButton("Cerrar", null)
            .show()
    }

    fun selectAllCollisionBrushes() = queuePython("select_all_collision_brushes")
    fun invertCollisionBrushSelection() = queuePython("invert_collision_brush_selection")

    fun showCollisionBrushList() {
        queueEvent {
            try {
                val count = callPython("collision_brush_count").toInt()
                if (count <= 0) { post { report("No hay piezas de colisión. Activa el modo de edición y añade una forma.") }; return@queueEvent }
                val labels = Array(count) { i -> callPython("collision_brush_label", i).toString() }
                val checked = BooleanArray(count) { i -> callPython("collision_brush_is_selected", i).toBoolean() }
                post { AlertDialog.Builder(context).setTitle("Seleccionar piezas de colisión")
                    .setMultiChoiceItems(labels, checked) { _, which, value -> checked[which] = value }
                    .setPositiveButton("Seleccionar") { _, _ ->
                        val selected = checked.indices.filter { checked[it] }
                        if (selected.isEmpty()) report("Selecciona al menos una pieza.") else queueEvent {
                            try { report(callPython("select_collision_brushes", selected).toString()) }
                            catch (error: Exception) { report("Selección de colisión: ${error.message}") }
                        }
                    }.setNegativeButton("Cerrar", null).show() }
            } catch (error: Exception) { post { report("Lista de colisiones: ${error.message}") } }
        }
    }

    fun showCollisionTransform() {
        val modes = arrayOf("Mover", "Girar", "Escalar")
        val keys = arrayOf("move", "rotate", "scale")
        AlertDialog.Builder(context)
            .setTitle("Transformar pieza seleccionada")
            .setItems(modes) { _, which -> showCollisionVectorDialog(keys[which]) }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun showCollisionVectorDialog(mode: String) {
        val fields = Array(3) { i -> EditText(context).apply {
            inputType = InputType.TYPE_CLASS_NUMBER or InputType.TYPE_NUMBER_FLAG_DECIMAL or
                InputType.TYPE_NUMBER_FLAG_SIGNED
            hint = "XYZ"[i].toString()
            setSingleLine(true)
            setText(if (mode == "scale") "1" else "0")
        } }
        val panel = LinearLayout(context).apply {
            orientation = LinearLayout.HORIZONTAL
            setPadding(viewDp(20), viewDp(8), viewDp(20), viewDp(4))
            fields.forEach { field ->
                addView(field, LinearLayout.LayoutParams(0, viewDp(52), 1f).apply {
                    marginEnd = viewDp(6)
                })
            }
        }
        AlertDialog.Builder(context)
            .setTitle(when (mode) {
                "move" -> "Desplazamiento X / Y / Z"
                "rotate" -> "Rotación X / Y / Z (grados)"
                else -> "Factor de escala X / Y / Z"
            })
            .setView(panel)
            .setPositiveButton("Aplicar") { _, _ ->
                val values = fields.map { it.text.toString().toFloatOrNull() }
                if (values.any { it == null }) {
                    report("Introduce tres valores numéricos.")
                } else {
                    queueEvent {
                        try {
                            report(callPython("transform_collision_brushes", mode,
                                values[0]!!, values[1]!!, values[2]!!).toString())
                        } catch (error: Exception) { report("Transformación: ${error.message}") }
                    }
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    fun showCollisionSurface() {
        val labels = arrayOf("Tierra/Roca (0x02)", "Césped (0x10)",
            "Arena/Nieve (0x08)", "Construcción (0x01)",
            "Superficie lisa (0x04)", "Madera (0x20)",
            "Bloqueo (0x40)", "Ring (0x80)", "Sin tipo (0x00)")
        val values = intArrayOf(2, 16, 8, 1, 4, 32, 64, 128, 0)
        AlertDialog.Builder(context)
            .setTitle("Superficie de colisión")
            .setItems(labels) { _, which ->
                queueEvent {
                    try { report(callPython("set_collision_surface", values[which]).toString()) }
                    catch (error: Exception) { report("Superficie: ${error.message}") }
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun viewDp(value: Int) =
        (value * resources.displayMetrics.density).toInt()

    private val highFrequencyPythonMethods = setOf(
        "draw_frame", "orbit_touch", "pan_touch", "pinch_zoom",
        "paint_stroke", "vertex_editor_box"
    )

    private fun callPython(method: String, vararg args: Any?): PyObject {
        val started = android.os.SystemClock.elapsedRealtime()
        val shouldLog = method !in highFrequencyPythonMethods
        if (shouldLog) {
            val summary = args.joinToString(", ") { it?.toString()?.take(120) ?: "null" }
            diagnostic("INFO", "PYTHON_CALL", "Inicio: $method($summary)")
        }
        try {
            val result = python.callAttr(method, *args)
            if (shouldLog) {
                val resultText = result.toString()
                val level = if (resultText.startsWith("ERROR:", ignoreCase = true)) "ERROR" else "INFO"
                diagnostic(level, "PYTHON_CALL", "Fin: $method · ${android.os.SystemClock.elapsedRealtime() - started} ms · ${resultText.take(240)}")
            }
            return result
        } catch (error: Exception) {
            if (shouldLog) {
                val trace = StringWriter()
                error.printStackTrace(PrintWriter(trace))
                diagnostic("ERROR", "PYTHON_CALL", "Falló $method: ${error.message}\n$trace")
            }
            throw error
        }
    }

    private fun queuePythonArg(method: String, argument: Any) {
        queueEvent {
            try { report(callPython(method, argument).toString()) }
            catch (error: Exception) { report("Edición: ${error.message}") }
        }
    }

    private fun queuePython(method: String) {
        queueEvent {
            try {
                val result = callPython(method)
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
                touchStartedAt = android.os.SystemClock.elapsedRealtime()
                touchStartMode = touchMode
                gestureKind = when { touchMode == "paint" -> "vertex-paint"; touchMode == "vertex-edit" -> "vertex-pick"; touchMode == "vertex-box" -> "vertex-box"; touchMode == "light-gizmo" -> "light-gizmo"; touchMode == "water-gizmo" -> "water-gizmo"; touchMode.startsWith("gizmo:") -> "transform-gizmo"; touchMode.startsWith("water-select") -> "water-selection"; else -> "tap-or-camera" }
                gestureMaxPointers = 1
                gestureMaxDistance = 0.0
                diagnostic("INFO", "INPUT_GESTURE", "Inicio: tipo=$gestureKind, modo=$touchStartMode, cámaraBloqueada=$cameraLocked, viewport=${width}x${height}")
                suppressCameraUntilNextDown = false
                previousX = event.x
                previousY = event.y
                downX = event.x
                downY = event.y
                moved = false
                if (touchMode == "water-gizmo") {
                    previousX = event.x
                    previousY = event.y
                    downX = event.x
                    downY = event.y
                    moved = false
                    return true
                }
                if (touchMode == "light-gizmo") {
                    previousX = event.x
                    previousY = event.y
                    downX = event.x
                    downY = event.y
                    moved = false
                    val startX = event.x
                    val startY = event.y
                    queueEvent {
                        try { lightGizmoAxis = callPython(
                            "lighting_gizmo_hit_test", startX.toDouble(), startY.toDouble()
                        ).toInt() }
                        catch (error: Exception) { lightGizmoAxis = -1 }
                    }
                    return true
                }
                if (touchMode == "paint") {
                    val x = event.x
                    val y = event.y
                    moved = true
                    queueEvent {
                        try {
                            val result = callPython("paint_stroke", x.toDouble(), y.toDouble(), true).toString()
                            if (result.isNotBlank()) report(result)
                        } catch (error: Exception) { report("Pincel: ${error.message}") }
                    }
                    previousX = x
                    previousY = y
                    downX = x
                    downY = y
                    return true
                }
                previousX = event.x
                previousY = event.y
                downX = event.x
                downY = event.y
                moved = false
                return true
            }
            MotionEvent.ACTION_POINTER_DOWN -> {
                moved = true
                gestureKind = if (touchStartMode == "paint") "paint-multitouch" else "pinch-pan-camera"
                gestureMaxPointers = maxOf(gestureMaxPointers, event.pointerCount)
                diagnostic("INFO", "INPUT_GESTURE", "Multitáctil iniciado: pointers=${event.pointerCount}, tipo=$gestureKind, modo=$touchStartMode")
                previousPinch = pointerDistance(event)
                previousX = pointerCenterX(event)
                previousY = pointerCenterY(event)
                return true
            }
            MotionEvent.ACTION_MOVE -> {
                if (touchMode == "water-gizmo") {
                    if (event.pointerCount == 1 &&
                        kotlin.math.hypot((event.x - downX).toDouble(),
                            (event.y - downY).toDouble()) > 5.0) moved = true
                    previousX = event.x
                    previousY = event.y
                    return true
                }
                if (touchMode == "vertex-edit" || touchMode == "vertex-box") {
                    if (event.pointerCount == 1 && kotlin.math.hypot((event.x - downX).toDouble(), (event.y - downY).toDouble()) > 7.0) moved = true
                    previousX = event.x
                    previousY = event.y
                    return true
                }
                if (touchMode == "light-gizmo") {
                    if (event.pointerCount == 1 &&
                        kotlin.math.hypot((event.x - downX).toDouble(),
                            (event.y - downY).toDouble()) > 5.0) moved = true
                    previousX = event.x
                    previousY = event.y
                    return true
                }
                if (touchMode == "paint") {
                    if (event.pointerCount == 1) {
                        val x = event.x
                        val y = event.y
                        queueEvent {
                            try {
                                val result = callPython("paint_stroke", x.toDouble(), y.toDouble(), false).toString()
                                if (result.isNotBlank()) report(result)
                            } catch (error: Exception) { report("Pincel: ${error.message}") }
                        }
                    }
                    previousX = event.x
                    previousY = event.y
                    return true
                }
                if (suppressCameraUntilNextDown && event.pointerCount < 2) {
                    // El último dedo de un pinch puede cambiar de índice y
                    // producir un delta artificial. Reanudar cámara en el
                    // siguiente ACTION_DOWN, nunca durante la liberación.
                    previousX = event.x
                    previousY = event.y
                    return true
                }
                if (cameraLocked) {
                    // Keep tap selection and gizmo interactions active, but suppress
                    // orbit, pan and pinch while the explicit camera lock is enabled.
                    if (event.pointerCount >= 2 ||
                        kotlin.math.hypot((event.x - downX).toDouble(),
                            (event.y - downY).toDouble()) > 12.0) moved = true
                    previousX = if (event.pointerCount >= 2) pointerCenterX(event) else event.x
                    previousY = if (event.pointerCount >= 2) pointerCenterY(event) else event.y
                    if (event.pointerCount >= 2) previousPinch = pointerDistance(event)
                    return true
                }
                if (event.pointerCount >= 2) {
                    val pinch = pointerDistance(event)
                    val delta = pinch - previousPinch
                    val centerX = pointerCenterX(event)
                    val centerY = pointerCenterY(event)
                    val panX = centerX - previousX
                    val panY = centerY - previousY
                    queueEvent {
                        callPython("pinch_zoom", delta.toDouble())
                        callPython("pan_touch", panX.toDouble(), panY.toDouble())
                    }
                    gestureMaxDistance = maxOf(gestureMaxDistance, kotlin.math.hypot((centerX - downX).toDouble(), (centerY - downY).toDouble()))
                    previousPinch = pinch
                    previousX = centerX
                    previousY = centerY
                } else {
                    val dx = event.x - previousX
                    val dy = event.y - previousY
                    if (kotlin.math.hypot((event.x - downX).toDouble(),
                            (event.y - downY).toDouble()) > 12.0) moved = true
                    gestureMaxDistance = maxOf(gestureMaxDistance, kotlin.math.hypot((event.x - downX).toDouble(), (event.y - downY).toDouble()))
                    if (moved && !touchMode.startsWith("gizmo:")) {
                        if (gestureKind == "tap-or-camera") gestureKind = "orbit-camera"
                        queueEvent { callPython("orbit_touch", dx.toDouble(), dy.toDouble()) }
                    }
                    previousX = event.x
                    previousY = event.y
                }
                return true
            }
            MotionEvent.ACTION_UP -> {
                val gestureDuration = if (touchStartedAt > 0L) android.os.SystemClock.elapsedRealtime() - touchStartedAt else 0L
                val finalKind = when { touchStartMode == "vertex-edit" -> "vertex-pick"; touchStartMode == "vertex-box" -> if (moved) "vertex-box" else "vertex-pick"; touchStartMode == "light-gizmo" -> "light-gizmo"; touchStartMode == "water-gizmo" -> "water-gizmo"; touchStartMode == "paint" -> "vertex-paint"; touchStartMode.startsWith("gizmo:") -> "transform-gizmo"; gestureKind == "pinch-pan-camera" -> "pinch-pan-camera"; moved && gestureKind == "tap-or-camera" -> "orbit-camera"; else -> gestureKind }
                diagnostic("INFO", "INPUT_GESTURE", "Fin: tipo=$finalKind, modo=$touchStartMode, moved=$moved, maxPointers=$gestureMaxPointers, desplazamientoMax=${"%.1f".format(java.util.Locale.US, gestureMaxDistance)}px, duración=${gestureDuration}ms, cámaraBloqueada=$cameraLocked")
                touchStartedAt = 0L
                previousX = event.x
                previousY = event.y
                previousPinch = 0f
                suppressCameraUntilNextDown = false
                if (touchMode == "water-gizmo") {
                    val sx = downX
                    val sy = downY
                    val ex = event.x
                    val ey = event.y
                    val shouldTransform = moved
                    if (shouldTransform) waterGizmoTransform(sx, sy, ex, ey)
                    else {
                        queueEvent {
                            try { callPython("water_set_transform_mode", "none") }
                            catch (_: Exception) {}
                            touchMode = "none"
                        }
                    }
                    return true
                }
                if (touchMode == "light-gizmo") {
                    val x = event.x
                    val y = event.y
                    val startX = downX
                    val startY = downY
                    val shouldMove = moved
                    queueEvent {
                        try {
                            if (shouldMove && lightGizmoAxis >= 0) {
                                report(callPython(
                                    "lighting_move_selected_light", lightGizmoAxis,
                                    startX.toDouble(), startY.toDouble(),
                                    x.toDouble(), y.toDouble()
                                ).toString())
                            } else if (lightGizmoAxis < 0) {
                                report("Toca y arrastra directamente un eje del gizmo.")
                            }
                        } catch (error: Exception) {
                            report("Movimiento de luz: ${error.message}")
                        } finally {
                            lightGizmoAxis = -1
                        }
                    }
                    touchMode = "none"
                    return true
                }
                if (touchMode == "vertex-edit" || touchMode == "vertex-box") {
                    val x = event.x
                    val y = event.y
                    val sx = downX
                    val sy = downY
                    val boxMode = touchMode == "vertex-box" && moved
                    queueEvent {
                        try {
                            diagnostic("INFO", "VERTEX_SELECTION", if (boxMode) "Ejecutando selección por recuadro" else "Ejecutando selección por toque")
                            val result = if (boxMode) callPython("vertex_editor_box", sx.toDouble(), sy.toDouble(), x.toDouble(), y.toDouble(), false)
                                else callPython("vertex_editor_pick", x.toDouble(), y.toDouble(), false)
                            diagnostic(if (result.toString().startsWith("ERROR:")) "WARNING" else "INFO", "VERTEX_SELECTION", "Resultado: ${result.toString().take(220)}")
                            report(result.toString())
                        } catch (error: Exception) {
                            val trace = StringWriter(); error.printStackTrace(PrintWriter(trace))
                            diagnostic("ERROR", "VERTEX_SELECTION", "Falló selección de vértices: ${error.message}\n$trace")
                            report("Selección de vértices: ${error.message}")
                        }
                    }
                    previousPinch = 0f
                    return true
                }
                if (touchMode == "paint") {
                    queueEvent {
                        try {
                            val result = callPython("end_paint_stroke").toString()
                            if (result.isNotBlank()) report(result)
                        } catch (error: Exception) { report("Pincel: ${error.message}") }
                    }
                } else if ((touchMode == "water-select" || touchMode == "water-select-add") &&
                    event.pointerCount == 1 && !moved) {
                    val x = event.x
                    val y = event.y
                    val additive = touchMode == "water-select-add"
                    touchMode = "none"
                    waterSelectAt(x, y, additive) { result ->
                        if (result.startsWith("ERROR:")) {
                            report("Selección de Agua/Lava: ${result.removePrefix("ERROR: ")}")
                        } else {
                            try {
                                val selection = org.json.JSONObject(result)
                                val picked = selection.optInt("picked", -1)
                                val selected = selection.optJSONArray("selected")
                                report(if (picked >= 0) {
                                    "Capa de Agua/Lava ${picked + 1} seleccionada (${selected?.length() ?: 1} en total)."
                                } else {
                                    "No se encontró una capa de Agua/Lava en ese punto."
                                })
                            } catch (error: Exception) {
                                report("Selección de Agua/Lava: ${error.message}")
                            }
                        }
                    }
                } else if (event.pointerCount == 1 && (!moved || touchMode.startsWith("gizmo:"))) {
                    val x = event.x
                    val y = event.y
                    val mode = touchMode
                    if (mode == "select" || mode == "deselect") {
                        touchMode = "none"
                        queueEvent {
                            try { report(callPython("select_at", x.toDouble(), y.toDouble(), mode).toString()) }
                            catch (error: Exception) { report("Selección: ${error.message}") }
                            post { onTouchModeConsumed() }
                        }
                    }
                    else if (mode.startsWith("gizmo:")) {
                        val sx = downX
                        val sy = downY
                        queueEvent {
                            try { report(callPython("gizmo_transform", sx.toDouble(), sy.toDouble(), x.toDouble(), y.toDouble()).toString()) }
                            catch (error: Exception) { report("Transformación: ${error.message}") }
                        }
                    }
                }
                previousPinch = 0f
                return true
            }
            MotionEvent.ACTION_POINTER_UP -> {
                // Reancla el arrastre al dedo que sigue apoyado para que el
                // salto desde el centro del pinch no provoque un giro brusco.
                val lifted = event.actionIndex
                val remaining = if (lifted == 0) 1 else 0
                if (event.pointerCount > 1 && remaining < event.pointerCount) {
                    previousX = event.getX(remaining)
                    previousY = event.getY(remaining)
                } else {
                    previousX = event.x
                    previousY = event.y
                }
                previousPinch = 0f
                moved = true
                suppressCameraUntilNextDown = true
                return true
            }
            MotionEvent.ACTION_CANCEL -> {
                diagnostic("WARN", "INPUT_GESTURE", "Gesto cancelado: tipo=$gestureKind, modo=$touchStartMode, moved=$moved, maxPointers=$gestureMaxPointers, duración=${if (touchStartedAt > 0L) android.os.SystemClock.elapsedRealtime() - touchStartedAt else 0L}ms")
                touchStartedAt = 0L
                previousPinch = 0f
                suppressCameraUntilNextDown = false
                if (touchMode == "water-gizmo") {
                    touchMode = "none"
                    queueEvent {
                        try { callPython("water_set_transform_mode", "none") }
                        catch (_: Exception) {}
                    }
                }
                if (event.actionMasked == MotionEvent.ACTION_CANCEL && touchMode == "light-gizmo") {
                    touchMode = "none"
                    queueEvent { lightGizmoAxis = -1 }
                }
                if (event.actionMasked == MotionEvent.ACTION_CANCEL && touchMode == "paint") {
                    queueEvent {
                        try {
                            val result = callPython("end_paint_stroke").toString()
                            if (result.isNotBlank()) report(result)
                        } catch (error: Exception) { report("Pincel: ${error.message}") }
                    }
                }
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


private class UVEditorView(
    context: android.content.Context,
    var bitmap: android.graphics.Bitmap,
    initialPoints: List<android.graphics.PointF>,
    initialEdges: List<Pair<Int, Int>>
) : View(context) {
    val points = ArrayList<android.graphics.PointF>(initialPoints.map { android.graphics.PointF(it.x, it.y) })
    val edges = ArrayList<Pair<Int, Int>>(initialEdges)
    private val selected = HashSet<Int>()
    private val texturePaint = android.graphics.Paint(android.graphics.Paint.FILTER_BITMAP_FLAG)
    private val linePaint = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG).apply {
        color = 0xCC58C8F5.toInt(); strokeWidth = dp(1.3f); style = android.graphics.Paint.Style.STROKE
    }
    private val pointPaint = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG).apply {
        color = 0xFFE8EDF3.toInt(); style = android.graphics.Paint.Style.FILL
    }
    private val selectedPaint = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG).apply {
        color = 0xFFFFC94A.toInt(); style = android.graphics.Paint.Style.FILL
    }
    private val borderPaint = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG).apply {
        color = 0xFFFFC94A.toInt(); strokeWidth = dp(1.5f); style = android.graphics.Paint.Style.STROKE
    }
    private val backgroundPaint = android.graphics.Paint().apply { color = 0xFF171B21.toInt() }
    private val boxPaint = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG).apply {
        color = 0x55FFC94A; style = android.graphics.Paint.Style.FILL
    }
    private val boxBorderPaint = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG).apply {
        color = 0xFFFFC94A.toInt(); style = android.graphics.Paint.Style.STROKE; strokeWidth = dp(1f)
        pathEffect = android.graphics.DashPathEffect(floatArrayOf(dp(5f), dp(4f)), 0f)
    }
    private var boxSelectMode = false
    private var boxStart: android.graphics.PointF? = null
    private var boxEnd: android.graphics.PointF? = null
    private var zoom = 1f
    private var panX = 0f
    private var panY = 0f
    private var lastX = 0f
    private var lastY = 0f
    private var activePoint = -1
    private var pinchStart = 0f
    private var zoomStart = 1f
    private var draggingPoint = false
    private var lastUV = android.graphics.PointF(0f, 0f)
    private var changedDuringDrag = false
    private val undoStack = ArrayList<List<android.graphics.PointF>>()
    private val redoStack = ArrayList<List<android.graphics.PointF>>()
    private val density = resources.displayMetrics.density
    private fun dp(value: Float) = value * density
    private fun baseScale() = minOf(width.toFloat(), height.toFloat() * bitmap.width.toFloat() / bitmap.height.coerceAtLeast(1)) * 0.78f
    private fun scaleU() = baseScale() * zoom
    private fun scaleV() = baseScale() * zoom * bitmap.height.toFloat() / bitmap.width.coerceAtLeast(1)
    private fun screen(point: android.graphics.PointF): android.graphics.PointF {
        return android.graphics.PointF(width * 0.5f + panX + (point.x - 0.5f) * scaleU(),
            height * 0.5f + panY + (point.y - 0.5f) * scaleV())
    }
    private fun uv(x: Float, y: Float): android.graphics.PointF {
        val sx = scaleU().coerceAtLeast(1f)
        val sy = scaleV().coerceAtLeast(1f)
        return android.graphics.PointF((x - width * 0.5f - panX) / sx + 0.5f,
            (y - height * 0.5f - panY) / sy + 0.5f)
    }
    fun frameAll() {
        zoom = 1f; panX = 0f; panY = 0f; invalidate()
    }
    fun clearSelection() { selected.clear(); invalidate() }
    fun toggleBoxSelectMode(): Boolean {
        boxSelectMode = !boxSelectMode
        invalidate()
        return boxSelectMode
    }
    private fun saveUndo() {
        undoStack.add(points.map { android.graphics.PointF(it.x, it.y) })
        if (undoStack.size > 100) undoStack.removeAt(0)
        redoStack.clear()
    }
    fun undo(): Boolean {
        if (undoStack.isEmpty()) return false
        redoStack.add(points.map { android.graphics.PointF(it.x, it.y) })
        val previous = undoStack.removeAt(undoStack.lastIndex)
        points.clear(); points.addAll(previous.map { android.graphics.PointF(it.x, it.y) })
        invalidate()
        return true
    }
    fun redo(): Boolean {
        if (redoStack.isEmpty()) return false
        undoStack.add(points.map { android.graphics.PointF(it.x, it.y) })
        val next = redoStack.removeAt(redoStack.lastIndex)
        points.clear(); points.addAll(next.map { android.graphics.PointF(it.x, it.y) })
        invalidate()
        return true
    }
    fun replaceData(newBitmap: android.graphics.Bitmap, newPoints: List<android.graphics.PointF>, newEdges: List<Pair<Int, Int>>) {
        if (bitmap !== newBitmap && !bitmap.isRecycled) bitmap.recycle()
        bitmap = newBitmap
        points.clear(); points.addAll(newPoints.map { android.graphics.PointF(it.x, it.y) })
        edges.clear(); edges.addAll(newEdges)
        selected.clear()
        undoStack.clear(); redoStack.clear()
        invalidate()
    }
    fun pointsJson(): String {
        val array = org.json.JSONArray()
        points.forEach { p -> array.put(org.json.JSONArray().put(p.x.toDouble()).put(p.y.toDouble())) }
        return array.toString()
    }
    override fun onDraw(canvas: android.graphics.Canvas) {
        super.onDraw(canvas)
        canvas.drawRect(0f, 0f, width.toFloat(), height.toFloat(), backgroundPaint)
        val origin = screen(android.graphics.PointF(0f, 0f))
        val corner = screen(android.graphics.PointF(1f, 1f))
        val textureRect = android.graphics.RectF(origin.x, origin.y, corner.x, corner.y)
        if (textureRect.width() > 1f && textureRect.height() > 1f)
            canvas.drawBitmap(bitmap, null, textureRect, texturePaint)
        canvas.drawRect(textureRect, borderPaint)
        edges.forEach { (a, b) ->
            if (a in points.indices && b in points.indices) {
                val p1 = screen(points[a]); val p2 = screen(points[b])
                canvas.drawLine(p1.x, p1.y, p2.x, p2.y, linePaint)
            }
        }
        points.forEachIndexed { index, point ->
            val p = screen(point)
            canvas.drawCircle(p.x, p.y, dp(if (index in selected) 5.5f else 4f),
                if (index in selected) selectedPaint else pointPaint)
        }
        val boxA = boxStart
        val boxB = boxEnd
        if (boxA != null && boxB != null) {
            val rect = android.graphics.RectF(boxA.x, boxA.y, boxB.x, boxB.y)
            canvas.drawRect(rect, boxPaint)
            canvas.drawRect(rect, boxBorderPaint)
        }
        val label = "Puntos: ${points.size} · seleccionados: ${selected.size} · pellizca para zoom · arrastra un punto"
        val textPaint = android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG).apply {
            color = 0xFFE8EDF3.toInt(); textSize = dp(12f)
        }
        canvas.drawText(label, dp(10f), height - dp(12f), textPaint)
    }
    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                lastX = event.x; lastY = event.y
                activePoint = -1
                var best = dp(22f)
                points.forEachIndexed { index, point ->
                    val p = screen(point)
                    val distance = kotlin.math.hypot((p.x - event.x).toDouble(), (p.y - event.y).toDouble()).toFloat()
                    if (distance < best) { best = distance; activePoint = index }
                }
                if (activePoint >= 0) {
                    selected.add(activePoint)
                    draggingPoint = true
                    lastUV = uv(event.x, event.y)
                    changedDuringDrag = false
                } else {
                    selected.clear(); draggingPoint = false
                    if (boxSelectMode) {
                        boxStart = android.graphics.PointF(event.x, event.y)
                        boxEnd = android.graphics.PointF(event.x, event.y)
                    } else {
                        boxStart = null; boxEnd = null
                    }
                }
                invalidate()
                return true
            }
            MotionEvent.ACTION_POINTER_DOWN -> {
                if (event.pointerCount >= 2) {
                    val dx = event.getX(0) - event.getX(1)
                    val dy = event.getY(0) - event.getY(1)
                    pinchStart = kotlin.math.hypot(dx.toDouble(), dy.toDouble()).toFloat().coerceAtLeast(1f)
                    zoomStart = zoom
                }
                return true
            }
            MotionEvent.ACTION_MOVE -> {
                if (event.pointerCount >= 2) {
                    val dx = event.getX(0) - event.getX(1)
                    val dy = event.getY(0) - event.getY(1)
                    val distance = kotlin.math.hypot(dx.toDouble(), dy.toDouble()).toFloat()
                    if (pinchStart > 0f) zoom = (zoomStart * distance / pinchStart).coerceIn(0.15f, 12f)
                } else if (boxStart != null) {
                    boxEnd = android.graphics.PointF(event.x, event.y)
                } else if (draggingPoint && activePoint in points.indices) {
                    val current = uv(event.x, event.y)
                    val du = current.x - lastUV.x
                    val dv = current.y - lastUV.y
                    if (!changedDuringDrag) { saveUndo(); changedDuringDrag = true }
                    selected.forEach { index ->
                        if (index in points.indices) {
                            points[index] = android.graphics.PointF(points[index].x + du, points[index].y + dv)
                        }
                    }
                    lastUV = current
                } else {
                    panX += event.x - lastX
                    panY += event.y - lastY
                }
                lastX = event.x; lastY = event.y
                invalidate()
                return true
            }
            MotionEvent.ACTION_POINTER_UP -> { pinchStart = 0f; return true }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                val a = boxStart
                val b = boxEnd
                if (event.actionMasked == MotionEvent.ACTION_UP && a != null && b != null) {
                    val rect = android.graphics.RectF(a.x, a.y, b.x, b.y).apply { sort() }
                    if (rect.width() > dp(5f) || rect.height() > dp(5f)) {
                        points.forEachIndexed { index, point ->
                            val p = screen(point)
                            if (rect.contains(p.x, p.y)) selected.add(index)
                        }
                    }
                }
                boxStart = null; boxEnd = null
                draggingPoint = false; activePoint = -1; pinchStart = 0f
                changedDuringDrag = false
                performClick()
                invalidate()
                return true
            }
        }
        return true
    }
    override fun performClick(): Boolean { super.performClick(); return true }
}


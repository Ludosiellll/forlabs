using System;
using System.IO;
using System.Linq;
using TMPro;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEditorInternal;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem.UI;
using UnityEngine.Rendering.Universal;
using UnityEngine.UI;

// Меню «Лаба 4»: собирает сцену по методичке и снимает скриншоты
[InitializeOnLoad]
public static class Lab4Builder
{
    const string Key = "Lab4Step";
    const string AfterTmp = "Lab4AfterTmp";
    const string ScenePath = "Assets/Scenes/SampleScene.unity";
    const string TmpSettings = "Assets/TextMesh Pro/Resources/TMP Settings.asset";

    static Lab4Builder()
    {
        EditorApplication.update += Tick;
    }

    [MenuItem("Лаба 4/1. Собрать сцену")]
    public static void Build()
    {
        if (EditorApplication.isPlaying) return;

        // Без ресурсов TextMeshPro текст не отображается
        if (!File.Exists(TmpSettings))
        {
            SessionState.SetBool(AfterTmp, true);
            AssetDatabase.ImportPackage(
                "Packages/com.unity.ugui/Package Resources/TMP Essential Resources.unitypackage", false);
            return;
        }
        BuildScene();
    }

    static void Folder(string name)
    {
        if (!AssetDatabase.IsValidFolder("Assets/" + name))
            AssetDatabase.CreateFolder("Assets", name);
    }

    static Sprite Spr(string name)
    {
        string path = "Assets/Sprites/" + name + ".png";
        var imp = (TextureImporter)AssetImporter.GetAtPath(path);
        if (imp.textureType != TextureImporterType.Sprite || imp.spriteImportMode != SpriteImportMode.Single
            || imp.textureShape != TextureImporterShape.Texture2D)
        {
            imp.textureShape = TextureImporterShape.Texture2D;
            imp.textureType = TextureImporterType.Sprite;
            imp.spriteImportMode = SpriteImportMode.Single;
            imp.spritePixelsPerUnit = 100;
            imp.mipmapEnabled = false;
            imp.SaveAndReimport();
        }
        return AssetDatabase.LoadAssetAtPath<Sprite>(path);
    }

    static ItemData Item(string file, int id, string title, string text, string icon)
    {
        string path = "Assets/Data/" + file + ".asset";
        var d = AssetDatabase.LoadAssetAtPath<ItemData>(path);
        if (d == null)
        {
            d = ScriptableObject.CreateInstance<ItemData>();
            AssetDatabase.CreateAsset(d, path);
        }
        d.id = id;
        d.title = title;
        d.description = text;
        d.icon = Spr(icon);
        EditorUtility.SetDirty(d);
        return d;
    }

    static GameObject Obj(string name, string sprite, Vector2 pos, float scale, int order, ItemData data)
    {
        var go = new GameObject(name);
        go.transform.position = pos;
        go.transform.localScale = new Vector3(scale, scale, 1f);
        var sr = go.AddComponent<SpriteRenderer>();
        sr.sprite = Spr(sprite);
        sr.sortingOrder = order;
        if (data != null)
        {
            // Размер коллайдера берётся по спрайту
            var box = go.AddComponent<BoxCollider2D>();
            box.size = sr.sprite.bounds.size;
            go.AddComponent<CheckableItem>().data = data;
        }
        return go;
    }

    static RectTransform UI(string name, Transform parent, Vector2 min, Vector2 max, Vector2 pivot, Vector2 pos, Vector2 size)
    {
        var go = new GameObject(name, typeof(RectTransform));
        go.layer = LayerMask.NameToLayer("UI");
        var rt = (RectTransform)go.transform;
        rt.SetParent(parent, false);
        rt.anchorMin = min;
        rt.anchorMax = max;
        rt.pivot = pivot;
        rt.anchoredPosition = pos;
        rt.sizeDelta = size;
        return rt;
    }

    static void BuildScene()
    {
        Folder("Data");
        Folder("Prefabs");
        Folder("Scenes");

        var scene = File.Exists(ScenePath)
            ? EditorSceneManager.OpenScene(ScenePath)
            : EditorSceneManager.NewScene(NewSceneSetup.DefaultGameObjects);

        // Повторный запуск: всё, кроме камеры и света, создаётся заново
        foreach (var go in scene.GetRootGameObjects())
            if (go.GetComponent<Camera>() == null && go.GetComponent<Light2D>() == null)
                UnityEngine.Object.DestroyImmediate(go);

        if (UnityEngine.Object.FindAnyObjectByType<Light2D>() == null)
            new GameObject("Global Light 2D").AddComponent<Light2D>().lightType = Light2D.LightType.Global;

        var cam = Camera.main;
        cam.orthographic = true;
        cam.orthographicSize = 5f;
        cam.transform.SetPositionAndRotation(new Vector3(0, 0, -10), Quaternion.identity);

        // Данные предметов
        var scissors = Item("Scissors", 0, "Ножницы", "Ими можно резать. Возможно, даже предметы искусства.", "scissors");
        var picture = Item("Picture", 1, "Картина", "Странная картина. Возможно, за ней скрывается нечто важное.", "picture");
        var key = Item("Key", 2, "Ключ", "Старый ключ. Похоже, он подходит к сейфу.", "key");
        var safe = Item("Safe", 3, "Сейф", "Закрытый сейф. Требуется ключ или код.", "safe");
        var code = Item("Code", 4, "Код", "Записка с кодом. Возможно, она откроет дверь.", "passkey");
        var door = Item("Door", 5, "Дверь", "Запертая дверь. Похоже, нужен правильный код.", "door");

        // Объекты сцены
        Obj("Background", "background", Vector2.zero, 1.3f, -10, null);
        var doorGo = Obj("Door", "door", new Vector2(-1f, -0.9f), 0.75f, 0, door);
        var codeGo = Obj("Code", "passkey", new Vector2(-5f, -2.1f), 0.4f, 7, code);
        var safeGo = Obj("Safe", "safe-empty", new Vector2(-5f, -2.45f), 0.5f, 5, safe);
        var safeDoor = Obj("SafeDoor", "safe", Vector2.zero, 1f, 10, null);
        safeDoor.transform.SetParent(safeGo.transform, false);
        safeDoor.transform.localPosition = new Vector3(0f, 0.09f, 0f);
        var keyGo = Obj("Key", "key", new Vector2(4.2f, 1.6f), 0.5f, 0, key);
        var pictureGo = Obj("Picture", "picture", new Vector2(4.2f, 1.6f), 0.6f, 5, picture);
        var scissorsGo = Obj("Scissors", "scissors", new Vector2(3f, -3.3f), 0.45f, 5, scissors);

        // Подбираемые предметы
        foreach (var go in new[] { scissorsGo, keyGo, codeGo })
            go.AddComponent<PickableItem>();

        // Объекты, к которым применяются предметы
        var pi = pictureGo.AddComponent<PictureInteraction>();
        pi.scissorsData = scissors;
        pi.brokenPicture = Spr("picture-broken");
        pi.itemToEnable = keyGo;

        var si = safeGo.AddComponent<SafeInteractions>();
        si.keyData = key;
        si.safeDoor = safeDoor;
        si.itemToEnable = codeGo;

        var di = doorGo.AddComponent<DoorInteraction>();
        di.codeData = code;
        di.mainCamera = cam;

        // Ключ и записка до нужного момента выключены
        keyGo.SetActive(false);
        codeGo.SetActive(false);

        // Интерфейс
        var canvas = new GameObject("Canvas", typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster));
        canvas.layer = LayerMask.NameToLayer("UI");
        canvas.GetComponent<Canvas>().renderMode = RenderMode.ScreenSpaceOverlay;
        canvas.GetComponent<CanvasScaler>().uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;

        var topLeft = new Vector2(0, 1);
        var panel = UI("Panel", canvas.transform, topLeft, topLeft, topLeft, new Vector2(16, -16), new Vector2(300, 64));
        var bg = panel.gameObject.AddComponent<Image>();
        bg.color = new Color(0f, 0f, 0f, 0.8f);
        bg.raycastTarget = false;

        var textRt = UI("Text (TMP)", panel, Vector2.zero, Vector2.one, new Vector2(0.5f, 0.5f), Vector2.zero, new Vector2(-20, -14));
        var text = textRt.gameObject.AddComponent<TextMeshProUGUI>();
        text.text = "Описание предмета";
        text.fontSize = 16;
        text.alignment = TextAlignmentOptions.TopLeft;
        text.raycastTarget = false;

        var bar = UI("InventoryBar", canvas.transform, Vector2.zero, new Vector2(1, 0), new Vector2(0.5f, 0), new Vector2(0, 10), new Vector2(-32, 70));
        var layout = bar.gameObject.AddComponent<HorizontalLayoutGroup>();
        layout.spacing = 10;
        layout.childAlignment = TextAnchor.MiddleCenter;
        layout.childControlWidth = layout.childControlHeight = false;
        layout.childForceExpandWidth = layout.childForceExpandHeight = false;

        // Префаб слота инвентаря
        var slot = UI("InventorySlot", canvas.transform, Vector2.one / 2, Vector2.one / 2, Vector2.one / 2, Vector2.zero, new Vector2(60, 60));
        slot.gameObject.AddComponent<Image>().preserveAspect = true;
        slot.gameObject.AddComponent<Button>();
        slot.gameObject.AddComponent<InventorySlot>();
        var prefab = PrefabUtility.SaveAsPrefabAsset(slot.gameObject, "Assets/Prefabs/InventorySlot.prefab");
        UnityEngine.Object.DestroyImmediate(slot.gameObject);

        var ui = bar.gameObject.AddComponent<InventoryUI>();
        ui.slotsParent = bar;
        ui.slotPrefab = prefab;

        var icon = UI("IconSelected", canvas.transform, Vector2.zero, Vector2.zero, new Vector2(0, 1), Vector2.zero, new Vector2(44, 44));
        var iconImage = icon.gameObject.AddComponent<Image>();
        iconImage.preserveAspect = true;
        iconImage.enabled = false;
        icon.gameObject.AddComponent<SelectedCursorUI>();

        var es = new GameObject("EventSystem", typeof(EventSystem), typeof(InputSystemUIInputModule));
        es.GetComponent<InputSystemUIInputModule>().AssignDefaultActions();

        // Управляющие объекты
        var desc = new GameObject("ItemDescriptionUI").AddComponent<ItemDescriptionUI>();
        var so = new SerializedObject(desc);
        so.FindProperty("panelText").objectReferenceValue = panel.gameObject;
        so.FindProperty("descriptionText").objectReferenceValue = text;
        so.ApplyModifiedPropertiesWithoutUndo();
        new GameObject("Inventory").AddComponent<Inventory>();
        new GameObject("ClickHandler").AddComponent<ClickHandler>();

        EditorSceneManager.MarkSceneDirty(scene);
        EditorSceneManager.SaveScene(scene, ScenePath);

        // Сцена должна быть в списке сборки, иначе перезапуск после финала не сработает
        if (!EditorBuildSettings.scenes.Any(s => s.path == ScenePath))
            EditorBuildSettings.scenes = EditorBuildSettings.scenes
                .Append(new EditorBuildSettingsScene(ScenePath, true)).ToArray();

        AssetDatabase.SaveAssets();
        Debug.Log("ЛР 4: сцена собрана.");
    }

    [MenuItem("Лаба 4/2. Пройти игру и снять скриншоты")]
    public static void StartShots()
    {
        if (!EditorApplication.isPlaying) Step = 0;
    }

    static T Get<T>(string name) where T : Component => GameObject.Find(name).GetComponent<T>();

    static void Take(string name)
    {
        ItemData d = Get<CheckableItem>(name).data;
        Get<PickableItem>(name).TryPickUp();
        Inventory.Instance.Select(d);
    }

    static void Run(int step)
    {
        switch (step)
        {
            case 0:
                Selection.activeGameObject = GameObject.Find("Door");
                if (SceneView.lastActiveSceneView != null)
                {
                    SceneView.lastActiveSceneView.in2DMode = true;
                    SceneView.lastActiveSceneView.Focus();
                    SceneView.lastActiveSceneView.LookAt(Vector3.zero, Quaternion.identity, 7f, true, true);
                }
                break;
            case 1:
                ShotEditor("1");
                EditorUtility.FocusProjectWindow();
                Selection.activeObject = AssetDatabase.LoadAssetAtPath<ItemData>("Assets/Data/Scissors.asset");
                break;
            case 2:
                ShotEditor("2");
                Selection.activeObject = null;
                Step = 100;
                EditorApplication.isPlaying = true;
                Wait(4);
                break;
            case 100: FocusGame(); Wait(2); break;
            case 101: Get<CheckableItem>("Picture").TellAbout(); break;
            case 102: ShotEditor("3"); break;
            case 103: Take("Scissors"); break;
            case 104: Get<PictureInteraction>("Picture").TryUse(Inventory.Instance.SelectedItem); break;
            case 105: ShotEditor("4"); break;
            case 106: Take("Key"); break;
            case 107: Get<SafeInteractions>("Safe").TryUse(Inventory.Instance.SelectedItem); break;
            case 108: ShotEditor("5"); break;
            case 109: Take("Code"); break;
            case 110: Get<DoorInteraction>("Door").TryUse(Inventory.Instance.SelectedItem); break;
            case 111: ShotEditor("6"); break;
            case 112: Finish(); break;
        }
    }

    // ---------- снимки экрана ----------
    static string Dir
    {
        get
        {
            string d = Path.Combine(Directory.GetParent(Application.dataPath).FullName, "Скриншоты");
            Directory.CreateDirectory(d);
            return d;
        }
    }

    // Снимок всего окна редактора
    static void ShotEditor(string name)
    {
        Rect r = EditorGUIUtility.GetMainWindowPosition();
        float k = EditorGUIUtility.pixelsPerPoint;
        int w = (int)(r.width * k), h = (int)(r.height * k);
        Color[] px = InternalEditorUtility.ReadScreenPixel(new Vector2(r.x * k, r.y * k), w, h);
        var t = new Texture2D(w, h, TextureFormat.RGB24, false);
        t.SetPixels(px);
        t.Apply();
        File.WriteAllBytes(Path.Combine(Dir, name + ".png"), t.EncodeToPNG());
        UnityEngine.Object.DestroyImmediate(t);
    }

    static void FocusGame()
    {
        EditorWindow.FocusWindowIfItsOpen(typeof(EditorWindow).Assembly.GetType("UnityEditor.GameView"));
    }

    static int Step
    {
        get => SessionState.GetInt(Key, -1);
        set => SessionState.SetInt(Key, value);
    }

    static double next;

    static void Wait(double seconds) => next = EditorApplication.timeSinceStartup + seconds;

    static void Tick()
    {
        // Сборка продолжается после установки ресурсов TextMeshPro
        if (SessionState.GetBool(AfterTmp, false) && File.Exists(TmpSettings)
            && !EditorApplication.isCompiling && !EditorApplication.isUpdating)
        {
            SessionState.SetBool(AfterTmp, false);
            BuildScene();
            return;
        }
        if (Step < 0 || EditorApplication.isCompiling || ShaderUtil.anythingCompiling) return;
        if (EditorApplication.timeSinceStartup < next) return;
        // Шаги 100 и дальше выполняются только в режиме игры
        if (Step >= 100 && !EditorApplication.isPlaying) return;

        int now = Step;
        Step = now + 1;
        Wait(1.0);
        try
        {
            Run(now);
        }
        catch (Exception e)
        {
            Step = -1;
            Debug.LogException(e);
        }
    }

    static void Finish()
    {
        Step = -1;
        EditorApplication.isPlaying = false;
        Debug.Log("Скриншоты сохранены: " + Dir);
        EditorUtility.RevealInFinder(Path.Combine(Dir, "1.png"));
    }
}

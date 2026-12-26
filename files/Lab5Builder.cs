using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEditorInternal;
using UnityEngine;

// Меню «Лаба 5»: собирает сцену по методичке и снимает скриншоты
[InitializeOnLoad]
public static class Lab5Builder
{
    const string Key = "Lab5Step";
    const string ScenePath = "Assets/Scenes/game.unity";

    static Lab5Builder()
    {
        EditorApplication.update += Tick;
    }

    static void Folder(string name)
    {
        if (!AssetDatabase.IsValidFolder("Assets/" + name))
            AssetDatabase.CreateFolder("Assets", name);
    }

    static Material Mat(string name, Color color)
    {
        string path = "Assets/Materials/" + name + ".mat";
        var m = AssetDatabase.LoadAssetAtPath<Material>(path);
        if (m == null)
        {
            m = new Material(Shader.Find("Universal Render Pipeline/Lit"));
            AssetDatabase.CreateAsset(m, path);
        }
        m.SetColor("_BaseColor", color);
        EditorUtility.SetDirty(m);
        return m;
    }

    static PhysicsMaterial Phys(string name, float friction, float bounce, PhysicsMaterialCombine combine)
    {
        string path = "Assets/Materials/" + name + ".physicMaterial";
        var m = AssetDatabase.LoadAssetAtPath<PhysicsMaterial>(path);
        if (m == null)
        {
            m = new PhysicsMaterial(name);
            AssetDatabase.CreateAsset(m, path);
        }
        m.dynamicFriction = friction;
        m.staticFriction = friction;
        m.bounciness = bounce;
        m.bounceCombine = combine;
        EditorUtility.SetDirty(m);
        return m;
    }

    static GameObject Prim(PrimitiveType type, string name, Vector3 pos, Vector3 scale, Material mat, PhysicsMaterial phys)
    {
        var go = GameObject.CreatePrimitive(type);
        go.name = name;
        go.transform.position = pos;
        go.transform.localScale = scale;
        go.GetComponent<Renderer>().sharedMaterial = mat;
        go.GetComponent<Collider>().sharedMaterial = phys;
        return go;
    }

    [MenuItem("Лаба 5/1. Собрать сцену")]
    public static void Build()
    {
        if (EditorApplication.isPlaying) return;

        foreach (string f in new[] { "Scenes", "Materials", "Prefabs", "Scripts" })
            Folder(f);

        var scene = EditorSceneManager.NewScene(NewSceneSetup.DefaultGameObjects);

        var groundMat = Mat("Ground", new Color(0.25f, 0.42f, 0.62f));
        var playerMat = Mat("Player", new Color(0.86f, 0.16f, 0.14f));
        var wallMat = Mat("Wall", new Color(0.85f, 0.85f, 0.82f));
        var boxMat = Mat("Box", new Color(0.93f, 0.68f, 0.22f));

        // Стены упругие, шар от них отскакивает; ящики почти не отскакивают
        var rubber = Phys("Rubber", 0.6f, 0.9f, PhysicsMaterialCombine.Maximum);
        var wood = Phys("Wood", 0.5f, 0.1f, PhysicsMaterialCombine.Average);

        Prim(PrimitiveType.Plane, "Ground", Vector3.zero, new Vector3(1.5f, 1f, 1.5f), groundMat, null);

        // Игрок
        var player = Prim(PrimitiveType.Sphere, "Player", new Vector3(0, 0.5f, 0), Vector3.one, playerMat, null);
        player.AddComponent<Rigidbody>();
        player.AddComponent<PlayerController>().speed = 6f;

        // Стены из одного префаба
        var wall = Prim(PrimitiveType.Cube, "Wall", Vector3.zero, Vector3.one, wallMat, rubber);
        var prefab = PrefabUtility.SaveAsPrefabAsset(wall, "Assets/Prefabs/Wall.prefab");
        UnityEngine.Object.DestroyImmediate(wall);
        var walls = new GameObject("Walls").transform;
        Wall(prefab, walls, "WallNorth", new Vector3(0, 0.75f, 7.5f), new Vector3(15.5f, 1.5f, 0.5f));
        Wall(prefab, walls, "WallSouth", new Vector3(0, 0.75f, -7.5f), new Vector3(15.5f, 1.5f, 0.5f));
        Wall(prefab, walls, "WallEast", new Vector3(7.5f, 0.75f, 0), new Vector3(0.5f, 1.5f, 15.5f));
        Wall(prefab, walls, "WallWest", new Vector3(-7.5f, 0.75f, 0), new Vector3(0.5f, 1.5f, 15.5f));

        // Ящики с Rigidbody, которые шар толкает
        var boxes = new GameObject("Boxes").transform;
        for (int i = 0; i < 6; i++)
        {
            // Пирамида: три ящика, два и один
            int row = i < 3 ? 0 : i < 5 ? 1 : 2;
            int col = i < 3 ? i : i < 5 ? i - 3 : 0;
            var pos = new Vector3(col - 1f + row * 0.5f, 0.45f + row * 0.9f, 4f);
            var box = Prim(PrimitiveType.Cube, "Box" + (i + 1), pos, Vector3.one * 0.9f, boxMat, wood);
            box.transform.SetParent(boxes);
            box.AddComponent<Rigidbody>().mass = 0.3f;
        }

        // Камера смотрит на поле сверху и следует за шаром
        var cam = Camera.main;
        cam.transform.SetPositionAndRotation(new Vector3(0, 9, -9.5f), Quaternion.Euler(45, 0, 0));
        cam.gameObject.AddComponent<CameraController>().player = player;

        EditorSceneManager.SaveScene(scene, ScenePath);
        if (!EditorBuildSettings.scenes.Any(s => s.path == ScenePath))
            EditorBuildSettings.scenes = EditorBuildSettings.scenes
                .Append(new EditorBuildSettingsScene(ScenePath, true)).ToArray();
        AssetDatabase.SaveAssets();
        Debug.Log("ЛР 5: сцена собрана.");
    }

    static void Wall(GameObject prefab, Transform parent, string name, Vector3 pos, Vector3 scale)
    {
        var w = (GameObject)PrefabUtility.InstantiatePrefab(prefab, parent);
        w.name = name;
        w.transform.position = pos;
        w.transform.localScale = scale;
    }

    [MenuItem("Лаба 5/2. Запустить игру и снять скриншоты")]
    public static void StartShots()
    {
        if (!EditorApplication.isPlaying) Step = 0;
    }

    static Rigidbody Ball => GameObject.Find("Player").GetComponent<Rigidbody>();

    static void Run(int step)
    {
        switch (step)
        {
            case 0:
                var player = GameObject.Find("Player");
                Selection.activeGameObject = player;
                EditorGUIUtility.PingObject(player);
                // Сворачиваем отрисовку, чтобы в инспекторе были видны Rigidbody и скрипт
                InternalEditorUtility.SetIsInspectorExpanded(player.GetComponent<MeshFilter>(), false);
                InternalEditorUtility.SetIsInspectorExpanded(player.GetComponent<MeshRenderer>(), false);
                ActiveEditorTracker.sharedTracker.ForceRebuild();
                if (SceneView.lastActiveSceneView != null)
                {
                    SceneView.lastActiveSceneView.in2DMode = false;
                    SceneView.lastActiveSceneView.Focus();
                    SceneView.lastActiveSceneView.LookAt(Vector3.zero, Quaternion.Euler(32, 35, 0), 8f, false, true);
                }
                break;
            case 1:
                ShotEditor("1");
                EditorUtility.FocusProjectWindow();
                Selection.activeObject = AssetDatabase.LoadAssetAtPath<PhysicsMaterial>("Assets/Materials/Rubber.physicMaterial");
                break;
            case 2:
                ShotEditor("2");
                Selection.activeGameObject = GameObject.Find("Player");
                Step = 100;
                EditorApplication.isPlaying = true;
                Wait(4);
                break;
            case 100: FocusGame(); Wait(2); break;
            case 101: ShotEditor("3"); break;
            // Толкаем шар в пирамиду из ящиков
            case 102: Ball.AddForce(new Vector3(0, 0, 14), ForceMode.Impulse); Wait(0.75); break;
            case 103: ShotEditor("4"); break;
            case 104: Finish(); break;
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

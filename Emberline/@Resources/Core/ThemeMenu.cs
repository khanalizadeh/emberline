using System;
using System.Runtime.InteropServices;

// RunCommand starts this console application hidden and reads one selection from stdout.
internal static class ThemeMenu
{
    [StructLayout(LayoutKind.Sequential)]
    private struct Point { public int X, Y; }

    [DllImport("user32.dll")] static extern bool SetProcessDPIAware();
    [DllImport("user32.dll")] static extern bool GetCursorPos(out Point point);
    [DllImport("user32.dll")] static extern IntPtr CreatePopupMenu();
    [DllImport("user32.dll")] static extern bool DestroyMenu(IntPtr menu);
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    static extern bool AppendMenu(IntPtr menu, uint flags, IntPtr id, string label);
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    static extern IntPtr CreateWindowEx(uint exStyle, string cls, string name, uint style,
        int x, int y, int width, int height, IntPtr parent, IntPtr menu, IntPtr instance, IntPtr param);
    [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr window);
    [DllImport("user32.dll")] static extern bool DestroyWindow(IntPtr window);
    [DllImport("kernel32.dll")] static extern void SetLastError(uint error);
    [DllImport("user32.dll", SetLastError = true)] static extern int TrackPopupMenuEx(IntPtr menu, uint flags,
        int x, int y, IntPtr owner, IntPtr parameters);

    const uint Popup = 0x10, Checked = 8, Separator = 0x800;
    const uint ReturnCommand = 0x100, RightButton = 2, NoAnimation = 0x4000;
    static readonly string[] Choices = {
        "Cancel", "Ember", "Forest", "Noir", "Light", "Dark", "System",
        "0", "10", "20", "30", "40", "50", "60", "70", "80", "90",
        "Refresh", "Rainmeter", "BackgroundOnly"
    };

    static void AddChoices(IntPtr menu, string title, int first, int last, string current, string unit,
        bool? backgroundOnly = null)
    {
        IntPtr child = CreatePopupMenu();
        if (backgroundOnly.HasValue)
        {
            AppendMenu(child, backgroundOnly.Value ? Checked : 0, (IntPtr)19, "&Background only");
            AppendMenu(child, Separator, IntPtr.Zero, null);
        }
        for (int id = first; id <= last; ++id)
            AppendMenu(child, Choices[id] == current ? Checked : 0, (IntPtr)id, Choices[id] + unit);
        AppendMenu(menu, Popup, child, title);
    }

    static void Main(string[] args)
    {
        if (args.Length != 5) return;
        SetProcessDPIAware();
        Point cursor;
        if (!GetCursorPos(out cursor)) return;

        IntPtr owner = IntPtr.Zero;
        IntPtr menu = CreatePopupMenu();
        if (menu == IntPtr.Zero) return;
        try
        {
            AddChoices(menu, "&Palette", 1, 3, args[0], "");
            AddChoices(menu, "&Appearance", 4, 6, args[1], "");
            AddChoices(menu, "&Transparency", 7, 16, args[2], "%", args[3] == "1");
            AppendMenu(menu, Separator, IntPtr.Zero, null);
            AppendMenu(menu, 0, (IntPtr)17, "&Refresh widget");
            AppendMenu(menu, 0, (IntPtr)18, "Rain&meter");
            // This per-skin window also tells Rainmeter the popup has finished starting.
            owner = CreateWindowEx(0x80, "STATIC", args[4], 0x80000000,
                cursor.X, cursor.Y, 1, 1, IntPtr.Zero, IntPtr.Zero, IntPtr.Zero, IntPtr.Zero);
            if (owner == IntPtr.Zero) return;
            // Foreground access can be denied during sign-in even when tracking works.
            bool focused = SetForegroundWindow(owner);
            int started = Environment.TickCount;
            SetLastError(0);
            int id = TrackPopupMenuEx(menu, ReturnCommand | RightButton | NoAnimation,
                cursor.X, cursor.Y, owner, IntPtr.Zero);
            // Zero can mean either dismissal or an error. Empty output requests the fallback.
            if (id == 0 && (Marshal.GetLastWin32Error() != 0 ||
                (!focused && unchecked(Environment.TickCount - started) < 60))) return;
            Console.Write(Choices[id]);
        }
        finally
        {
            DestroyMenu(menu);
            if (owner != IntPtr.Zero) DestroyWindow(owner);
        }
    }
}

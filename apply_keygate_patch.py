import os
import re
import sys

BASE_DIR = sys.argv[1] if len(sys.argv) > 1 else "www"
KEY_WEB_URL = "https://get-key.shiroko-1707.workers.dev/"
KEY_API_URL = "https://keygate-api.shiroko-1707.workers.dev/api/verify"
CHAT_LINK = "https://t.me/invincibles_1"
BUNDLE_ID = "com.invincibles.app1"


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read().replace("\r\n", "\n")


def write_text(path, content):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print(f"[OK] Patched: {path}")


def patch_tb_web():
    path = os.path.join(BASE_DIR, "data", "others", "plugin", "tb_web", "init.ks")
    if not os.path.exists(path):
        print(f"[SKIP] Not found: {path}")
        return
    content = f"""[macro name="tb_web"]
[iscript]
(function() {{
  var u = (mp && mp.url) ? String(mp.url) : "{KEY_WEB_URL}";
  try {{
    window.open(u, "_blank");
  }} catch (e) {{}}
}})();
[endscript]
[endmacro]

@return
"""
    write_text(path, content)


def patch_macro_links():
    rel_files = [
        "data/scenario/pre/man_macro.ks",
        "data/scenario/pre/macro_mod.ks",
        "data/scenario/pre/macro.ks",
        "data/scenario/pre/voice_mod.ks",
        "data/scenario/pre/face.ks",
    ]
    url_pattern = re.compile(
        r'https?://(?:anotepad\.com/note/read/[A-Za-z0-9]+|fnote\.net/notes/[A-Za-z0-9]+)'
    )
    for rel in rel_files:
        path = os.path.join(BASE_DIR, *rel.split("/"))
        if not os.path.exists(path):
            print(f"[SKIP] Not found: {path}")
            continue
        txt = read_text(path)
        txt = url_pattern.sub(KEY_WEB_URL, txt)

        if rel.endswith("man_macro.ks"):
            txt = re.sub(
                r'\[macro name="noweb"\].*?\[endmacro\]',
                f'[macro name="noweb"]\n'
                f'Bạn có thể dùng link bên dưới để vào web lấy key:[r]\n'
                f'{KEY_WEB_URL}\n'
                f'[endmacro]',
                txt,
                flags=re.DOTALL,
            )
        write_text(path, txt)


def patch_words():
    rel_files = [
        "data/scenario/talk/words.ks",
        "data/scenario/talk/words - Copy (2).ks",
    ]
    new_out_xy_block = f"""*out_xy
[eval exp="f.ghz_xy=1248"]
[eval exp="f.save_k='yet'"]
[call storage="system/plugin.ks"]
[call storage="system/plugin_third.ks"]
[random_15][out_xy]
[cm]
#Hệ thống
Nhấn 1 trong 2 nút 'Web lấy key' bên trên để mở trang lấy key:[r]
[font color="lightsteelblue"]{KEY_WEB_URL}[resetfont][r]
(Bạn có thể nhấn 'Save game' trước khi ra ngoài trình duyệt để giữ tiến trình).
[button target="*web_key_anote" graphic="menu/web_key_1.png" x="920" y="100" ]
[button target="*web_key_fnote" graphic="menu/web_key_2.png" x="920" y="190" ]
[button target="*save_game" graphic="menu/save_game.png" x="720" y="280" ]
[chara_mod name="window" time="0" storage="00.png" ]
[chara_show name="sub" time="0" wait="false" left="0" top="0" zindex=200 ]
[chara_mod name="sub" time="0" storage="o/sub/edit_key.png" ]
[edit left=475 top=500 width="400" height="50" name="f.codey" ]
[button target="*out_xy" graphic="menu/get_key_dc.png" x="230" y="500" ]
[button storage="translate/fix.ks" target="*code_" graphic="menu/get_key_ok.png" x="920" y="500" ][cancelskip]
[s]

*save_game
[cm][eval exp="f.save_k='yet'"]
[showsave]
[button target="*web_key_anote" graphic="menu/web_key_1.png" x="920" y="100" ]
[button target="*web_key_fnote" graphic="menu/web_key_2.png" x="920" y="190" ]
[chara_mod name="window" time="0" storage="00.png" ]
[chara_show name="sub" time="0" wait="false" left="0" top="0" zindex=200 ]
[chara_mod name="sub" time="0" storage="o/sub/edit_key.png" ]
[edit left=475 top=500 width="400" height="50" name="f.codey" ]
[button target="*out_xy" graphic="menu/get_key_dc.png" x="230" y="500" ]
[button storage="translate/fix.ks" target="*code_" graphic="menu/get_key_ok.png" x="920" y="500" ][cancelskip]
[s]

*web_key_anote
[cm]
[tb_web url="{KEY_WEB_URL}" ]
[jump target="*out_xy1_af"]

*web_key_fnote
[cm]
[tb_web url="{KEY_WEB_URL}" ]
[jump target="*out_xy1_af"]

*out_xy1_af
[cm]
[font color="lightsteelblue"]{KEY_WEB_URL}[resetfont][r]
Game sẽ tự chuyển bạn đến web lấy key hoặc bạn dùng link bên trên.[r]
Hãy dán key vào ô trên sau khi lấy key và nhấn chọn 'Đã xong'...[p]
[button target="*web_key_anote" graphic="menu/web_key_1.png" x="920" y="100" ]
[button target="*web_key_fnote" graphic="menu/web_key_2.png" x="920" y="190" ]
[button target="*save_game" graphic="menu/save_game.png" x="720" y="280" ]
[chara_mod name="window" time="0" storage="00.png" ]
[chara_show name="sub" time="0" wait="false" left="0" top="0" zindex=200 ]
[chara_mod name="sub" time="0" storage="o/sub/edit_key.png" ]
[edit left=475 top=500 width="400" height="50" name="f.codey" ]
[button target="*out_xy" graphic="menu/get_key_dc.png" x="230" y="500" ]
[button storage="translate/fix.ks" target="*code_" graphic="menu/get_key_ok.png" x="920" y="500" ][cancelskip][s]
"""

    for rel in rel_files:
        path = os.path.join(BASE_DIR, *rel.split("/"))
        if not os.path.exists(path):
            continue
        txt = read_text(path)

        txt = re.sub(
            r'facebook:\s*\[font color="lightsteelblue"\]\[r\]Teaching feeling mod by ichibikun\[resetfont\]',
            f'chat:[font color="lightsteelblue"]{CHAT_LINK}[resetfont]',
            txt,
            flags=re.IGNORECASE,
        )
        txt = re.sub(
            r'facebook:\s*\[r\]\[font color="lightsteelblue"\]Teaching feeling mod by ichibikun\[resetfont\]',
            f'chat:[font color="lightsteelblue"]{CHAT_LINK}[resetfont]',
            txt,
            flags=re.IGNORECASE,
        )

        # Chi khop nhan *out_xy o DAU DONG de khong an nham target="*out_xy"
        txt, count = re.subn(
            r'(?m)^\*out_xy\b.*?(?=\n\*save\b)',
            new_out_xy_block.rstrip("\n"),
            txt,
            count=1,
            flags=re.DOTALL,
        )
        if count == 0:
            raise RuntimeError(f"Khong tim thay block *out_xy trong {path}")
        write_text(path, txt)


def patch_fix_ks():
    path = os.path.join(BASE_DIR, "data", "scenario", "translate", "fix.ks")
    if not os.path.exists(path):
        raise RuntimeError(f"Not found: {path}")
    txt = read_text(path)

    txt = re.sub(
        r'Key nhập không đúng\..*?bài ghim\.\[p\]',
        f'Key nhập không đúng. Bạn hãy vào website [font color="0x05ffff"]{KEY_WEB_URL}[resetfont] '
        f'hoặc vào group chat:[font color="0x05ffff"]{CHAT_LINK}[resetfont] để lấy key.[p]',
        txt,
        flags=re.DOTALL,
    )

    new_code_block = f"""*code_
[commit][cm]
#Hệ thống
Đang xác thực key trên máy chủ, vui lòng chờ...
[iscript]
(function() {{
  var f = TYRANO.kag.stat.f;
  var rawKey = (f.codey !== undefined && f.codey !== null) ? String(f.codey).trim() : "";

  function kgJump(storage, target) {{
    TYRANO.kag.stat.is_strong_stop = false;
    TYRANO.kag.stat.is_wait = false;
    try {{ TYRANO.kag.layer.showEventLayer(); }} catch (e) {{}}
    TYRANO.kag.ftag.startTag("jump", {{ storage: storage, target: target }});
  }}

  if (!rawKey) {{
    f.code_ss = "non";
    f.kg_err_msg = "Vui lòng nhập key trước khi xác nhận.";
    setTimeout(function() {{ kgJump("H/before/reload.ks", "*bad_event_"); }}, 100);
    return;
  }}

  var deviceId = "UNKNOWN-IOS-DEVICE";
  try {{
    deviceId = localStorage.getItem("kg_device_id");
    if (!deviceId) {{
      deviceId = "IOS-" + Date.now().toString(36) + "-" + Math.random().toString(36).slice(2, 10).toUpperCase();
      localStorage.setItem("kg_device_id", deviceId);
    }}
  }} catch (e) {{}}

  fetch("{KEY_API_URL}", {{
    method: "POST",
    headers: {{ "Content-Type": "application/json" }},
    body: JSON.stringify({{
      key: rawKey,
      deviceId: deviceId,
      bundleId: "{BUNDLE_ID}"
    }})
  }})
  .then(function(res) {{
    return res.json();
  }})
  .then(function(data) {{
    if (data && data.ok === true) {{
      f.code_ss = "ful";
      f.vgf = 100;
      f.dhf = 100;
      f.gift = 100;
      f.pngt = 100;
      f.sin_t = 100;
      f.kg_err_msg = "";
      try {{
        localStorage.setItem("kg_verified_key", rawKey);
        if (data.expiresAt !== undefined && data.expiresAt !== null) {{
          localStorage.setItem("kg_expires_at", String(data.expiresAt));
        }}
      }} catch (e) {{}}
      kgJump("H/before/reload.ks", "*check_event");
    }} else {{
      f.code_ss = "non";
      f.kg_err_msg = (data && data.message) ? String(data.message) : "Key không đúng hoặc đã hết hạn.";
      kgJump("H/before/reload.ks", "*bad_event_");
    }}
  }})
  .catch(function() {{
    f.code_ss = "non";
    f.kg_err_msg = "Không thể kết nối máy chủ. Kiểm tra mạng!";
    kgJump("H/before/reload.ks", "*bad_event_");
  }});
}})();
[endscript]
[s]
"""

    txt, count = re.subn(r'(?m)^\*code_\b.*', new_code_block, txt, count=1, flags=re.DOTALL)
    if count == 0:
        raise RuntimeError("Khong tim thay nhan *code_ trong fix.ks")
    write_text(path, txt)


def patch_reload_ks():
    path = os.path.join(BASE_DIR, "data", "scenario", "H", "before", "reload.ks")
    if not os.path.exists(path):
        raise RuntimeError(f"Not found: {path}")
    txt = read_text(path)

    new_check_and_bad = f"""*check_event
[cm]
[chara_mod name="window" time="0" storage="00.png" ]
[chara_mod name="sub" time="0" storage="00.png" ]
[eval exp="f.code_ss='ful'"]
[vigina]
[if exp="f.code_w=='event5'"]
[_]Key đã được xác thực thành công. Toàn bộ nội dung bản full đã mở khóa.[p]
[eval exp="f.codex=0"]
[eval exp="f.codey=0"]
[eval exp="f.codey_=0"]
[eval exp="f.gh_z=0"]
[eval exp="f.gh_zx=0"]
[eval exp="f.code_w=0"]
[jump storage="intro/event.ks" target="*choice_5x"]
[else]
[_]Key đã được xác thực thành công. Toàn bộ nội dung bản full đã mở khóa.[p]
[eval exp="f.codex=0"]
[eval exp="f.codey=0"]
[eval exp="f.codey_=0"]
[eval exp="f.gh_z=0"]
[eval exp="f.gh_zx=0"]
[eval exp="f.code_w=0"]
[return_bace]
[endif]

*bad_event
[cm]
[_]Key nhập không đúng hoặc đã hết hạn.[r]
Hãy lấy key tại [font color="0x05ffff"]{KEY_WEB_URL}[resetfont] hoặc tham gia group chat:[font color="0x05ffff"]{CHAT_LINK}[resetfont].[p]
[if exp="f.code_w=='event5'"]
[jump storage="talk/words.ks" target="*event5_"][else]
[jump storage="talk/words.ks" target="*event5_cont"]
[endif]

*bad_event_
[cm]
[_][emb exp="f.kg_err_msg"][r]
Hãy lấy key tại [font color="0x05ffff"]{KEY_WEB_URL}[resetfont] hoặc tham gia group chat:[font color="0x05ffff"]{CHAT_LINK}[resetfont].[p]
[eval exp="f.gh_z='non'"]
[if exp="f.code_w=='event5'"]
[jump storage="talk/words.ks" target="*event5_"][else]
[jump storage="talk/words.ks" target="*event5_cont"]
[endif]"""

    # Chi khop nhan *check_event o DAU DONG de khong an nham [jump target="*check_event"]
    txt, count = re.subn(
        r'(?m)^\*check_event\b.*?(?=\n\*menu_button\b)',
        new_check_and_bad + "\n",
        txt,
        count=1,
        flags=re.DOTALL,
    )
    if count == 0:
        raise RuntimeError("Khong tim thay block *check_event trong reload.ks")
    write_text(path, txt)


def patch_ios_audio_and_screen():
    # 1. Doi .ogg -> .m4a trong toan bo file kich ban .ks
    scenario_dir = os.path.join(BASE_DIR, "data", "scenario")
    ks_patched = 0
    ogg_re = re.compile(r'\.ogg(?=[\s"\'\]\);]|$)', re.IGNORECASE)
    for root, _, files in os.walk(scenario_dir):
        for fn in files:
            if not fn.lower().endswith(".ks"):
                continue
            p = os.path.join(root, fn)
            txt = read_text(p)
            new_txt, n = ogg_re.subn(".m4a", txt)
            if n > 0:
                write_text(p, new_txt)
                ks_patched += 1
    print(f"[OK] Updated .ogg -> .m4a in {ks_patched} scenario files")

    # 2. Config.tjs: doi mediaFormatDefault -> m4a va ScreenRatio -> fit
    config_path = os.path.join(BASE_DIR, "data", "system", "Config.tjs")
    if os.path.exists(config_path):
        cfg = read_text(config_path)
        cfg = re.sub(
            r'(;mediaFormatDefault\s*=\s*["\']?)ogg(["\']?)',
            r'\1m4a\2',
            cfg,
            flags=re.IGNORECASE,
        )
        cfg = re.sub(
            r'(;ScreenRatio\s*=\s*["\']?)(?:fix|default)(["\']?)',
            r'\1fit\2',
            cfg,
            flags=re.IGNORECASE,
        )
        write_text(config_path, cfg)

    # 3. index.html: sua viewport + can giua full chieu cao cho iPhone 11 ngang + hook am thanh
    index_path = os.path.join(BASE_DIR, "index.html")
    if os.path.exists(index_path):
        html = read_text(index_path)

        html = re.sub(
            r'<meta\s+name=["\']viewport["\'][^>]*>',
            '<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, minimum-scale=1.0, user-scalable=no, viewport-fit=cover" />',
            html,
            count=1,
            flags=re.IGNORECASE,
        )

        if "__IOS_AUDIO_PATCH__" not in html:
            patch_head = """<style type="text/css">
html, body {
  width: 100%;
  height: 100%;
  margin: 0 !important;
  padding: 0 !important;
  background: #000 !important;
  overflow: hidden !important;
  position: fixed;
  inset: 0;
  touch-action: manipulation;
}
#tyrano_base {
  position: fixed !important;
  transform-origin: 0 0 !important;
  -webkit-transform-origin: 0 0 !important;
  margin: 0 !important;
}
</style>
<script type="text/javascript">
/* __IOS_AUDIO_PATCH__ */
(function() {
  // 1. Audio patch (.ogg -> .m4a + mo khoa autoplay iOS)
  function fixOgg(url) {
    return (typeof url === "string") ? url.replace(/\\.ogg(\\?.*)?$/i, ".m4a$1") : url;
  }
  var srcDesc = Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype, "src");
  if (srcDesc && srcDesc.set) {
    Object.defineProperty(HTMLMediaElement.prototype, "src", {
      get: function() { return srcDesc.get.call(this); },
      set: function(v) { return srcDesc.set.call(this, fixOgg(v)); },
      configurable: true
    });
  }
  var origSetAttr = Element.prototype.setAttribute;
  Element.prototype.setAttribute = function(name, value) {
    if (String(name).toLowerCase() === "src" && (this instanceof HTMLMediaElement || this.tagName === "SOURCE")) {
      value = fixOgg(value);
    }
    return origSetAttr.call(this, name, value);
  };
  var OrigAudio = window.Audio;
  if (OrigAudio) {
    window.Audio = function(src) {
      return (src !== undefined) ? new OrigAudio(fixOgg(src)) : new OrigAudio();
    };
    window.Audio.prototype = OrigAudio.prototype;
  }
  var pending = [];
  var origPlay = HTMLMediaElement.prototype.play;
  var origPause = HTMLMediaElement.prototype.pause;
  HTMLMediaElement.prototype.pause = function() {
    this._kgWantPlay = false;
    return origPause.apply(this, arguments);
  };
  HTMLMediaElement.prototype.play = function() {
    var self = this;
    self._kgWantPlay = true;
    var p = origPlay.apply(self, arguments);
    if (p && typeof p.catch === "function") {
      return p.catch(function(err) {
        if (err && err.name === "NotAllowedError" && self._kgWantPlay) {
          if (pending.indexOf(self) === -1) pending.push(self);
        }
      });
    }
    return p;
  };
  function unlockAudio() {
    var list = pending.splice(0, pending.length);
    list.forEach(function(el) {
      if (el._kgWantPlay) {
        try { origPlay.call(el).catch(function() {}); } catch (e) {}
      }
    });
  }
  window.addEventListener("touchstart", unlockAudio, true);
  window.addEventListener("click", unlockAudio, true);

  // 2. Auto-fit man hinh ngang cho iPhone 11 (khong cat day, tranh tai tho & thanh Home)
  function fitIPhoneScreen() {
    var active = document.activeElement;
    if (active && (active.tagName === "INPUT" || active.tagName === "TEXTAREA")) {
      return;
    }
    var base = document.getElementById("tyrano_base");
    if (!base) return;

    var scW = 1350;
    var scH = 900;
    try {
      if (window.TYRANO && TYRANO.kag && TYRANO.kag.config) {
        scW = parseInt(TYRANO.kag.config.scWidth, 10) || 1350;
        scH = parseInt(TYRANO.kag.config.scHeight, 10) || 900;
      }
    } catch (e) {}

    var vw = window.innerWidth || document.documentElement.clientWidth || 896;
    var vh = window.innerHeight || document.documentElement.clientHeight || 414;
    // Chua nhe mep duoi 10px cho thanh Home ao cua iPhone 11
    var safeBottom = (vw > vh && vh <= 450) ? 10 : 0;
    var availW = vw;
    var availH = Math.max(200, vh - safeBottom);

    var scale = Math.min(availW / scW, availH / scH);
    var dispW = scW * scale;
    var dispH = scH * scale;
    var left = Math.floor((availW - dispW) / 2);
    var top = Math.floor((availH - dispH) / 2);

    base.style.width = scW + "px";
    base.style.height = scH + "px";
    base.style.left = left + "px";
    base.style.top = top + "px";
    base.style.webkitTransform = "scale(" + scale + ")";
    base.style.transform = "scale(" + scale + ")";

    try {
      if (window.TYRANO && TYRANO.kag && TYRANO.kag.tmp) {
        TYRANO.kag.tmp.screen_info = {
          scale_x: scale,
          scale_y: scale,
          top: top,
          left: left,
          original_width: scW,
          original_height: scH,
          viewport_width: dispW,
          viewport_height: dispH
        };
      }
    } catch (e) {}
  }

  function hookTyranoFit() {
    try {
      if (window.tyrano && tyrano.base && !tyrano.base._kgHooked) {
        tyrano.base._kgHooked = true;
        tyrano.base.fitBaseSize = function() {
          fitIPhoneScreen();
        };
      }
    } catch (e) {}
    fitIPhoneScreen();
  }

  window.addEventListener("DOMContentLoaded", function() {
    hookTyranoFit();
    setTimeout(hookTyranoFit, 150);
    setTimeout(hookTyranoFit, 600);
  });
  window.addEventListener("load", function() {
    hookTyranoFit();
    setTimeout(hookTyranoFit, 300);
  });
  window.addEventListener("resize", function() {
    setTimeout(hookTyranoFit, 80);
  });
  window.addEventListener("orientationchange", function() {
    setTimeout(hookTyranoFit, 250);
  });
  document.addEventListener("focusout", function() {
    setTimeout(fitIPhoneScreen, 250);
  });
})();
</script>
"""
            if "<head>" in html:
                html = html.replace("<head>", "<head>\n" + patch_head, 1)
            else:
                html = patch_head + html
            write_text(index_path, html)


if __name__ == "__main__":
    patch_tb_web()
    patch_macro_links()
    patch_words()
    patch_fix_ks()
    patch_reload_ks()
    patch_ios_audio_and_screen()
    print("=== HOAN TAT VA KEYGATE + AM THANH + MAN HINH NGANG IP11 ===")

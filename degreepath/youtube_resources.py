"""YouTube-only free learning resources for the specialization roadmaps.

Kazem's rule (Dec 3 voice note): every course inside the specializations must
be free and from YouTube only.

Two layers per skill:
  1. CURATED: real Arabic YouTube playlists, mapped from
     degreepath/arabic_courses.py (links verified with YouTube oEmbed on
     2026-11-25) plus the three YouTube links already in seed.py.
  2. Fallback: a YouTube search link ("كورس <skill>") so every skill keeps at
     least one free YouTube resource even where we have no verified playlist.

apply_youtube_only() deletes every non-YouTube resource and fills the gaps.
Idempotent: safe at every startup.
"""

from urllib.parse import quote

CURATED = {
    "HTML/CSS": [
        ("Elzero: كورس CSS بالعربي", "https://www.youtube.com/playlist?list=PLDoPjvoNmBAzAeIcXA3_JsmSkPKOs9W-Y"),
        ("Elzero: كورس CSS3 بالعربي", "https://www.youtube.com/playlist?list=PLDoPjvoNmBAyEyQaHOHO1HJtmSgGt07VC"),
        ("عبدالرحمن جمال: كورس HTML وCSS كامل بالعربي", "https://www.youtube.com/playlist?list=PLknwEmKsW8OuN04Odt2sJqt4aAnkp-iYA"),
        ("Elzero Web School: كل قوائم الشرح بالعربي", "https://www.youtube.com/@ElzeroWebSchool/playlists"),
    ],
    "JavaScript": [
        ("عبدالرحمن جمال: كورس جافا سكريبت كامل", "https://www.youtube.com/playlist?list=PLknwEmKsW8OuTqUDaFRBiAViDZ5uI3VcE"),
        ("أكاديمية ترميز: جافا سكريبت من الصفر", "https://www.youtube.com/playlist?list=PLYyqC4bNbCIeLEjcSPO61bsGPKEvYceb0"),
    ],
    "React": [
        ("كودر شيار: دورة React كاملة بالعربي", "https://www.youtube.com/playlist?list=PLMTdZ61eBnypHk2R8xBGwk3Xwy8Ra5qjA"),
    ],
    "Node.js": [
        ("كودر شيار: دورة Node.js كاملة بالعربي", "https://www.youtube.com/playlist?list=PLMTdZ61eBnyp3LE99jMZ5qYI7TJfRFdUe"),
    ],
    "Git": [
        ("كودر شيار: كورس Git وGitHub شامل بالعربي", "https://www.youtube.com/playlist?list=PLMTdZ61eBnypdpBVn2kb-2yizuEL7Phyj"),
    ],
    "Python": [
        ("Codezilla: بايثون من الصفر للاحتراف بالعربي", "https://www.youtube.com/playlist?list=PLuXY3ddo_8nzrO74UeZQVZOb5-wIS6krJ"),
        ("عبدالرحمن جمال: بايثون للمبتدئين", "https://www.youtube.com/playlist?list=PLknwEmKsW8OsG8dnisr_-2WGyx7lpgGEE"),
        ("Codezilla: كل كورسات بايثون والبرمجة بالعربي", "https://www.youtube.com/@Codezilla/playlists"),
    ],
    "Software Engineering": [
        ("Programming Advices: أساسيات مهمة لكل مبرمج - المستوى الأول", "https://www.youtube.com/playlist?list=PL3X--QIIK-OHgMV2yBz3GLfM5d_5BxOSj"),
        ("Programming Advices: كل الكورسات بالعربي", "https://www.youtube.com/@ProgrammingAdvices/playlists"),
    ],
    "C++": [
        ("محمد الدسوقي: برمجة C++ للمبتدئين بالعربي", "https://www.youtube.com/playlist?list=PL1DUmTEdeA6IUD9Gt5rZlQfbZyAWXd-oD"),
    ],
    "Java": [
        ("محمد الدسوقي: برمجة Java للمبتدئين بالعربي", "https://www.youtube.com/playlist?list=PL1DUmTEdeA6K7rdxKiWJq6JIxTvHalY8f"),
    ],
    "SQL": [
        ("محمد الدسوقي: قواعد البيانات SQL بالعربي", "https://www.youtube.com/playlist?list=PL85D9FC9DFD6B9484"),
        ("Mobarmg: كورس Advanced SQL بالعربي", "https://www.youtube.com/playlist?list=PLzCpl3aBwaY7gmtzsQSn0bry1LDSKuJkj"),
    ],
    "Data Structures": [
        ("عادل نسيم: هياكل البيانات كاملة بالعربي", "https://www.youtube.com/playlist?list=PLCInYL3l2AajqOUW_2SwjWeMwf4vL4RSp"),
    ],
    "Algorithms": [
        ("محمود سامي: كورس الخوارزميات كامل بالعربي", "https://www.youtube.com/playlist?list=PLwCMLs3sjOY6KH-8c9F-lMWn-r02hyoV_"),
    ],
    "Docker": [
        ("Tresmerge: كورس Docker عملي بالعربي", "https://www.youtube.com/playlist?list=PLzNfs-3kBUJnY7Cy1XovLaAkgfjim05RR"),
    ],
    "Flutter": [
        ("Code With Ramy: كورس فلاتر كامل من الصفر", "https://www.youtube.com/playlist?list=PL8ZeRCFAAEvS4CicwrEKy2vmbm9glaLxZ"),
        ("ثروت سامي: كورس فلاتر للمبتدئين بالعربي", "https://www.youtube.com/playlist?list=PLGVaNq6mHinjCPki-3xraQdGWKVz7PhgI"),
    ],
    "Data Analysis": [
        ("Data & Code: علم البيانات بالعربي", "https://www.youtube.com/playlist?list=PLLNcX0YCuT05MHdF_cxOM8YptkkPOA6TJ"),
    ],
    "Machine Learning": [
        ("هشام عاصم: تعليم الآلة بالعربي", "https://www.youtube.com/playlist?list=PL6-3IRz2XF5Vf1RAHyBo4tRzT8lEavPhR"),
    ],
    "Generative AI": [
        ("مونستر للمعلوميات: دورة ChatGPT كاملة", "https://www.youtube.com/playlist?list=PLhbKjDcx_7aOxLTziGD5CJKVGFFe1hc6v"),
    ],
    "Prompt Engineering": [
        ("مونستر للمعلوميات: دورة ChatGPT كاملة", "https://www.youtube.com/playlist?list=PLhbKjDcx_7aOxLTziGD5CJKVGFFe1hc6v"),
    ],
    "Power BI": [
        ("محمد العسال: كورس Power BI كامل بالعربي", "https://www.youtube.com/playlist?list=PLXlHqMRg9lAZPJ5loaPck60I91kAwMhT3"),
        ("Fouad Zawadi: باور بي آي من الألف إلى الياء", "https://www.youtube.com/playlist?list=PL-qR2lCbzf-qKcSx6v7IVz30G5A711xKA"),
    ],
    "Excel": [
        ("محمد العسال: الكورس الكامل للإكسل", "https://www.youtube.com/playlist?list=PLXlHqMRg9lAYiiutr-Ou0J1uU20T-5a4-"),
        ("علمني أب: إكسل من الصفر حتى الاحتراف", "https://www.youtube.com/playlist?list=PLHEPOEqjBpoXTLxPvUBbiTtgPKZLM0UdI"),
    ],
    "Networking": [
        ("IT Dose: أساسيات ومفاهيم الشبكات بالعربي", "https://www.youtube.com/playlist?list=PL8s4OGp0649_e_Wbz5MlBgW5rBW-9hD0c"),
    ],
    "Cisco (CCNA)": [
        ("III-Networking: المنهاج العربي الكامل CCNA 200-301", "https://www.youtube.com/playlist?list=PLAqaqJU4wzYU_6EIzVoxHghQILgyY--yf"),
        ("Mohamed Moustafa: شرح CCNA بالعربي", "https://www.youtube.com/playlist?list=PLiBRXSnNzUuqXnxAGjU7vGLWFQjglIV31"),
    ],
    "Cybersecurity": [
        ("Secure The Humans: أساسيات الأمن السيبراني", "https://www.youtube.com/playlist?list=PLh2Jy0nKL_j1WZMzITHgUuzaadpSULlMm"),
    ],
    "Penetration Testing": [
        ("GenTiL Security: اكتشاف ثغرات المواقع للمبتدئين", "https://www.youtube.com/playlist?list=PLX621demLUSaA7ngeN7UfVzYJihHnEfv0"),
        ("Abdallah Elsokary: كالي لينكس من الألف إلى الياء", "https://www.youtube.com/playlist?list=PLEOFNTP51Gte-jhoj0hwbtYaXgW4u7lXu"),
    ],
    "Web Application Security": [
        ("GenTiL Security: اكتشاف ثغرات المواقع للمبتدئين", "https://www.youtube.com/playlist?list=PLX621demLUSaA7ngeN7UfVzYJihHnEfv0"),
    ],
    "Linux": [
        ("ITSoft: إدارة لينكس (Admin 1) بالعربي", "https://www.youtube.com/playlist?list=PLzX5QgA-zDK1VHsMKAuRNr6g-5Ky-xPUD"),
    ],
    "UI/UX Design": [
        ("عادل جبر: كورس Figma كامل بالعربي", "https://www.youtube.com/playlist?list=PL46oPSW-1dJocf6ILQW2GAsmwGoa85pzP"),
        ("Mina Boules: كورس UI/UX من الصفر بالعربي", "https://www.youtube.com/playlist?list=PLmQ0KfqeaHAuud_Aav-94nfToArf6Uh4K"),
    ],
    "Graphic Design": [
        ("عمرو عطاالله: كورس فوتوشوب كامل", "https://www.youtube.com/playlist?list=PLg9ps5Gu0MiBJt0okQBHazj6Zl6016BLa"),
    ],
    "Adobe Photoshop": [
        ("عمرو عطاالله: كورس فوتوشوب كامل", "https://www.youtube.com/playlist?list=PLg9ps5Gu0MiBJt0okQBHazj6Zl6016BLa"),
    ],
    "Adobe Illustrator": [
        ("عمرو عطاالله: كورس أدوبي إليستريتور", "https://www.youtube.com/playlist?list=PLg9ps5Gu0MiC_T2Spv3tMmmQjhpCrKC7Z"),
    ],
    "Digital Marketing": [
        ("محمد الفقي: كورس تسويق إلكتروني كامل مجانًا", "https://www.youtube.com/playlist?list=PLZlI60SbgqKeNfQ26bLJDcVF1sQQT20sT"),
    ],
    "Social Media Marketing": [
        ("سكوب: كورس سوشيال ميديا ماركتنج بالعربي", "https://www.youtube.com/playlist?list=PLjVJ8-uTaGNMw7nBZ12PcjBmZZ7UGXhqO"),
    ],
    "Accounting": [
        ("AccFlex: كورس المحاسب المالي المحترف المجاني", "https://www.youtube.com/playlist?list=PLj6g87I4C7yT9p9huQPg4rnDP3Hue-W-J"),
    ],
    "Cost Accounting": [
        ("AccFlex: كورس محاسبة التكاليف مجانًا", "https://www.youtube.com/playlist?list=PLj6g87I4C7yTVrg0qVk-ObI2XW2jtwZOs"),
    ],
    "Project Management": [
        ("SAYED MOHSEN: كورس إدارة المشاريع الاحترافية PMP", "https://www.youtube.com/playlist?list=PL_vSSyN7sdTHnsrdjU7viuPEe5icmZUCV"),
        ("Ayham Al-Mohtaseb: أساسيات إدارة المشاريع PMP", "https://www.youtube.com/playlist?list=PLn51C5h73AI68VNXbalvvJ55F_IdizWev"),
    ],
    "Human Resources": [
        ("د. خالد المحمد: إدارة الموارد البشرية من الألف للياء", "https://www.youtube.com/playlist?list=PL9A2itQYnIRCQnDPnRCXseS8D6vleFZ7X"),
    ],
    # Batch 2 (Dec 3): link-verified via YouTube oEmbed.
    "Communication": [
        ("أحمد سمير: مهارات الإلقاء وفن الخطابة بالعربي", "https://www.youtube.com/playlist?list=PL8ljRGxS_AnrIFIBwz4dt2Uvhkh169yo8"),
    ],
    "English": [
        ("كورس شامل لتعلم الإنجليزية من الصفر للمبتدئين", "https://www.youtube.com/playlist?list=PLRScf6QNM5oUQ_Ylm04pYqr3cCafbyKmQ"),
    ],
    "Report Writing": [
        ("د. محمد حلمي: أساسيات الكتابة العلمية", "https://www.youtube.com/playlist?list=PLgJmbz1SOqfYPCdxj58Vga-X0poW5Tdno"),
    ],
    "Problem Solving": [
        ("Programming Advices: الخوارزميات وحل المشاكل - المستوى الأول", "https://www.youtube.com/playlist?list=PL3X--QIIK-OEUIwbQU79V76RHelBUQKiz"),
    ],
    "Testing": [
        ("TM SQUARE: كورس ISTQB Foundation 4.0", "https://www.youtube.com/playlist?list=PLj5VKaW115t0LT-7DICjHkGuxdTEqFI91"),
    ],
    "REST APIs": [
        ("Coding-Future: شرح ASP.NET Core Web API بالعربي", "https://www.youtube.com/playlist?list=PLPZvv4Sjz6uF--BlonTmN3b1NdC2JdUC8"),
    ],
    "Business Analysis": [
        ("د. محمد سيف: كورس إدارة الأعمال", "https://www.youtube.com/playlist?list=PLb2l66-lkbaGLF0krEfIsHxkdqptgOLBD"),
    ],
    "Statistics": [
        ("شعبة الرياضيات: الاحتمال والإحصاء", "https://www.youtube.com/playlist?list=PLFFWg7B5q_ZDQZI4eDWPRVnVp_rtKygbp"),
    ],
    "ERP": [
        ("الريادة: سلسلة تعلم أودو 15 بالعربي (نظام ERP)", "https://www.youtube.com/playlist?list=PLkSSEAxs3kPUG6E7Bzl_fYIrGIIqzm_9M"),
    ],
    "Odoo": [
        ("الريادة: سلسلة تعلم أودو 15 بالعربي", "https://www.youtube.com/playlist?list=PLkSSEAxs3kPUG6E7Bzl_fYIrGIIqzm_9M"),
    ],
    "OOP": [
        ("Codezilla: البرمجة كائنية التوجه OOP بالعربي", "https://www.youtube.com/playlist?list=PLuXY3ddo_8nzUrgCyaX_WEIJljx_We-c1"),
    ],
    "Cloud Computing": [
        ("Huawei ICT Academy Egypt: كورس الحوسبة السحابية بالعربي", "https://www.youtube.com/playlist?list=PLuNK096Q36cYEKNJo3FNNNM2yOJuDQslC"),
    ],
    "Cloud Security": [
        ("InfosecTrain: كورس أمن السحابة", "https://www.youtube.com/playlist?list=PLOWdy-NBQHJsGVJJ0OpBpxTbPW1v99Y2a"),
    ],
    "Financial Analysis": [
        ("أحمد دحان: التحليل المالي كورس شامل مجاني", "https://www.youtube.com/playlist?list=PLC8mFdlem_idR3cZFhMO3_WBWdp7QWjWV"),
    ],
    "Azure": [
        ("محمد زهدي: Microsoft Azure Fundamentals AZ-900 بالعربي", "https://www.youtube.com/playlist?list=PLDxVq3TlR9y3D61tEq4BbRZ8f5bv2_PFt"),
    ],
    "Active Directory": [
        ("محمد زهدي: Windows Server Administration (MCSA) بالعربي", "https://www.youtube.com/playlist?list=PLDxVq3TlR9y2sMXaL_yLp-r6pUpevgC-w"),
    ],
    "Windows Server": [
        ("محمد الطناني: Windows Server 2022 شرح بالعربي", "https://www.youtube.com/playlist?list=PLLlr6jKKdyK1llkvqlu4DSqtYN46fQo92"),
    ],
}

_YT = ("youtube.com", "youtu.be")


def _is_youtube(url):
    return any(d in url for d in _YT)


def apply_youtube_only(db):
    """Make every specialization resource free and YouTube-only.

    Runs after the base seeds. Deletes all non-YouTube resources, inserts the
    curated playlists, and gives every skill without a YouTube link a YouTube
    search link so no roadmap step is left empty.
    """
    db.execute(
        "DELETE FROM resources WHERE url NOT LIKE '%youtube.com%' AND url NOT LIKE '%youtu.be%'"
    )

    for name, items in CURATED.items():
        row = db.execute("SELECT id FROM skills WHERE name = ?", (name,)).fetchone()
        if not row:
            continue
        sid = row["id"]
        for title, url in items:
            exists = db.execute(
                "SELECT 1 FROM resources WHERE skill_id = ? AND url = ?", (sid, url)
            ).fetchone()
            if not exists:
                db.execute(
                    "INSERT INTO resources (skill_id, title, url, kind) VALUES (?, ?, ?, 'video')",
                    (sid, title, url),
                )

    # drop search-link fallbacks from skills that now have a curated link
    db.execute(
        "DELETE FROM resources WHERE url LIKE '%results%search_query%' AND skill_id IN ("
        "SELECT DISTINCT skill_id FROM resources WHERE (url LIKE '%youtube.com%' OR url LIKE '%youtu.be%')"
        " AND url NOT LIKE '%results?search_query%')"
    )

    for r in db.execute("SELECT id, name, name_ar FROM skills").fetchall():
        has = db.execute(
            "SELECT 1 FROM resources WHERE skill_id = ? AND (url LIKE '%youtube.com%' OR url LIKE '%youtu.be%') LIMIT 1",
            (r["id"],),
        ).fetchone()
        if has:
            continue
        ar = r["name_ar"] or r["name"]
        db.execute(
            "INSERT INTO resources (skill_id, title, url, kind) VALUES (?, ?, ?, 'video')",
            (r["id"], "كورسات " + ar + " على يوتيوب",
             "https://www.youtube.com/results?search_query=" + quote("كورس " + ar)),
        )

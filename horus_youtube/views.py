
import yt_dlp
import re
from django.shortcuts import render
from .models import DownloadStats

def youtube_home(request):
    # جلب العداد أو إنشاؤه إذا كان الموقع جديداً
    stats, created = DownloadStats.objects.get_or_create(id=1)
    context = {'total_counts': stats.total_downloads}
    
    if request.method == "POST":
        url = request.POST.get("url")
        
        # 1. فحص الرابط (Regex) للتأكد أنه يوتيوب
        youtube_regex = r"^(https?\:\/\/)?(www\.)?(youtube\.com|youtu\.be)\/.+$"
        if not re.match(youtube_regex, url):
            context.update({'error': "عذراً، هذا ليس رابط يوتيوب صحيح! تأكد من نسخ الرابط من المتصفح."})
            return render(request, 'horus_youtube/index.html', context)

        try:
            # 2. إعدادات yt-dlp لاستخراج الجودات بدون تحميل وبدون بلاي ليست
            ydl_opts = {
                'noplaylist': True,
                'quiet': True,
                'no_warnings': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                # تصفية الصيغ (فيديو + صوت معاً في ملف MP4)
                formats = []
                for f in info.get('formats', []):
                    # نختار فقط الملفات التي تحتوي فيديو وصوت وصيغتها mp4
                    if f.get('ext') == 'mp4' and f.get('vcodec') != 'none' and f.get('acodec') != 'none':
                        formats.append({
                            'resolution': f.get('resolution') or f.get('format_note'),
                            'url': f.get('url'),
                            'filesize': round(f.get('filesize', 0) / 1048576, 2) if f.get('filesize') else "غير معروف"
                        })

                # 3. تحديث عداد التحميلات عند النجاح
                stats.total_downloads += 1
                stats.save()

                context.update({
                    'title': info.get('title'),
                    'thumbnail': info.get('thumbnail'),
                    'duration': info.get('duration_string'),
                    'formats': formats[::-1], # عرض الجودة الأعلى أولاً
                    'success': True,
                    'total_counts': stats.total_downloads
                })
        except Exception as e:
            context.update({'error': "فشل استخراج البيانات. قد يكون الفيديو خاصاً أو محظوراً في بلدك."})
            
    return render(request, 'horus_youtube/index.html', context)
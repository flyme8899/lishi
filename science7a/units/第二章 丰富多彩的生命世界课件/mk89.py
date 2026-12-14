import io
m=open('js/micro.js',encoding='utf-8').read()
s=open('js/slide.js',encoding='utf-8').read()
open('parts/89_js_3d.html','w',encoding='utf-8').write(
  '<script>/*@inline vendor/three.min.js*/</script>\n<script>\n'+m+'\n</script>\n<script>\n'+s+'\n</script>\n')
print('89 rebuilt')

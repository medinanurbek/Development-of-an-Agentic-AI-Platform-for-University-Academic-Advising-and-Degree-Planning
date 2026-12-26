"""Reuse the PA2 visual design while keeping the submitted prototype unchanged."""
from pathlib import Path

folder = Path(__file__).resolve().parent
script = (folder/'auth.js').read_text('utf8')
prototype = folder.parents[2]/'apps/pa2-ux/index.html'


def page():
    html = prototype.read_text('utf8')
    html = '\n'.join(line for line in html.splitlines() if not line.startswith(
        ('const key=', 'try{s=JSON.parse(localStorage', 'function save()', 'function signOut()',
         'function resetDemo()', 'const initial=', 'function account()')))
    html = html.replace('let s=initial()', 'let s=null')
    html = html.replace('Medina Nurbek','${esc(user.name)}').replace("'Welcome, Medina'", "'Welcome, '+esc(user.name)")
    html = html.replace('Reset demo','Sign out').replace('resetDemo()', 'signOut()').replace("${i('reset')}<span class=\"name\">Sign out", "${i('exit')}<span class=\"name\">Sign out")
    start = html.index('${canSave?')
    html = html[:start]+'Changes are stored in your local PostgreSQL account. '+html[html.index('Please use fictional',start):]
    html = html.replace("toast('Draft saved · Confirm to update GPA')","afterSave('Draft saved · Confirm to update GPA')").replace("toast('Revision '+s.rev+' confirmed')","afterSave('Revision '+s.rev+' confirmed')")
    html = html.replace('<body>', '<body>'+ (folder/'login.html').read_text('utf8'))
    before, end = html.rsplit('\nrender()\n</script>',1)
    return before+'\n</script><script src="/auth.js"></script>'+end


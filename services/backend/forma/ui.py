"""Reuse the PA2 visual design while keeping the submitted prototype unchanged."""
from pathlib import Path

folder = Path(__file__).resolve().parent
script = (folder/'auth.js').read_text('utf8') + '\n' + (folder/'import.js').read_text('utf8')
prototype = folder.parents[2]/'apps/pa2-ux/index.html'
script += '\n' + (folder/'audit.js').read_text('utf8')


def degree_view(html):
    html = html[:html.index('function audit(){')] + html[html.index('function rules(){'):]
    html = html.replace('</head>', '<style>'+ (folder/'audit.css').read_text('utf8') +'</style></head>')
    html = html.replace("'home','calc','compare'", "'home','calc','compare','audit'")
    html = html.replace('The audit and planner use separate PA2 examples so each task can be replayed independently.',
                        'Degree audit uses the confirmed record and the public AITU catalogue. The planner uses a separate example.')
    html = html.replace("Fictional rules for the PA2 examples · No official AITU policy claims.",
                        "Working assumptions and catalogue references.")
    html = html.replace("Software Engineering · Demo v1", "Software Engineering")
    start = html.index("'<h3>§ 3.1")
    html = html[:start] + "auditRules()+btn('View degree audit'" + html[html.index(",\"go('audit')\"",start):]
    html = html.replace("the D02 audit", "your degree audit").replace("the sample degree audit", "your degree audit")
    start = html.index(' if(/audit|missing')
    html = html[:start] + ' if(/audit|missing|graduat|остал|выпуск/i.test(q))answers.push(auditAnswer())' + html[html.index('\n',start):]
    return html


def page():
    html = prototype.read_text('utf8')
    html = '\n'.join(line for line in html.splitlines() if not line.startswith(
        ('const key=', 'try{s=JSON.parse(localStorage', 'function save()', 'function signOut()',
         'function resetDemo()', 'const initial=', 'function account()')))
    html = html.replace('let s=initial()', 'let s=null')
    html = html.replace("btn('Demo data'", "btn(['record','home','calc','compare'].includes(page)?'Local account':'Demo data'")
    html = html.replace('Prototype guide','Workspace guide').replace(
        'Explore a fictional Software Engineering intake. Grades, course names and policies are examples.',
        'Your record contains confirmed entries from manual input, sample data or a transcript.')
    html = html.replace('Please use fictional data only.', 'Remove personal identifiers before uploading.')
    html = html.replace('Medina Nurbek','${esc(user.name)}').replace("'Welcome, Medina'", "'Welcome, '+esc(user.name)")
    html = html.replace('Reset demo','Sign out').replace('resetDemo()', 'signOut()').replace("${i('reset')}<span class=\"name\">Sign out", "${i('exit')}<span class=\"name\">Sign out")
    start = html.index('${canSave?')
    html = html[:start]+'Changes are stored in your local PostgreSQL account. '+html[html.index('Remove personal identifiers',start):]
    html = html.replace("toast('Draft saved · Confirm to update GPA')","afterSave('Draft saved · Confirm to update GPA')").replace("toast('Revision '+s.rev+' confirmed')","afterSave('Revision '+s.rev+' confirmed')")
    html = html.replace('<body>', '<body>'+ (folder/'login.html').read_text('utf8') + (folder/'import.html').read_text('utf8'))
    html = html.replace("Use sample course attempts only. Confirm changes to update your GPA.",
                        "Upload an AITU transcript or enter courses manually.")
    html = html.replace("btn('Add course','attempt(-1)','plus','btn dark')",
                        "btn('Add course','attempt(-1)','plus')+uploadButton()")
    html = html.replace('Demo policy v1 · Includes failed attempts','Weighted by graded credits')
    html = html.replace('<div class="line between mt"><h2>${s.draft?', '''${s.grades.some(r=>r.length>4)?termBadges(user.summary):''}
 <div class="line between mt"><h2>${s.draft?''')
    html = html.replace('list.map(([k,t,c,g],j)', 'list.map(([k,t,c,g,title,pct,letter],j)')
    html = html.replace('${esc(k)} · ${esc(course(k))}', "${esc(title||k+' · '+course(k))}")
    html = html.replace('Term ${t} · ${c} credits</small>', "Term ${t} · ${c} credits${letter?' · '+esc(letter)+' · '+pct+'%':''}</small>")
    html = html.replace("'Edit '+course(k),`<form", "'Edit '+esc(list[j]?.[4]||course(k)),`<form")
    html = html.replace('s.draft=(s.draft||s.grades).slice();if(j<0)', '''
 s.draft=(s.draft||s.grades).slice()
 const old=s.draft[j]
 if(r && old?.[4])r.push(old[4],old[3]===r[3]?old[5]:null,old[3]===r[3]?old[6]:null)
 if(j<0)''')
    before, end = degree_view(html).rsplit('\nrender()\n</script>',1)
    return before+'\n</script><script src="/auth.js"></script>'+end


"""Reuse the PA2 visual design while keeping the submitted prototype unchanged."""
from pathlib import Path
import json
from languages import LABELS

folder = Path(__file__).resolve().parent
script = 'const labels = new Map('+json.dumps(list(LABELS.items()),ensure_ascii=False)+')\n'
script += (folder/'languages.js').read_text('utf8')+'\n'
script += (folder/'auth.js').read_text('utf8') + '\n' + (folder/'import.js').read_text('utf8')
prototype = folder.parents[2]/'apps/pa2-ux/index.html'
script += '\n' + (folder/'audit.js').read_text('utf8')
script += '\n' + (folder/'plan.js').read_text('utf8') + '\n' + (folder/'placement.js').read_text('utf8')
script += '\n' + (folder/'advisor.js').read_text('utf8')
script += '\n' + (folder/'masters.js').read_text('utf8')


def planner_view(html):
    html = html[:html.index('function notifications(){')] + html[html.index('function overview(){'):]
    html = html.replace('</head>', '<style>'+ (folder/'plan.css').read_text('utf8') +'</style></head>')
    html = html.replace('s.plan.flat().length*5',"activePlan()?.credits??'—'")
    html = html.replace("'Plan conflicts'", "'Plan checks'")
    html = html.replace('The planner uses a separate example.', 'The planner schedules outstanding slots under user-entered or example assumptions.')
    html = html.replace('Repair a prerequisite conflict','Schedule remaining courses')
    start = html.index(" '<h3>§ 2.1")
    html = html[:start] + ' planGuide(),' + html[html.index('\n',start):]
    html = html.replace("Source · PA2 acceptance cases, ","Reference · ").replace(
        "P01–P08, default offering calendar","Planner settings · unverified").replace("D01–D04","Public AITU catalogue")
    start = html.index(' if(/plan|план')
    html = html[:start] + ' if(/plan|план/i.test(q))answers.push(planAnswer())' + html[html.index('\n',start):]
    start = html.index(' if(/prereq|пререк')
    html = html[:start] + """ if(/prereq|пререк/i.test(q))answers.push([planSummary(),...Object.values(activePlan()?.courses||{}).slice(0,15).map(c=>c.title+' · '+planRulesText(c))].join('\\n'))""" + html[html.index('\n',start):]
    return html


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
    before, end = planner_view(degree_view(html)).rsplit('\nrender()\n</script>',1)
    before=before[:before.index('function chat(){')]
    before=before.replace('</head>','<style>'+(folder/'masters.css').read_text('utf8')+'</style></head>')
    before=before.replace("const paths={","const paths={masters:'M2 9 12 4l10 5-10 5L2 9m4 2v6q6 5 12 0v-6m4-2v8',")
    before=before.replace("book:'Academic rules'","book:'Academic rules',masters:'Master’s'")
    before=before.replace("'record','audit'])","'record','audit','masters'])")
    before=before.replace('chat:chat})[page]', 'chat:chat,masters:mastersHome})[page]')
    before=before.replace('</head>','<style>'+(folder/'advisor.css').read_text('utf8')+'</style></head>')
    before=before.replace("chat:'Academic advisor'","chat:'AI Advisor'")
    before=before.replace("'home','calc','compare','audit'", "'home','calc','compare','audit','chat','masters'")
    before=before.replace('Advisor responses use local rules.', 'AI Advisor uses a local model and verified calculations. Check unverified assumptions with your advisor.')
    before=before.replace('</head>','<style>'+(folder/'languages.css').read_text('utf8')+'</style></head>')
    before=before.replace('<div class="flex">${btn([\'record\'', '<div class="flex">${languageMenu()}${btn([\'record\'')
    before=before.replace("l+' · revision '+rev+' · '+c+' credits × '+g+' · GPA '+fix((p+c*g)/(w+c))","localText(l)+' · '+localText('revision '+rev)+' · '+localText(c+' credits × '+g)+' · GPA '+fix((p+c*g)/(w+c))")
    return before+'\n</script><script src="/auth.js"></script>'+end


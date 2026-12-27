"""Versioned, locally curated application guide. No student data leaves Forma."""
from datetime import datetime, timezone, timedelta
import re
from typing import Literal, Annotated
from pydantic import BaseModel, ConfigDict, Field, model_validator
from degree import audit
from transcript import totals
from languages import kk, translate

SNAPSHOT = '2026-12-27'
KZ = timezone(timedelta(hours=5))
PROGRAMS = [
    ('aitu-se','AITU','Secure Software Engineering','7M06106','security','BD-18 MD-1 BD-7 BD-4 BD-19'),
    ('aitu-ai','AITU','Applied Artificial Intelligence','7M06108','ai','BD-3 BD-16 BD-9 BD-2 MD-13'),
    ('aitu-data','AITU','Applied Data Analytics','7M06103','data','BD-16 BD-7 BD-12 BD-3 MD-11'),
    ('aitu-cs','AITU','Computer Science and Engineering','7M06105','software','BD-4 BD-9 BD-18 MD-1 MD-2'),
    ('nu-ds','NU','MSc in Data Science','','data','BD-16 BD-3 BD-2 BD-7 BD-9'),
    ('nu-cs','NU','MSc in Computer Science','','software','BD-9 BD-4 BD-18 BD-7 MD-4'),
    ('aalto-cs','Aalto','Computer Science, MSc (Technology)','','software','BD-9 BD-6 BD-3 MD-1 BD-7'),
]
SCHOOLS = {
 'AITU':dict(
    university='Astana IT University',country='Kazakhstan',
    requirements='M094 · Higher education diploma. Comprehensive testing (CT) includes algorithms and data structures, and databases. Check test exemptions separately.',
    funding='State educational grant · CT-based competition. Meeting thresholds allows consideration, not an award. Confirm quotas and grant filing dates separately.',
    funding_ru='Государственный грант по конкурсу КТ. Квоту и срок подачи на грант уточни отдельно.',
    documents=['Diploma with supplement and copies','ID, photos and medical form 075','CT certificate or accepted alternative','Upload in My DU and arrange original documents','Verify the full list and grant competition dates'],
    docs_ru=['Диплом с приложением и копии','Удостоверение, фотографии и справка 075','Сертификат КТ или допустимая замена','Загрузить документы в My DU и подготовить оригиналы','Проверить полный список и даты конкурса грантов'],
    links={'Admission & CT':'https://astanait.edu.kz/ru/master','Programme codes':'https://astanait.edu.kz/en/master',
           'CT format':'https://prod.testcenter.kz/?lang=ru&page_id=16392'}),
 'NU':dict(
    university='Nazarbayev University',country='Kazakhstan',
    requirements='SCAI · Bachelor’s degree or equivalent. Final-year applicants can submit a current official transcript. TOEFL equivalents or discretionary English exemptions may apply. GRE/GMAT optional.',
    funding='Apply via the financial support competition. NU educational grant for eligible Kazakh citizens. International applicants should check separate scholarship routes. Selection is competitive.',
    funding_ru='Конкурс финансовой поддержки NU. Гражданам РК стоит проверить образовательный грант NU, иностранным кандидатам — отдельные стипендии.',
    documents=['Official transcript and degree status','English test report or exemption evidence','Check referee requests and programme documents','Select financial support route','Complete application and verify submission'],
    docs_ru=['Официальный транскрипт и подтверждение статуса обучения','Сертификат по английскому или подтверждение освобождения','Проверить рекомендации и документы программы','Выбрать вариант финансовой поддержки','Заполнить заявку и проверить отправку'],
    links={'SCAI requirements':'https://nu.edu.kz/admissions/how-to-apply/masters/financial-aid-end-scholarships-masters/',
           '2027 dates':'https://nu.edu.kz/announcement/online-application-for-the-nu-masters-programs-and-doctor-of-medicine-program-for-the-2027-2028-academic-year-is-open/',
           'Financial support':'https://nu.edu.kz/admissions/fees-and-funding/','Scholarships':'https://seds.nu.edu.kz/funding_scholarships',
           'International awards':'https://nu.edu.kz/other/frequently-asked-questions/admissions/'}),
 'Aalto':dict(
    university='Aalto University',country='Finland',
    requirements='Relevant bachelor’s degree awarded by 31 July 2027. Excellent academic results assessed in context. Check maths, programming, algorithms, databases, theory of computation, operating systems, networks, distributed systems and software engineering.',
    funding='Aalto Excellence Scholarship · limited competitive tuition waivers for eligible fee-paying applicants. Request on the programme application. Budget separately for living costs.',
    funding_ru='Aalto Excellence Scholarship — конкурс на освобождение от платы за обучение для подходящих платных кандидатов. Отметь в основной заявке. Проживание отдельно.',
    documents=['Official transcript and degree documents','CV and motivation letter in English','AI-use declaration','English evidence sent by deadline','Check tuition liability and request waiver on application','Check general and country-specific attachments'],
    docs_ru=['Официальный транскрипт и документы об образовании','Резюме и мотивационное письмо на английском','Декларация об использовании ИИ','Подтверждение знания английского до дедлайна','Проверить платность обучения и возможность запросить стипендию','Проверить общие требования и приложения по стране'],
    links={'Programme & funding':'https://www.aalto.fi/en/study-options/computer-science-master-of-science-technology',
           'Deadlines':'https://www.aalto.fi/en/admission-services/apply-to-masters-programmes',
           'English':'https://www.aalto.fi/en/admission-services/language-requirements-in-masters-admissions'})
}
BAND=Annotated[float,Field(ge=0,le=9,multiple_of=.5,allow_inf_nan=False)]
SCORE=Annotated[int,Field(ge=0,le=150,strict=True)]
class Preferences(BaseModel):
    model_config=ConfigDict(extra='forbid')
    focus:Literal['any','software','security','data','ai']='any'
    country:Literal['any','Kazakhstan','Finland']='any'
    nu_route:Literal['unknown','domestic','international']='unknown'
    aalto_fee:Literal['unknown','liable','exempt']='unknown'
    overall:BAND|None=None
    writing:BAND|None=None
    reading:BAND|None=None
    listening:BAND|None=None
    speaking:BAND|None=None
    ct:SCORE|None=None
    language:SCORE|None=None
    first:SCORE|None=None
    second:SCORE|None=None
    readiness:SCORE|None=None
    saved:list[str]=Field(default_factory=list,max_length=7)
    done:dict[str,list[int]]=Field(default_factory=dict,max_length=7)

    @model_validator(mode='after')
    def validate_profile(self):
        limits={p[0]:len(SCHOOLS[p[1]]['documents']) for p in PROGRAMS}
        if (set(self.saved)-limits.keys() or len(self.saved)!=len(set(self.saved))
                or any(k not in limits or len(set(items))!=len(items)
                       or any(i not in range(limits[k]) for i in items) for k,items in self.done.items())):
            raise ValueError('Invalid programme or checklist item')
        scores=[self.language,self.first,self.second,self.readiness]
        maxima=[50,30,40,30]
        total=sum(x for x in scores if x is not None)
        available=sum(m for x,m in zip(scores,maxima) if x is None)
        if any(x is not None and x>m for x,m in zip(scores,maxima)):
            raise ValueError('Invalid CT section score.')
        if self.ct is not None and not total<=self.ct<=total+available:
            raise ValueError('CT sections must agree with your total.')
        if available==0 and self.ct is None:
            self.ct=total
        return self


def deadlines(school,now):
    if school=='NU':
        return 'TBA','2027–28 · Application deadline not specified in the announcement. Check the admissions portal.', '2027–28 · Дата в объявлении не указана. Проверь портал NU.'
    if school=='AITU':
        return 'Annual window','Summer CT registration 1 Jun–8 Jul, winter 28 Oct–10 Nov. Annual guidance only. Confirm 2027 dates.', 'Регистрация на КТ по ежегодному графику 1 июня – 8 июля или 28 октября – 10 ноября. Уточни даты 2027 года.'
    start=datetime.fromisoformat('2026-12-07T09:00:00+02:00')
    end=datetime.fromisoformat('2027-01-05T23:59:00+02:00')
    docs=datetime.fromisoformat('2027-01-12T23:59:00+02:00')
    status='Upcoming' if now<start else 'Open' if now<=end else 'Closed'
    ru={'Upcoming':'Приём ещё не начался','Open':'Идёт приём','Closed':'Приём завершён'}[status]
    return status,('Application and waiver request by 5 Jan 2027, 23:59 UTC+2 (6 Jan, 02:59 Astana). '
                   'Documents and language results by 12 Jan 2027, 23:59 UTC+2. '+('Document window closed.' if now>docs else '')),(
        ru+'. Заявка и запрос стипендии до 5 января 2027, 23:59 UTC+2. Документы до 12 января, 23:59 UTC+2.')


def funding_check(school,prefs,checks,phase):
    if school=='AITU':
        if any(x['status']=='Below' for x in checks):
            return 'Below a listed CT minimum. Check a retake or exemption.', 'Есть результат ниже порога КТ. Проверь возможность пересдачи или освобождения.'
        if any(x['status']=='Unknown' for x in checks):
            return 'Complete the CT scores to check competition thresholds.', 'Внеси недостающие результаты КТ для проверки порогов.'
        return 'Listed CT thresholds met. Verify grant competition registration.', 'Пороги КТ выполнены. Уточни регистрацию на конкурс грантов.'
    if school=='NU':
        if prefs['nu_route']=='international':
            return 'Check the competitive Abay Kunanbayev scholarship and citizenship-based awards.', 'Проверь стипендию Abay Kunanbayev и частичные стипендии для иностранных кандидатов.'
        if prefs['nu_route']=='domestic':
            return 'Check the NU educational grant through the financial support route.', 'Проверь образовательный грант NU через конкурс финансовой поддержки.'
        return 'Select your applicant route to narrow the funding options.', 'Укажи категорию поступающего для подбора финансирования.'
    if phase=='Closed':
        return 'The application period for this waiver has closed.', 'Срок запроса стипендии для этого набора истёк.'
    if prefs['aalto_fee']=='exempt':
        return 'Fee-exempt applicants cannot apply for this tuition waiver.', 'При освобождении от оплаты эта стипендия недоступна.'
    if prefs['aalto_fee']=='liable':
        return 'Check the waiver option on the application before the deadline.', 'Проверь возможность запросить освобождение от оплаты в заявке до дедлайна.'
    return 'First confirm whether tuition fees apply to you.', 'Сначала уточни, обязана ли ты оплачивать обучение.'


def catalogue(state,prefs,now=None):
    now=now or datetime.now(timezone.utc)
    a=audit(state['grades'],state['rev'])
    gpa=totals(state['grades'])['gpa']
    marks={r[0]:r[3] for r in state['grades']}
    matched={r['id']:r['match'] for r in a['slots'] if r['status']=='Completed'}
    cards=[]
    for key,school,name,code,focus,topics in PROGRAMS:
        info=SCHOOLS[school]
        links=dict(info['links'])
        if school=='NU':
            links['Programme']='https://scai.nu.edu.kz/msc-'+key.split('-')[1]
        evidence=[matched[k] for k in topics.split() if k in matched]
        # Keep track alternatives relevant. A different elective in the same slot is not evidence.
        if key=='aitu-data':
            evidence=[r for r in evidence if r!=matched.get('MD-11') or 'storage' in r['title'].lower() or 'database' in r['title'].lower()]
        evidence.sort(key=lambda r:-(marks[r['key']] or 0))
        checks=[]
        def check(label,value,threshold):
            checks.append(dict(label=label,value=value,min=threshold,
                               status='Unknown' if value is None else 'Met' if value>=threshold else 'Below'))
        if school=='AITU':
            for label,field,m in [('CT total','ct',75),('Foreign language','language',25),('Subject 1','first',7),('Subject 2','second',7),('Readiness','readiness',7)]:
                check(label,prefs[field],m)
        else:
            if school=='NU':
                check('CGPA',gpa,2.5)
            check('IELTS Academic',prefs['overall'],6 if school=='NU' else 6.5)
            check('Writing',prefs['writing'],6)
            if school=='NU':
                for field in ['reading','listening','speaking']:
                    check(field.title(),prefs[field],5.5)
        phase,dates,dates_ru=deadlines(school,now)
        funding_note,note_ru=funding_check(school,prefs,checks,phase)
        count=sum(c['status']=='Below' for c in checks)
        fit=(3 if focus==prefs['focus'] else 0)+sum(1+(marks[m['key']] or 0)/4 for m in evidence)
        cards.append(dict(**{k:v for k,v in info.items() if k!='links'},links=links,id=key,school=school,
            name=name,code=code,focus=focus,phase=phase,dates=dates,dates_ru=dates_ru,
            evidence=[dict(name=m['title'],points=marks[m['key']]) for m in evidence],
            funding_note=funding_note,note_ru=note_ru,checks=checks,below=count,rank=round(fit,3)))
    cards.sort(key=lambda c:(c['phase']=='Closed',bool(c['below']),-c['rank'],c['id']))
    return dict(snapshot=SNAPSHOT,asOf=now.astimezone(KZ).date().isoformat(),revision=state['rev'],
                gpa=gpa,remaining=a['left'],cards=cards,prefs=prefs)


def recommend(question,report,ru,previous_ids=(),language=None):
    language=language or ('ru' if ru else 'en')
    q=question.lower()
    if 'қазақстан' in q:
        q+=' kazakhstan'
    if 'деректер' in q:
        q+=' data'
    if 'бағдарламалық' in q:
        q+=' software'
    if 'қауіпсіз' in q:
        q+=' security'
    schools=[k for k,pat in [('AITU',r'aitu|аиту'),('NU',r'\bnu\b|назарбаев|nazarbayev|\bв ну\b'),('Aalto',r'aalto|аалто|финлянд|finland')] if re.search(pat,q)]
    country='Kazakhstan' if re.search('казахстан|kazakhstan',q) else report['prefs']['country']
    cards=[c for c in report['cards'] if (c['school'] in schools if schools else country in ('any',c['country']))]
    focus=next((f for f,p in [('data','data|анализ[ау]? данных|аналитик'),('security','secur|безопас'),('ai',r'\bai\b|интеллект|\bии\b'),('software','software|разработ') ] if re.search(p,q)),None)
    if focus:
        cards.sort(key=lambda c:(c['phase']=='Closed',c['focus']!=focus))
    exact=[c for c in report['cards'] if c['name'].lower() in q or (c['code'] and c['code'].lower() in q)]
    # Show a range of funding routes when the question requests grants.
    if re.search('грант|grant|funding|scholar|дедлайн|deadline|мерзім|қаржыландыр',q) and not focus and len(schools)!=1:
        first={}
        for card in cards:
            first.setdefault(card['school'],card)
        cards=list(first.values())
    selected=exact[:3] or cards[:3]
    if previous_ids and not (exact or schools or focus or re.search('казахстан|kazakhstan',q)):
        previous_cards=[c for c in report['cards'] if c['id'] in previous_ids]
        if previous_cards:
            selected=previous_cards
    if focus and not exact and any(c['focus']==focus for c in cards):
        selected=[c for c in cards if c['focus']==focus][:3]
    def tr(r,e):
        return r if ru else kk(e) if language=='kk' else e
    head=tr('Ориентиры на 2027 год. Подбор по предметам и интересам, без прогноза зачисления.', '2027 shortlist by subjects and interests. Admission and funding are competitive.')
    if focus and not exact and not any(c['focus']==focus for c in selected):
        head+=' '+tr('По этому направлению совпадений нет. Ниже альтернативы.', 'No field match here. These are alternatives.')
    if not any(c['evidence'] for c in selected):
        head+=' '+tr('Нет совпадений по предметам. Подтверди транскрипт и укажи интересы.', 'No subject matches yet. Confirm your transcript and set your interests.')
    lines=[head]
    if report['gpa'] is not None:
        lines.append(f"GPA {report['gpa']:.2f} · "+tr('До завершения бакалавриата по аудиту осталось кредитов','Remaining bachelor credits in the audit')+f" — {report['remaining']}.")
    for c in selected:
        evidence=', '.join(x['name'] for x in c['evidence'][:2])
        gaps=[f"{translate(x['label'],language)} {x['value'] if x['value'] is not None else '?'} / ≥ {x['min']}" for x in c['checks'] if x['status']!='Met']
        hint=tr('Проверь','Check')+' · '+', '.join(gaps) if gaps else tr('Числовые пороги выполнены. Проверь остальные условия.', 'Listed score checks met. Verify remaining conditions.')
        if c['school']=='NU' and c['checks'][0]['status']=='Met':
            hint='CGPA ≥ 2.50 ✓ · '+hint
        if c['school']=='Aalto' and c['phase']=='Closed':
            hint=tr('Подача завершена. ','Applications closed. ')+hint
        funding=c['funding_ru' if ru else 'funding']
        if c['school']=='Aalto' and (c['phase']=='Closed' or report['prefs']['aalto_fee']=='exempt'):
            funding='Aalto Excellence Scholarship.'
        pending=[d for i,d in enumerate(c['docs_ru' if ru else 'documents']) if i not in report['prefs']['done'].get(c['id'],[])]
        step=(tr('Следующий пункт','Next item')+' · '+pending[0] if pending else tr('Список отмечен. Проверь отправку заявки.','Checklist complete. Confirm submission.'))
        dates=c['dates_ru' if ru else 'dates']
        note=c['note_ru' if ru else 'funding_note']
        if language=='kk':
            dates=kk(dates.removesuffix('Document window closed.').strip())
            if c['dates'].endswith('Document window closed.'):
                dates+=' '+kk('Document window closed.')
            funding,note=kk(funding),kk(note)
            if pending:
                step=kk('Next item')+' · '+kk(pending[0])
        lines.append(c['school']+' · '+c['name']+'\n'+(tr('В профиле','Profile')+' · '+evidence+'\n' if evidence else '')+hint+'\n'+dates+'\n'+funding+' '+note+'\n'+step)
    return '\n\n'.join(lines),selected

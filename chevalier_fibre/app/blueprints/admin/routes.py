from flask import Blueprint, render_template, request, redirect, url_for, session
from app.models import db, Team, ExternalLog
from datetime import datetime, timedelta

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form.get('user') == "gm" and request.form.get('pass') == "sae":
            session['admin_logged'] = True
            return redirect(url_for('admin.dashboard'))
    return render_template('admin/login.html')

@admin_bp.route('/')
def dashboard():
    if not session.get('admin_logged'): return redirect(url_for('admin.login'))
    teams = Team.query.all()
    return render_template('admin/dashboard.html', teams=teams)

@admin_bp.route('/action/<int:tid>', methods=['POST'])
def action(tid):
    if not session.get('admin_logged'): return redirect(url_for('admin.login'))
    team = Team.query.get_or_404(tid)

    if 'clue' in request.form:
        team.last_clue = request.form.get('clue_text')
        
    if 'skip' in request.form:
        team.force_count += 1 # Incrémente le compteur de triche
        
        if team.current_step == 1:
            # On donne un fragment à la fois (il y en a 4 au total)
            if team.fragments_forced < 4:
                team.fragments_forced += 1
                team.last_clue = f"FRAGMENT {team.fragments_forced} RÉCUPÉRÉ PAR FORCE."
            else:
                # Si les 4 sont déjà là, on passe à l'étape Radar
                team.current_step = 2
                team.last_clue = "SYSTÈME DÉVERROUILLÉ PAR LE GM."
                
        elif team.current_step == 2:
            # Force la victoire finale
            team.is_finished = True
            team.end_time = datetime.utcnow()
            team.last_clue = "MISSION TERMINÉE (FORCE GM)."
            
    db.session.commit()
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/logs')
def logs():
    if not session.get('admin_logged'): return redirect(url_for('admin.login'))
    
    # 1. Récupération des données
    all_logs = ExternalLog.query.order_by(ExternalLog.datetime_event.desc()).all()
    teams = Team.query.all()
    
    correlated_logs = []

    # Décalage horaire : On ajoute 1h pour compenser le UTC
    OFFSET = timedelta(hours=1) 
    # Marge de recherche : 10min pour rattraper tes logs de test du 14 Janvier
    MARGE = timedelta(minutes=10)

    for log in all_logs:
        found_team = "Système / Inconnu"
        best_diff = MARGE 
        
        for team in teams:
            adjusted_start_time = team.start_time + OFFSET
            
            diff = abs(log.datetime_event - adjusted_start_time)
            
            if diff < best_diff:
                best_diff = diff
                found_team = team.name
        
        correlated_logs.append({
            'id': log.id,
            'time': log.datetime_event,
            'tech': log.technologie,
            'statut': log.statut,
            'team': found_team
        })

    return render_template('admin/logs.html', logs=correlated_logs)

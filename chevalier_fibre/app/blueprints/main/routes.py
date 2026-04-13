from flask import Blueprint, render_template, request, redirect, url_for, session, jsonify
from app.models import db, Team
from datetime import datetime

main_bp = Blueprint('main', __name__)

COMBINAISON_FINALE = "50°21'50.3\"N3°31'37.1\"E"

@main_bp.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('team_name').strip()
        if name:
            team = Team.query.filter_by(name=name).first()
            if not team:
                team = Team(name=name)
                db.session.add(team)
                db.session.commit()
            session['team_id'] = team.id
            return redirect(url_for('main.game'))
    
    all_teams = Team.query.all()
    
    # Tri en Python (plus simple pour les calculs de durée)
    sorted_teams = sorted(all_teams, key=lambda t: (
        not t.is_finished,  # False (0) passe avant True (1), donc les finis en haut
        # Si fini : on trie par durée totale (secondes)
        (t.end_time - t.start_time).total_seconds() if t.is_finished else 0,
        # Si pas fini : on trie par étape inverse (3 avant 1) puis par temps écoulé
        -t.current_step if not t.is_finished else 0,
        (datetime.utcnow() - t.start_time).total_seconds() if not t.is_finished else 0
    ))
    
    return render_template('main/index.html', teams=sorted_teams)

@main_bp.route('/game')
def game():
    tid = session.get('team_id')
    if not tid: return redirect(url_for('main.index'))
    team = Team.query.get(tid)
    
    # 1. Si le jeu est fini (GM a skippé ou joueur a trouvé)
    if team.is_finished: 
        return render_template('main/success.html', team=team)
    
    # 2. Étape de recherche des fragments (Saisie groupée)
    if team.current_step == 1:
        return render_template('main/game.html', team=team)
        
    # 3. Étape Localisation / Google Earth
    if team.current_step == 2:
        return render_template('main/reveal.html', team=team)

    return redirect(url_for('main.index'))

@main_bp.route('/api/status')
def status():
    tid = session.get('team_id')
    if not tid: return jsonify({'error': 'no session'})
    team = Team.query.get(tid)
    return jsonify({
        'step': team.current_step,
        'finished': team.is_finished,
        'clue': team.last_clue,
        'forced': team.fragments_forced
    })

@main_bp.route('/api/validate', methods=['POST'])
def validate():
    team = Team.query.get(session.get('team_id'))
    # On nettoie l'entrée : majuscules, pas d'espaces, pas de tirets
    code = request.form.get('code').strip()
    
    if team.current_step == 1:
        if code == COMBINAISON_FINALE:
            team.current_step = 2
            db.session.commit()
            return jsonify({'success': True})
        return jsonify({'success': False, 'message': 'CLE DE CHIFFREMENT INVALIDE'})
            
    elif team.current_step == 2:
        if "BATMAN" in code.upper():
            team.is_finished = True
            team.end_time = datetime.utcnow()
            db.session.commit()
            return jsonify({'success': True})

    return jsonify({'success': False, 'message': 'ERREUR SYSTEME'})

@main_bp.route('/api/memo', methods=['POST'])
def memo():
    team = Team.query.get(session.get('team_id'))
    team.memo = request.form.get('memo')
    db.session.commit()
    return jsonify({'status': 'ok'})
from flask import Flask, render_template

app = Flask(__name__)

# MAIN HOME
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/physics/')
def physics():
    return render_template('Physics/index.html')

# THERMODYNAMICS ROUTES
@app.route('/physics/thermodynamics/')
def thermodynamics():
    return render_template('Physics/Thermo Dynamics/index.html')

@app.route('/physics/thermodynamics/carnot/')
def carnot():
    return render_template('Physics/Thermo Dynamics/carnot-engine.html')

@app.route('/physics/thermodynamics/entropy/')
def entropy():
    return render_template('Physics/Thermo Dynamics/entropy.html')

@app.route('/physics/thermodynamics/isothermal/')
def isothermal():
    return render_template('Physics/Thermo Dynamics/ISOthermal.html')

@app.route('/physics/thermodynamics/adiabatic/')
def adiabatic():
    return render_template('Physics/Thermo Dynamics/Adiabatic Process.html')

@app.route('/physics/thermodynamics/refridgrator/')
def refridgrator():
    return render_template('Physics/Thermo Dynamics/Refridgrator.html')

@app.route('/physics/thermodynamics/reversible/')
def reversible():
    return render_template('Physics/Thermo Dynamics/Reversible and Irreversible reactions.html')

@app.route('/physics/thermodynamics/secondlaw/')
def secondlaw():
    return render_template('Physics/Thermo Dynamics/Second-Law-of-Thermodynamics-only-for-us.html')

@app.route('/physics/thermodynamics/secondlaw-full/')
def secondlaw_full():
    return render_template('Physics/Thermo Dynamics/Second-Law-of-Thermodynamics.html')

# WAVES ROUTES 
@app.route('/physics/waves/')
def waves():
    return render_template('Physics/Waves/index.html')

@app.route('/physics/waves/beats/')
def beats():
    return render_template('Physics/Waves/beats_reflection.html')

@app.route('/physics/waves/interference/')
def interference():
    return render_template('Physics/Waves/interference.html')

@app.route('/physics/waves/stationary/')
def stationary():
    return render_template('Physics/Waves/stationary_waves.html')

@app.route('/physics/waves/superposition/')
def superposition():
    return render_template('Physics/Waves/superposition.html')

@app.route('/physics/waves/diffraction/')
def diffraction():
    return render_template('Physics/Waves/diffraction_ripple.html')

@app.route('/physics/waves/doppler/')
def doppler():
    return render_template('Physics/Waves/doppler_effect.html')

@app.route('/physics/waves/harmonic/')
def harmonic():
    return render_template('Physics/Waves/Harmonics.html')

@app.route('/physics/waves/microwave/')
def microwave():
    return render_template('Physics/Waves/microwave.html')

# URDU ROUTES
@app.route('/urdu/')
def urdu():
    return render_template('Urdu/index.html')

@app.route('/urdu/1st-dialogue/')
def urdu_1st_dialogue():
    return render_template('Urdu/Urdu 1st Dailouge.html')

@app.route('/urdu/2nd/')
def urdu_2nd():
    return render_template('Urdu/2nd Urdu.html')

@app.route('/urdu/rodad/')
def urdu_rodad():
    return render_template('Urdu/rodad.html')

@app.route('/urdu/application/')
def urdu_application():
    return render_template('Urdu/application in urdu.html')

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
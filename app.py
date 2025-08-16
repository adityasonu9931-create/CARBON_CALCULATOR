from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Carbon footprint data (kg CO2 equivalent per unit)
CARBON_DATA = {
    'transportation': {
        'car': 2.3,  # kg CO2 per km
        'bus': 0.1,  # kg CO2 per km
        'train': 0.04,  # kg CO2 per km
        'plane': 0.25,  # kg CO2 per km
        'bike': 0,  # kg CO2 per km
        'walk': 0  # kg CO2 per km
    },
    'energy': {
        'electricity': 0.5,  # kg CO2 per kWh
        'natural_gas': 2.0,  # kg CO2 per m3
        'heating_oil': 2.7,  # kg CO2 per liter
        'propane': 1.6  # kg CO2 per liter
    },
    'food': {
        'beef': 13.3,  # kg CO2 per kg
        'pork': 4.6,  # kg CO2 per kg
        'chicken': 2.9,  # kg CO2 per kg
        'fish': 3.0,  # kg CO2 per kg
        'dairy': 1.4,  # kg CO2 per kg
        'vegetables': 0.2,  # kg CO2 per kg
        'fruits': 0.3,  # kg CO2 per kg
        'grains': 0.5  # kg CO2 per kg
    },
    'waste': {
        'general_waste': 0.5,  # kg CO2 per kg
        'recycling': 0.1,  # kg CO2 per kg
        'composting': 0.05  # kg CO2 per kg
    }
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        
        total_carbon = 0
        breakdown = {}
        
        # Calculate transportation carbon footprint
        if 'transportation' in data:
            transport_carbon = 0
            for transport_type, distance in data['transportation'].items():
                if transport_type in CARBON_DATA['transportation']:
                    carbon = CARBON_DATA['transportation'][transport_type] * float(distance)
                    transport_carbon += carbon
            total_carbon += transport_carbon
            breakdown['transportation'] = round(transport_carbon, 2)
        
        # Calculate energy carbon footprint
        if 'energy' in data:
            energy_carbon = 0
            for energy_type, usage in data['energy'].items():
                if energy_type in CARBON_DATA['energy']:
                    carbon = CARBON_DATA['energy'][energy_type] * float(usage)
                    energy_carbon += carbon
            total_carbon += energy_carbon
            breakdown['energy'] = round(energy_carbon, 2)
        
        # Calculate food carbon footprint
        if 'food' in data:
            food_carbon = 0
            for food_type, amount in data['food'].items():
                if food_type in CARBON_DATA['food']:
                    carbon = CARBON_DATA['food'][food_type] * float(amount)
                    food_carbon += carbon
            total_carbon += food_carbon
            breakdown['food'] = round(food_carbon, 2)
        
        # Calculate waste carbon footprint
        if 'waste' in data:
            waste_carbon = 0
            for waste_type, amount in data['waste'].items():
                if waste_type in CARBON_DATA['waste']:
                    carbon = CARBON_DATA['waste'][waste_type] * float(amount)
                    waste_carbon += carbon
            total_carbon += waste_carbon
            breakdown['waste'] = round(waste_carbon, 2)
        
        # Calculate daily and annual totals
        daily_total = round(total_carbon, 2)
        annual_total = round(daily_total * 365, 2)
        
        # Compare with average (global average is about 4.8 tons CO2 per person per year)
        global_average = 4800  # kg CO2 per year
        comparison = "average" if annual_total <= global_average else "above average"
        
        return jsonify({
            'success': True,
            'daily_total': daily_total,
            'annual_total': annual_total,
            'breakdown': breakdown,
            'comparison': comparison,
            'global_average': global_average
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

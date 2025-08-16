# Personal Carbon Calculator

A modern web application to calculate your personal carbon footprint and discover ways to reduce your environmental impact.

## Features

- **Comprehensive Carbon Tracking**: Calculate carbon emissions from transportation, energy usage, food consumption, and waste
- **Beautiful Modern UI**: Responsive design with gradient backgrounds and smooth animations
- **Real-time Calculations**: Instant results with detailed breakdown by category
- **Global Comparison**: Compare your footprint with global averages
- **User-friendly Interface**: Easy-to-use forms with clear input fields

## Categories Tracked

### Transportation
- Car, Bus, Train, Plane, Bike, Walking
- Calculates emissions per kilometer traveled

### Energy Usage
- Electricity, Natural Gas, Heating Oil, Propane
- Tracks daily energy consumption

### Food Consumption
- Beef, Pork, Chicken, Fish, Dairy, Vegetables, Fruits, Grains
- Accounts for different carbon intensities of food production

### Waste
- General Waste, Recycling, Composting
- Considers different waste management methods

## Installation

1. **Clone or download the project**
2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows: `.\venv\Scripts\Activate.ps1`
   - macOS/Linux: `source venv/bin/activate`

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open your web browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Fill in your daily consumption** in the various categories

4. **Click "Calculate My Carbon Footprint"** to see your results

## How It Works

The application uses scientifically-based carbon emission factors to calculate your daily carbon footprint:

- **Transportation**: Based on fuel efficiency and distance traveled
- **Energy**: Uses grid emission factors for different energy sources
- **Food**: Accounts for production, processing, and transportation emissions
- **Waste**: Considers landfill, recycling, and composting emissions

## Results Interpretation

- **Daily Total**: Your carbon emissions per day in kg CO2
- **Annual Total**: Extrapolated yearly emissions
- **Global Average**: Comparison with the global average of 4.8 tons CO2/year
- **Breakdown**: Detailed emissions by category

## Tips for Reducing Your Carbon Footprint

### Transportation
- Use public transportation, biking, or walking when possible
- Consider carpooling or electric vehicles
- Reduce air travel

### Energy
- Switch to renewable energy sources
- Improve home insulation
- Use energy-efficient appliances
- Turn off lights and electronics when not in use

### Food
- Reduce meat consumption, especially beef
- Choose local and seasonal produce
- Minimize food waste
- Consider plant-based alternatives

### Waste
- Recycle and compost
- Reduce single-use plastics
- Buy products with minimal packaging
- Repair and reuse items

## Technical Details

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Data**: Scientific carbon emission factors
- **Responsive Design**: Works on desktop, tablet, and mobile

## Contributing

Feel free to contribute by:
- Adding more accurate emission factors
- Improving the UI/UX
- Adding new categories
- Fixing bugs or issues

## License

This project is open source and available under the MIT License.

---

**Note**: This calculator provides estimates based on average emission factors. Actual emissions may vary based on specific circumstances, local factors, and individual behaviors.

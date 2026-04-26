import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.ensemble import RandomForestRegressor
import os

class AetherIntelligence:
    """AETHER AI: Mission-Critical Forensic Intelligence Engine"""
    
    def __init__(self, data_path='aether/data/co2_emissions.csv'):
        self.data_path = data_path
        self.scaler = MinMaxScaler()
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)

    def load_synchronized_data(self):
        """Loads and cleans active research datasets with deep-scrub logic."""
        df = pd.read_csv(self.data_path)
        forensic_cols = ['country', 'year', 'iso_code', 'co2', 'temperature_change_from_co2', 
                        'methane', 'nitrous_oxide', 'gdp', 'population']
        
        df_clean = df[forensic_cols].dropna(subset=['co2', 'temperature_change_from_co2'])
        
        world_data = df_clean[df_clean['country'] == 'World'].sort_values('year')
        country_data = df_clean[df_clean['country'] != 'World']
        
        return {
            'full': df_clean,
            'world': world_data,
            'countries': country_data,
            'latest_year': int(df_clean['year'].max()),
            'raw_head': df.head(10)
        }

    def generate_forensic_report(self, df, country_name):
        """Generates a structured scientific narrative for a country."""
        c_data = df[df['country'] == country_name].sort_values('year').tail(10)
        if c_data.empty: return "INSUFFICIENT TELEMETRY FOR AUDIT."
        
        latest = c_data.iloc[-1]
        start = c_data.iloc[0]
        
        growth = ((latest['temperature_change_from_co2'] - start['temperature_change_from_co2']) / max(0.01, start['temperature_change_from_co2'])) * 100
        
        report = f"""
        **FORENSIC AUDIT: {country_name.upper()}**
        - **CURRENT ANOMALY**: +{latest['temperature_change_from_co2']:.3f}°C (Responsibility Shift)
        - **DECADAL DRIFT**: {growth:+.1f}% acceleration vs. 10-year baseline.
        - **RESOURCE EFFICIENCY**: {self.profile_country_efficiency(df, country_name):.2f} (GDP-to-Carbon Ratio)
        - **STATUS**: {'HIGH RISK' if growth > 15 else 'STABLE/TRANSITIONING'}
        """
        return report

    def profile_country_efficiency(self, df, country_name):
        c_data = df[df['country'] == country_name].sort_values('year').tail(5)
        if c_data.empty: return 0
        avg_gdp = c_data['gdp'].mean()
        avg_co2 = c_data['co2'].mean()
        if pd.isna(avg_gdp) or pd.isna(avg_co2) or avg_co2 == 0: return 0
        return (avg_gdp / avg_co2) / 1e6

    def train_predictive_core(self, world_data):
        X = world_data[['year', 'co2']].values
        y = world_data['temperature_change_from_co2'].values
        self.scaler.fit(X)
        self.model.fit(self.scaler.transform(X), y)
        return True

    def calculate_breach_date(self, world_data, mitigation_factor=0.98):
        """Predicts the specific year/month of atmospheric threshold failure."""
        curr_yr = int(world_data['year'].max())
        curr_co2 = world_data['co2'].iloc[-1]
        
        # Iterative look-ahead
        for yr in range(curr_yr + 1, 2200):
            curr_co2 *= mitigation_factor
            vec_sc = self.scaler.transform([[yr, curr_co2]])
            pred_temp = self.model.predict(vec_sc)[0]
            if pred_temp >= 1.5:
                return yr
        return 2200 # Safe horizon

    def simulate_mitigation(self, last_year, last_co2, target_year=2100, mitigation_factor=0.98):
        projections = []
        curr_yr = last_year
        curr_co2 = last_co2
        
        for _ in range(target_year - last_year):
            curr_yr += 1
            curr_co2 *= mitigation_factor
            vec_sc = self.scaler.transform([[curr_yr, curr_co2]])
            pred_temp = self.model.predict(vec_sc)[0]
            projections.append({'year': curr_yr, 'co2': curr_co2, 'temp': pred_temp})
        return pd.DataFrame(projections)

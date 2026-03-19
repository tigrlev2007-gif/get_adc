import time
from r2r_adc import R2R_ADC
from adc_plot import plot_voltage_vs_time
from adc_plot import plot_sampling_period_hist

dynamic_range = 3.183
duration = 3.0
voltage_values = []
time_values = []

adc = R2R_ADC(dynamic_range, compare_time=0.0001)

try:
    print(f"Начало измерений (длительность {duration} сек)...")
    start_time = time.time()
    
    while (time.time() - start_time) < duration:
        current_voltage = adc.get_sc_voltage()
        voltage_values.append(current_voltage)
        time_values.append(time.time() - start_time)

    print("Измерения завершены. Построение графика...")
    plot_voltage_vs_time(time_values, voltage_values, dynamic_range)
    plot_sampling_period_hist(time_values)

finally:
    adc.deinit()

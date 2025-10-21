import urllib.request, urllib.error, urllib.parse
import ssl
import json

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = 'https://air-quality-api.open-meteo.com/v1/air-quality?latitude=28.6127901&longitude=77.2310151&hourly=us_aqi_pm2_5,us_aqi_nitrogen_dioxide,us_aqi_pm10,us_aqi_ozone,us_aqi_sulphur_dioxide,us_aqi_carbon_monoxide,uv_index&forecast_days=4&timezone=IST'

req = urllib.request.Request(url)
fhand = urllib.request.urlopen(req, context = ctx)


j = json.loads(fhand.read().decode())

#print(json.dumps(j['hourly'],indent =1))

d1 = 20

dates = set()

#to extract the unique dates
for dstamp in j['hourly']['time']:
    date = dstamp[:dstamp.index('T')]
    dates.add(date)

    
#print(dates)
info = {}
dates = sorted(dates)


for date in dates:
    info[date] = {'hour': {}}

for i in range(len(j['hourly']['time'])):
    t = j['hourly']['time'][i][j['hourly']['time'][i].index('T')+1:j['hourly']['time'][i].index(':')]
    info[dates[i//24]]['hour'][t]={}
    
    for k in range(len(j['hourly']['time'])):
        if i==k:
            info[dates[i//24]]['hour'][t]['PM2.5'] = j['hourly']["us_aqi_pm2_5"][k]
            info[dates[i//24]]['hour'][t]['NO2'] = j['hourly']["us_aqi_nitrogen_dioxide"][k]
            info[dates[i//24]]['hour'][t]['PM10'] = j['hourly']["us_aqi_pm10"][k]
            info[dates[i//24]]['hour'][t]['O3'] = j['hourly']["us_aqi_ozone"][k]
            info[dates[i//24]]['hour'][t]['SO2'] = j['hourly']["us_aqi_sulphur_dioxide"][k]
            info[dates[i//24]]['hour'][t]['CO'] = j['hourly']["us_aqi_carbon_monoxide"][k]
            info[dates[i//24]]['hour'][t]['UV_INDEX'] = j['hourly']["uv_index"][k]
            

            
for date in info:
    for time in info[date]['hour']:
        AQI_result = sorted(info[date]['hour'][time].items(), key = lambda x : x[1], reverse = True)[0]
        AQI = AQI_result[1]
        info[date]['hour'][time]['AQI'] = AQI
        info[date]['hour'][time]['pollutant'] = AQI_result[0]
        if 0<=AQI<=50:
            cat = 'Good'
        elif 51<=AQI<=100:
            cat = "Moderate"
        elif 101<=AQI<=150:
            cat = "Unhealthy for Sensitive Groups"
        elif 151<=AQI<=200:
            cat = "Unhealthy"
        elif 201<=AQI<=300:
            cat = "Very Unhealthy"
        elif 301<=AQI:
            cat = "Hazardous"
        
        info[date]['hour'][time]['category'] = cat  
        
            

for date in info:
    
    h_hr = sorted(list(info[date]['hour'].items())[5:22], key = lambda x :x[1]['AQI'])[0]
    p_hr = sorted(list(info[date]['hour'].items())[5:22], key = lambda x :x[1]['AQI'])[-1]
    info[date]['healthiest_hour']= f"Time: {h_hr[0]}:00 AQI: {h_hr[1]['AQI']} | Category: {h_hr[1]['category']} | Major pollutant: {h_hr[1]['pollutant']}"
    info[date]['poorest_hour'] = f"Time: {p_hr[0]}:00 AQI: {p_hr[1]['AQI']} | Category: {p_hr[1]['category'] } | Major pollutant: {p_hr[1]['pollutant']}"
    
    

    
with open('analysis.txt','w') as f:
    
    for date in info:
        
        f.write(f"\n\n\nDate: {date:^10}\n\n")
        f.write(f"Best hour to go outside: \n{info[date]['healthiest_hour']}\n\n")
        f.write(f"Worst hour to go outside: \n{info[date]['poorest_hour']}\n")
        
        
        


  




    







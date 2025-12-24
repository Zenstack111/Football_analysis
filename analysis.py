import csv

def get_match(team, round_number):
    file_path = 'EPL_2018_2019.csv'
    
    with open(file_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            if int(row['Game Week']) == int(round_number):
                
                if row['home_team_name'] == team or row['away_team_name'] == team:
                    home = row['home_team_name']
                    away = row['away_team_name']
                    h_goal = row['home_team_goal_count']
                    a_goal = row['away_team_goal_count']
                    
                    return f"{home} {h_goal} - {a_goal} {away}"
                    
    return "Không tìm thấy kết quả cho đội hoặc vòng đấu này."
def get_point(team) :
    file_path = 'EPL_2018_2019.csv'
    
    with open(file_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        point = 0
        for row in reader:
                
            if row['home_team_name'] == team:
                if int(row['home_team_goal_count']) >int(row['away_team_goal_count']):
                    point+=3
                elif int(row['home_team_goal_count']) ==int(row['away_team_goal_count']):
                    point+=1 

            if row['away_team_name'] == team:
                if int(row['home_team_goal_count']) ==int(row['away_team_goal_count']):
                    point+=1 
                elif int(row['home_team_goal_count']) <int(row['away_team_goal_count']):
                    point+=3
        return point
                   
                    
    return "Không tìm thấy kết quả cho đội hoặc vòng đấu này."

print(get_match("Watford", 12))
print(get_point("Arsenal"))
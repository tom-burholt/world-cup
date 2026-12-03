from django.db import models

class club_team(models.Model):
    club_name = models.CharField(max_length=50)


    def __str__(self):
        return f"{self.club_name}"
    

class player(models.Model):
    name = models.CharField(max_length=60)
    
    class Position(models.TextChoices):
        goal_keeper = 'GK', 'Goalkeeper'
        defender = 'DF', 'Defender'
        midfield = 'MF', 'Midfield'
        forward = 'FW', 'Forward'

    position = models.CharField(
    max_length=3,
    choices=Position.choices,
    default=Position.goal_keeper)
        
    club = models.ForeignKey(club_team, on_delete = models.CASCADE)

    def __str__(self):
        return f"{self.name}"
    
    class Nationality(models.TextChoices):
        ALGERIA = 'ALG', 'Algeria'
        ARGENTINA = 'ARG', 'Argentina'
        AUSTRALIA = 'AUS', 'Australia'
        AUSTRIA = 'AUT', 'Austria'
        BELGIUM = 'BEL', 'Belgium'
        BOSNIA_AND_HERZEGOVINA = 'BIH', 'Bosnia and Herzegovina'
        BRAZIL = 'BRA', 'Brazil'
        CANADA = 'CAN', 'Canada'
        CAPE_VERDE = 'CPV', 'Cape Verde'
        COLOMBIA = 'COL', 'Colombia'
        CROATIA = 'CRO', 'Croatia'
        CURACAO = 'CUW', 'Curaçao'
        CZECHIA = 'CZE', 'Czechia'
        DR_CONGO = 'COD', 'DR Congo'
        ECUADOR = 'ECU', 'Ecuador'
        EGYPT = 'EGY', 'Egypt'
        ENGLAND = 'ENG', 'England'
        FRANCE = 'FRA', 'France'
        GERMANY = 'GER', 'Germany'
        GHANA = 'GHA', 'Ghana'
        HAITI = 'HAI', 'Haiti'
        IRAN = 'IRN', 'Iran'
        IRAQ = 'IRQ', 'Iraq'
        IVORY_COAST = 'CIV', 'Ivory Coast'
        JAPAN = 'JPN', 'Japan'
        JORDAN = 'JOR', 'Jordan'
        MEXICO = 'MEX', 'Mexico'
        MOROCCO = 'MAR', 'Morocco'
        NETHERLANDS = 'NED', 'Netherlands'
        NEW_ZEALAND = 'NZL', 'New Zealand'
        NORWAY = 'NOR', 'Norway'
        PANAMA = 'PAN', 'Panama'
        PARAGUAY = 'PAR', 'Paraguay'
        PORTUGAL = 'POR', 'Portugal'
        QATAR = 'QAT', 'Qatar'
        SAUDI_ARABIA = 'KSA', 'Saudi Arabia'
        SCOTLAND = 'SCO', 'Scotland'
        SENEGAL = 'SEN', 'Senegal'
        SOUTH_AFRICA = 'RSA', 'South Africa'
        SOUTH_KOREA = 'KOR', 'South Korea'
        SPAIN = 'ESP', 'Spain'
        SWEDEN = 'SWE', 'Sweden'
        SWITZERLAND = 'SUI', 'Switzerland'
        TUNISIA = 'TUN', 'Tunisia'
        TURKIYE = 'TUR', 'Türkiye'
        UNITED_STATES = 'USA', 'United States'
        URUGUAY = 'URU', 'Uruguay'
        UZBEKISTAN = 'UZB', 'Uzbekistan'
    
    nationality = models.CharField(
    max_length=3,
    choices=Nationality.choices,
    default=Nationality.ALGERIA)

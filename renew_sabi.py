import requests
import re

class renewSabi():
    def __init__(self, password="SUA SENHA", user="CARTÃO UFRGS"):
        self.password = password
        self.user = user
        self.session = requests.Session()
        self.url = None
        self.date_before = []
        self.date_after = []
        self._renew = 0

    def show_books(self, data):

        pattern = r'<td class=td1 valign=top>([^<]+)</td> <!--  titulo -->.*?<td class=td1 align=center width="15%" valign=top>(\d{2}/\d{2}/\d{4})</td> <!-- devolver em -->'
        books = re.findall(pattern, data.text, re.DOTALL)

        for title, date in books:
            print(f"Título: {title} - Data de Devolução: {date}")
            if self._renew == 0:
                self.date_before.append(date)
            else:
                self.date_after.append(date)


    def login(self):

        data = {
    'ssl_flag': 'Y',
    'func': 'login-session',
    'login_source': 'bor-loan',
    'bor_library': 'URS50',
    'bor_id': f'{self.user}',
    'bor_verification': f'{self.password}',
    'x': '18',
    'y': '16',
}

        response=self.session.get('https://sabi.ufrgs.br/F/')
        self.url=re.findall(r'https://sabi.ufrgs.br/F/.*-[0-9]{5}\?func=bor-loan&adm_library=URS50"', response.text)[0]

        response = self.session.post(
        self.url,
        data=data,
    )

        if response.status_code != 200:
            raise Exception("Erro no Login")

        return response

    def renew(self):
        link_renew=re.findall(r'https://sabi.ufrgs.br/F/.*?func=bor-loan-renew-all', self.response.text)[0]
        response = self.session.get(link_renew)
        if response.status_code != 200:
            raise Exception("erro na renovação")

        self._renew = 1
        return response

    def main(self):
        try:
            self.response = self.login()
            print("Datas atuais:")
            self.show_books(self.response)
            self.response=self.renew()
            print("\nDatas após a renovação:")
            self.after_renew=self.session.get(self.url)
            self.show_books(self.after_renew)


            counter = 0
            while counter < len(self.date_before):
                if str(self.date_before[counter]) == str(self.date_after[counter]):
                    raise "erro na renovação"
                counter = counter +1

            print("renovados")
        except:
            print("ERRO: algum erro na renovação ocorreu")

renewSabi().main()



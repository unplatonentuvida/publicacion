import sys; sys.argv=['x']
exec(open('arco.py').read().split("if __name__")[0])
exec(open('portadas3.py').read().split("print(A(")[0].split("exec(open('arco.py')")[1].split('\n',1)[1])
OUT = '/tmp/cser/c35/'
print(A('C·35', ['San Agustín:', 'a Platón le faltaban', 'pocas *palabras*', 'para ser cristiano.'], 'C35_portada.png'))

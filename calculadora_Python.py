saldo = 100.00
decisao = 0
ativo = True

while ativo == True:
  print('Saldo atual: R$ ', saldo)
  decisao = int(input('\nQual operação deseja realizar?\n(1) Depósito\n(2) Saque\n(3) Transferência\n(4) Sair\n'))

  if decisao == 1:
    saldo += float(input('Quanto deseja depositar? '))

  elif decisao == 2:
    saque = float(input('Quanto deseja sacar? '))
    if saque > saldo:
      print('Saldo na conta insuficiente.\n')
    else:
      saldo -= saque
      print('Saldo após operação: R$ ', saldo)

  elif decisao == 3:
    contatos = 0
    tranferencia = 0
    while (contatos < 1 or contatos > 3):
      contatos = int(input('\nPara qual de seus contatos deseja fazer uma transferência?\n(1) João\n(2) Paulo\n(3) Ana\n'))
      transferencia = float(input('Quanto deseja transferir? '))
      if transferencia > 1000:
        print('Tranferencias acima de 1000 reais pagam uma taxa de 0.5% ao banco.')
        transferencia += transferencia*0.005
        if transferencia > saldo:
          print('Saldo na conta insuficiente devido à taxa de transferência.\n')
        else:
          saldo -= transferencia
          print('Valor subtraído: R$ ', transferencia, '\nSaldo após operação: R$ ', saldo)
      elif transferencia > saldo:
        print('Saldo na conta insuficiente.\n')
        break
      else:
        saldo -= transferencia
        print('Valor subtraído: R$ ', transferencia, '\nSaldo após operação: R$ ', saldo)
        break

    else:
      print('Contato inexistente. Tente novamente.\n')

  elif decisao == 4:
    print('\nSeu saldo final é de: R$', saldo, '\nEle renderá um total de R$', saldo/100,'ao mês na sua poupança.\nObrigado por utilizar do nosso serviço. Volte sempre!\n')
    ativo = False
    break
  else:
    print('Decisão inválida.\nTente novamente.\n')

# Malware-Simulation-Lab

Simulação educacional de Ransomware e Keylogger em Python, em ambiente controlado, com documentação de técnicas de defesa e mitigação.

## Índice

- [Objetivo](#objetivo)
- [Parte 1: Ransomware Simulado](#parte-1-ransomware-simulado)
- [Parte 2: Keylogger Simulado](#parte-2-keylogger-simulado)
- [Reflexão: Como se Proteger](#reflexão-como-se-proteger)
- [Conclusão](#conclusão)

---

## Objetivo

Compreender, na prática, o funcionamento básico de duas ameaças digitais comuns — Ransomware e Keylogger — implementando versões simuladas e inofensivas em Python, dentro de um ambiente isolado e com fins estritamente educacionais, e documentar as medidas de defesa correspondentes a cada uma.

## Parte 1: Ransomware Simulado

### O que foi feito

- Criação de arquivos de teste em uma pasta isolada
- Script que gera uma chave de criptografia (Fernet) e a utiliza para:
  1. Criptografar os arquivos de teste
  2. Exibir uma mensagem de "resgate" simulada
  3. Descriptografar os arquivos de volta ao estado original, usando a mesma chave

### Criptografia dos arquivos

![Arquivos antes da criptografia](images/01-arquivos-teste.png)

![Script criptografando os arquivos](images/02-ransomware-encrypt.png)

![Mensagem de resgate exibida](images/03-mensagem-resgate.png)

### Descriptografia dos arquivos

![Script descriptografando os arquivos](images/04-ransomware-decrypt.png)

![Arquivos restaurados](images/05-arquivos-restaurados.png)

### Como esse ataque funciona na vida real

Ransomwares reais utilizam criptografia forte (geralmente assimétrica ou híbrida) para tornar os arquivos da vítima inacessíveis, exigindo pagamento (geralmente em criptomoeda) em troca da chave de descriptografia. A propagação costuma ocorrer via phishing, exploração de vulnerabilidades não corrigidas ou acesso remoto mal protegido (RDP exposto, por exemplo).

## Parte 2: Keylogger Simulado

### O que foi feito

- Script que captura teclas digitadas usando `pynput` e salva o conteúdo em um arquivo `.txt` local
- Ajustes para tornar o processo menos perceptível ao usuário (execução em segundo plano, sem janela visível)
- **Sem envio remoto dos dados** — por decisão de escopo deste projeto, a etapa de exfiltração (ex: envio por e-mail via `smtplib`) não foi implementada; o foco ficou na técnica de captura e armazenamento local

### Captura das teclas

![Keylogger em execução](images/06-keylogger-rodando.png)

![Conteúdo capturado no .txt](images/07-keylogger-output.png)

### Tornando o processo mais furtivo

O script foi ajustado para rodar em segundo plano, sem abrir uma janela de console visível ao usuário, dificultando a percepção de que o processo está ativo.

![Execução furtiva](images/08-keylogger-furtivo.png)

### Como esse ataque funciona na vida real

Keyloggers reais costumam ser distribuídos junto a softwares aparentemente legítimos (trojans), ou instalados após comprometimento do sistema. Além de capturar teclas, variantes mais avançadas registram cliques, capturam a área de transferência e tiram prints da tela, geralmente enviando os dados para um servidor remoto controlado pelo atacante.

## Reflexão: Como se Proteger

| Ameaça | Medida de proteção |
|---|---|
| Ransomware | Backups regulares e offline (3-2-1), atualização de sistemas, antivírus/EDR, desabilitar macros não assinadas, restringir RDP exposto |
| Keylogger | Antivírus com proteção em tempo real, firewall (bloquear conexões de saída não autorizadas), evitar downloads de fontes não confiáveis, uso de autenticação multifator (reduz o impacto de uma senha capturada) |
| Ambas | Sandboxing para testar arquivos suspeitos, conscientização do usuário (phishing é o vetor de entrada mais comum), princípio do menor privilégio |

## Conclusão

Este projeto mostrou, na prática, como duas das ameaças mais comuns do dia a dia — ransomware e keylogger — se apoiam em mecanismos tecnicamente simples: criptografia simétrica para sequestrar arquivos e captura de eventos de teclado para roubar informações digitadas. Reproduzir essas técnicas em ambiente controlado deixou claro que a complexidade desses ataques está menos no código em si e mais na forma como são distribuídos e ocultados do usuário.

No ransomware simulado, ficou evidente a importância de backups offline e atualizados: como a criptografia usada (Fernet) é forte, a única forma realista de recuperar os arquivos sem a chave seria através de uma cópia de segurança preexistente — reforçando por que esse é o controle mais citado contra esse tipo de ataque.

No keylogger, a parte mais reveladora foi perceber como pequenos ajustes (rodar sem janela visível) já tornam o processo praticamente imperceptível para um usuário comum, o que reforça a importância de soluções de segurança que monitoram comportamento do sistema (antivírus, firewall com controle de saída), e não apenas a aparência do software em execução.

De forma geral, o projeto reforçou que a defesa mais eficaz contra esse tipo de ameaça não é uma única ferramenta, mas a combinação de camadas: prevenção (atualizações, conscientização), detecção (antivírus, firewall) e recuperação (backups), já que nenhuma camada sozinha é infalível.

---

## Ferramentas e bibliotecas utilizadas

- [Python](https://docs.python.org/3/)
- [cryptography (Fernet)](https://cryptography.io/)
- [pynput](https://pypi.org/project/pynput/)

## Autor

Gabriel Nascimento — [GitHub](https://github.com/GabrielPNasc)
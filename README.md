# Galaxy Depth Collection

Mostrador híbrido personalizável para Wear OS, desenvolvido por Mario Araujo, com foco no Galaxy Watch 7 e em um visual de profundidade inspirado em relógios clássicos.

[![Build](https://github.com/mariojaa/Galaxy-Depth-Pro/actions/workflows/build.yml/badge.svg)](https://github.com/mariojaa/Galaxy-Depth-Pro/actions/workflows/build.yml)
![WFF](https://img.shields.io/badge/Watch%20Face%20Format-2-blue)
![Android](https://img.shields.io/badge/Android-API%2034%2B-green)

## Collection 2.0

Cinco APKs independentes, instaláveis lado a lado: Galaxy Depth Pro, Galaxy Classic 9, Minimal Edge, Fitness Ring e Elegant Analog. Classic é um design original inspirado no estilo Samsung, não uma reprodução oficial. O CI gera e valida todos os XMLs antes de empacotar os cinco APKs. A aprovação estrutural não equivale à renderização física.

## Galeria dos cinco mostradores

<table>
<tr>
<td align="center"><img src="docs/previews/depth.svg" width="220" alt="Galaxy Depth Pro"/><br/><b>Galaxy Depth Pro</b><br/>Híbrido, seis coroas e 30 cores.</td>
<td align="center"><img src="docs/previews/classic.svg" width="220" alt="Galaxy Classic 9"/><br/><b>Galaxy Classic 9</b><br/>Ponteiro das horas flutuante, minutos brancos e segundos laranja.</td>
<td align="center"><img src="docs/previews/minimal.svg" width="220" alt="Minimal Edge"/><br/><b>Minimal Edge</b><br/>Horas e minutos empilhados.</td>
</tr>
<tr>
<td align="center"><img src="docs/previews/fitness.svg" width="220" alt="Fitness Ring"/><br/><b>Fitness Ring</b><br/>Estilo esportivo com indicadores de saúde.</td>
<td align="center"><img src="docs/previews/elegant.svg" width="220" alt="Elegant Analog"/><br/><b>Elegant Analog</b><br/>Analógico clássico com acabamento dourado.</td>
<td></td>
</tr>
</table>

> As imagens são prévias conceituais em SVG, com dados ilustrativos. Não são capturas do emulador ou do relógio físico. A aparência final pode variar. O Classic 9 é uma criação independente inspirada na referência visual, não um mostrador oficial Samsung.

## Download

**Última coleção com compilação e validação WFF confirmadas: v2.0, build 54 — cinco de cinco mostradores aprovados.**

[Baixar Collection 2.0 (ZIP com cinco APKs)](https://github.com/mariojaa/Galaxy-Depth-Pro/actions/runs/49695820785/artifacts/16952756831) · [Logs da validação dos cinco mostradores](https://github.com/mariojaa/Galaxy-Depth-Pro/actions/runs/49695820785/job/153080669342)

Os artefatos do Actions têm validade limitada e podem exigir login no GitHub. Consulte [as execuções recentes](https://github.com/mariojaa/Galaxy-Depth-Pro/actions) se o link expirar. São builds de depuração, não uma distribuição oficial da Samsung ou da Play Store.

## Recursos

- Mostrador circular com efeito de profundidade e marcadores periféricos.
- 30 cores e seis estilos de coroa virtual: Graphite, Titanium, Gold, Bronze, Sport e Minimal (180 combinações).
- Relógio digital, ponteiros analógicos, segundos e data configuráveis.
- Três espaços de complicações configuráveis e um espaço dedicado à frequência cardíaca.
- Ícone de coração com sombreamento e animação de cadência baseada no BPM disponível (não é um ECG nem um sinal de cada batimento).
- Ícones dos fornecedores nas complicações configuráveis, evitando associar um símbolo fixo ao dado errado.
- Modo ambiente (AOD) com supressão de elementos gráficos selecionados.

## Compatibilidade e responsividade

O projeto usa Watch Face Format 2, API mínima 34 e espaço lógico circular de 432 × 432. O Wear OS escala esse espaço à tela física; não se trata de uma resolução de bitmap fixa. O Galaxy Watch 7 é o dispositivo de referência. Outros modelos e tamanhos exigem teste físico; a moldura física não pode ser preenchida pelo software. Ver [documentação de dimensionamento WFF](https://developer.android.com/training/wearables/wff/setup).

## Instalação por ADB

1. Extraia os cinco APKs do ZIP no computador.
2. No relógio, habilite as opções de desenvolvedor e a depuração sem fio (em uma rede confiável).
3. Use o Android SDK Platform Tools e os endereços/portas apresentados pelo relógio.
   
   ```sh
   adb pair IP_DO_RELOGIO:PORTA_DE_PAREAMENTO
   adb connect IP_DO_RELOGIO:PORTA_DE_DEPURACAO
   adb install -r Galaxy-depth.apk
   adb install -r Galaxy-classic.apk
   adb install -r Galaxy-minimal.apk
   adb install -r Galaxy-fitness.apk
   adb install -r Galaxy-elegant.apk
   ```

4. Selecione o mostrador desejado na lista do relógio. Os cinco possuem identificadores independentes. Se ocorrer incompatibilidade de assinatura, desinstale a versão anterior antes de instalar (isso pode apagar a personalização).
5. Desative a depuração quando terminar.

## Personalização

Mantenha pressionado o mostrador e abra Personalizar. Selecione a cor, a coroa e as opções disponíveis de relógio, data e segundos. Nos espaços configuráveis, escolha os dados fornecidos pelos aplicativos instalados. Para estresse, selecione Samsung Health > Estresse se disponível.

### Estresse e frequência cardíaca

O mostrador não mede estresse diretamente. Ele depende da complicação do Samsung Health. A revisão 43 da v1.2 restringe o espaço direito a tipos que podem transportar texto ou valor numérico, evitando aceitar o tipo exclusivamente de ícone. Se o fornecedor não expuser uma leitura, não há como recuperar o número apenas pelo XML WFF. Verifique a medição no Samsung Health e selecione novamente a complicação. Nenhum valor fictício deve ser exibido.

A frequência cardíaca depende dos dados do sistema e das permissões/configurações do relógio. A animação é ilustrativa. Não é um dispositivo médico.

## Compilação

Requisitos: JDK 17, Gradle 8.9, Android SDK 35, Python 3 e Pillow.

```sh
python3 -m pip install Pillow
python3 tools/generate_icons.py
python3 tools/generate_collection.py
gradle :app:assembleDebug
```

APKs da coleção: `app/build/outputs/apk/<flavor>/debug/app-<flavor>-debug.apk`.

O GitHub Actions gera os recursos PNG, executa o validador oficial WFF 2 e publica o APK somente quando a saída contém PASSED e não contém FAILED ou SEVERE. A validação estrutural não substitui teste de renderização, consumo ou sensores.

## Estrutura

- `app/src/main/res/raw/watchface.xml`: layout e configurações WFF.
- `app/src/main/res/values/strings.xml`: rótulos.
- `tools/generate_icons.py`: geração de recursos PNG sombreados.
- `tools/generate_collection.py`: geração dos quatro layouts adicionais.
- `docs/previews/`: cinco imagens conceituais em SVG.
- `.github/workflows/build.yml`: CI e artefatos.

## Histórico

| Versão | Alterações |
| --- | --- |
| 0.7–0.9 | Correções de XML, condições e validação |
| 1.0 | Seis coroas, 30 cores, profundidade |
| 1.1 | Recursos PNG de alta resolução |
| 1.2 | Coração, animação por BPM, associação de ícones ao fornecedor e expansão dos marcadores |
| 2.0 (build 54) | Coleção de cinco mostradores, Classic 9 com ponteiro flutuante, medidor condicional de estresse e validação individual |

## Testes e próximos passos

- [x] Compilação e validação WFF 2 dos cinco mostradores da coleção 2.0.
- [x] Galeria de prévias conceituais SVG.
- [ ] Confirmar a revisão do slot de estresse no Galaxy Watch 7.
- [ ] Validar preenchimento e legibilidade em diferentes telas circulares.
- [ ] Verificar animação cardíaca e consumo em AOD.
- [ ] Adicionar capturas finais do mostrador sem dados pessoais.

## Créditos

Projeto independente de Mario Araujo. Galaxy Watch e Samsung Health são marcas de seus respectivos proprietários. Sem vínculo oficial com Samsung ou Google.


## Testes em emulador

No Android Studio, crie dispositivos Wear OS circulares pequenos e grandes no Device Manager, com imagem de sistema compatível com WFF 2 (Wear OS 5 / API 34 ou posterior). Instale os APKs via ADB. Use os controles de sensores do emulador para dados sintéticos quando disponíveis. O emulador genérico não comprova a integração proprietária Samsung Health nem o estresse real. Teste os cinco layouts, margens, AOD, personalização e frequência cardíaca no hardware de referência antes de marcar como concluído.

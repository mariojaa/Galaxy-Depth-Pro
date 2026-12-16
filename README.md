# Galaxy Depth Pro | Delphi Collection

**Nove mostradores independentes para Wear OS, desenvolvidos por Mario Araujo.** Design circular, profundidade, personalização e uma coleção temática cinematográfica.

[![Build](https://github.com/mariojaa/Galaxy-Depth-Pro/actions/workflows/build.yml/badge.svg)](https://github.com/mariojaa/Galaxy-Depth-Pro/actions/workflows/build.yml)
![WFF](https://img.shields.io/badge/Watch%20Face%20Format-2-blue)
![Android](https://img.shields.io/badge/Android-API%2034%2B-green)
![Collection](https://img.shields.io/badge/Collection-9%20faces-orange)

## Galeria

<table>
<tr>
<td align="center" width="33%"><img src="docs/previews/depth.png" width="230" alt="Galaxy Depth Pro"/><br/><b>Galaxy Depth Pro</b><br/>Híbrido • profundidade e 30 cores</td>
<td align="center" width="33%"><img src="docs/previews/classic.png" width="230" alt="Galaxy Classic 9"/><br/><b>Galaxy Classic 9</b><br/>Grafite rebaixado • ponteiro flutuante</td>
<td align="center" width="33%"><img src="docs/previews/minimal.png" width="230" alt="Minimal Edge"/><br/><b>Minimal Edge</b><br/>Digital minimalista</td>
</tr>
<tr>
<td align="center" width="33%"><img src="docs/previews/fitness.png" width="230" alt="Fitness Ring"/><br/><b>Fitness Ring</b><br/>Esportivo • indicadores de saúde</td>
<td align="center" width="33%"><img src="docs/previews/elegant.png" width="230" alt="Elegant Analog"/><br/><b>Elegant Analog</b><br/>Analógico • acabamento dourado</td>
<td align="center" width="33%"><img src="docs/previews/imf.png" width="230" alt="Mission Impossible"/><br/><b>Mission Impossible</b><br/>IMF • ponteiros e faísca móvel</td>
</tr>
<tr>
<td align="center" width="33%"><img src="docs/previews/vendetta.png" width="230" alt="V de Vingança"/><br/><b>V de Vingança</b><br/>Fogos em V • partículas móveis</td>
<td align="center" width="33%"><img src="docs/previews/horizon.png" width="230" alt="Cosmic Horizon"/><br/><b>Cosmic Horizon</b><br/>Horizonte espacial • reflexo solar</td>
<td align="center" width="33%"><img src="docs/previews/avengers.png" width="230" alt="Avengers"/><br/><b>Avengers</b><br/>Reator Arc • anéis em rotação</td>
</tr>
</table>

> Miniaturas geradas pelo projeto com dados ilustrativos. Não são capturas físicas nem demonstrações de movimento. A aparência pode variar conforme tela, configurações e provedores.

## Downloads

Compilação de 16/12/2026, com nove variantes aprovadas no CI e novos efeitos de movimento.

| Pacote | Conteúdo |
|---|---|
| [Coleção completa](https://github.com/mariojaa/Galaxy-Depth-Pro/actions/runs/49891777600/artifacts/17043871506) | 9 APKs • 2,59 MB |
| [Delphi Animated Edition](https://github.com/mariojaa/Galaxy-Depth-Pro/actions/runs/49891777600/artifacts/17043113134) | 4 APKs temáticos • 2,09 MB |

[Execução validada](https://github.com/mariojaa/Galaxy-Depth-Pro/actions/runs/49891777600) · [Compilações recentes](https://github.com/mariojaa/Galaxy-Depth-Pro/actions)

Os ZIPs do GitHub Actions podem exigir login e expiram. APKs de debug, não publicados na Play Store.

## Recursos e personalização

- Galaxy Depth: 30 cores e seis coroas virtuais, relógio híbrido e complicações.
- Classic 9: fundo grafite com relevo direcional, ponteiro das horas flutuante, segundos laranja e hora digital superior opcional.
- Minimal, Fitness e Elegant: layouts independentes com opções próprias.
- Temáticos: arte individual, quatro complicações editáveis, marca predefinida ou oculta, cores, opção de desligar arte e efeitos.
- AOD: redução de elementos gráficos conforme o layout.
- Horários, datas e dados de saúde dinâmicos conforme os provedores disponíveis.

### Animações temáticas

| Tema | Efeito implementado |
|---|---|
| IMF | Faísca móvel |
| V de Vingança | Partículas e faíscas móveis |
| Cosmic Horizon | Reflexo solar móvel |
| Avengers | Anéis luminosos em rotação |

Os efeitos usam camadas WFF com transformações dependentes dos segundos. Ative **Efeitos luminosos** no editor e teste com a tela ativa. A compilação foi aprovada; a fluidez e a reprodução no relógio físico ainda precisam ser confirmadas. Não são vídeos de fundo.

## Compatibilidade

Wear OS 5 ou posterior, API 34+, WFF 2. Espaço lógico circular de 432 × 432, escalado pelo sistema. Galaxy Watch 7 é o dispositivo de referência. Outros modelos exigem teste. [Documentação WFF](https://developer.android.com/training/wearables/wff/setup).

## Instalação

### Pelo celular (Bugjaeger)

1. Baixe e extraia o ZIP.
2. Ative opções de desenvolvedor e depuração sem fio no relógio, em rede confiável.
3. Pareie e conecte o Bugjaeger usando os endereços e portas exibidos pelo relógio.
4. Na seção de pacotes, instale o APK desejado.
5. Selecione o mostrador no relógio e mantenha pressionado para personalizar.
6. Desative a depuração após terminar.

### Pelo computador (ADB)

```sh
adb pair IP:PORTA_DE_PAREAMENTO
adb connect IP:PORTA_DE_DEPURACAO
adb install -r Galaxy-depth.apk
adb install -r Galaxy-classic.apk
adb install -r Galaxy-minimal.apk
adb install -r Galaxy-fitness.apk
adb install -r Galaxy-elegant.apk
adb install -r Galaxy-imf.apk
adb install -r Galaxy-vendetta.apk
adb install -r Galaxy-horizon.apk
adb install -r Galaxy-avengers.apk
```

Os nove pacotes são independentes. Instale apenas os desejados. Em caso de assinatura incompatível, pode ser necessário desinstalar a versão anterior, perdendo suas configurações.

## Samsung Health e estresse

Os mostradores usam complicações do Wear OS; não medem estresse diretamente. Se o Samsung Health fornecer somente texto ou ícone, a barra numérica não pode ser preenchida. A representação em faixas depende de uma leitura compatível do provedor. Não são inventados valores. A integração numérica de estresse permanece pendente de confirmação no Galaxy Watch 7.

Frequência cardíaca, passos e outros dados dependem dos provedores, permissões e configurações. Não é um dispositivo médico.

## Compilação

JDK 17, Gradle 8.9, Android SDK 35, Python 3 e Pillow.

```sh
python3 -m pip install Pillow
python3 tools/generate_icons.py
python3 tools/generate_collection.py
python3 tools/generate_themes.py
python3 tools/test_themes.py
gradle :app:assembleDebug
```

Saída: `app/build/outputs/apk/<flavor>/debug/app-<flavor>-debug.apk`.

O CI gera recursos, valida os nove XMLs com o validador oficial WFF 2, compila e publica os dois pacotes ZIP. A validação estrutural não substitui testes físicos.

## Estrutura

- `app/src/main/res/raw/watchface.xml`: layout base.
- `tools/generate_icons.py`: recursos gráficos.
- `tools/generate_collection.py`: variantes clássicas e miniaturas.
- `tools/generate_themes.py`: quatro temas, efeitos e miniaturas.
- `assets/themes/`: artes temáticas.
- `docs/previews/`: galeria de miniaturas geradas.
- `.github/workflows/build.yml`: CI.
- [THEMES.md](THEMES.md): detalhes dos temas.

## Histórico

| Etapa | Alterações |
|---|---|
| 0.7–1.2 | Validação XML, profundidade, cores, coroas e recursos de saúde |
| Collection 2.0 | Cinco mostradores independentes |
| Revisão Classic | Relevo grafite reforçado e hora digital opcional |
| Delphi Collection | Quatro novos temas e nove APKs |
| Animated Edition | Camadas de movimento e iluminação reforçada |

## Testes

- [x] Compilação e validação WFF dos nove mostradores.
- [x] Miniaturas individuais geradas.
- [ ] Confirmar animações atualizadas no Galaxy Watch 7.
- [ ] Confirmar leitura numérica de estresse.
- [ ] Medir consumo e verificar AOD e outras telas circulares.

## Créditos

Projeto independente de **Mario Araujo**. Samsung, Galaxy Watch, Google e as marcas e personagens temáticos pertencem aos respectivos titulares. Sem afiliação oficial. A publicação comercial de temas de terceiros pode exigir autorização dos titulares.

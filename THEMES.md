# Delphi — coleção temática

Quatro novos aplicativos independentes para Galaxy Watch 7 / Wear OS 5+ (WFF 2), sem substituir os cinco anteriores.

| Flavor | Mostrador | Arte |
|---|---|---|
| imf | Missão Impossível | Instrumento tático IMF, hora analógica e digital |
| vendetta | V de Vingança | Fogos em V, máscara e partículas animadas |
| horizon | Cosmic Horizon | Aurora cósmica e horizonte planetário |
| avengers | Avengers | Equipe de heróis e reator azul com brilho pulsante |

Cada um possui arte individual, miniatura, horário digital real, data, opções de cor e marca (incluindo sem marca), quatro complicações editáveis e opção para desligar a arte e os efeitos. A arte é desligada no modo ambiente. Os dados de saúde são obtidos pelos provedores Wear OS; os números da miniatura são apenas demonstrativos. O serviço de stress Samsung pode fornecer somente texto/ícone; a barra mostra nível real apenas com um provedor RANGED_VALUE. Não se inventa leitura numérica.

As artes foram produzidas a partir das referências aprovadas, sem horas, valores de saúde ou ponteiros embutidos. Os efeitos são camadas WFF separadas com Transform/Animation.

## Build
O workflow gera todas as variantes, executa testes estruturais, passa os XMLs no validador oficial WFF v2 e compila APKs de debug. A saída `Delphi-Tematicos-4-APKs` contém exclusivamente os quatro novos. Instale cada APK no relógio via ADB/Bugjaeger e escolha o mostrador no seletor Wear OS. Para verificar leituras reais, selecione os provedores no editor e permita os dados solicitados pelo relógio.

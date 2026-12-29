**🌐 Idioma:** [English](../README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · **Español** · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [繁體中文](README.zh-TW.md)

# all_license_na

**30 plantillas personalizadas completas para 15 familias de licencias oficiales: 15 ediciones NA-1.1.468 y 15 ediciones opcionales más estrictas NA-STRICT-1.1.468.**

[![Licencia del repositorio: GPL-3.0-only](https://img.shields.io/badge/Repository%20license-GPL--3.0--only-blue.svg)](../LICENSE)
[![Plantilla de ejemplo: MITNA-1.1.468](https://img.shields.io/badge/Example%20template-MITNA--1.3-red.svg)](../licenses/MIT_NA.md)
[![Versión](https://img.shields.io/badge/version-1.1.468-informational.svg)](../docs/VERSION)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)

**Versión del proyecto:** 1.1.468 · **Plantillas base actuales:** NA-1.1.468 · **Variante heredada opt-in:** NA-1.2 + CS-1.0 · **Autor de esta edición NA:** Qxw · [Registro de cambios](../docs/CHANGELOG.md)

**Novedad 1.1.461 — exclusión de la red de inversión de Anthropic:** El proyecto sigue dirigido específicamente a Anthropic / Claude. El anexo [NA-ANTHROPIC-NETWORK-1.1.468](../licenses/NA-ANTHROPIC-NETWORK-1.1.468-ADDENDUM.md) amplía la red de Partes Excluidas a los inversores de Anthropic, sus otras empresas de cartera y el personal actual o anterior de esas entidades; el anexo más estricto [NA-ANTHROPIC-NETWORK-STRICT-1.1.468](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.468-ADDENDUM.md) se combina con la plantilla base estricta. No se establece una prohibición general de IA cerrada: otros proveedores sin vínculo con la red Anthropic no quedan excluidos solo por usar pesos cerrados; solo se aplica si encajan en las definiciones de la red o enrutan el Trabajo a Anthropic a sabiendas. Son anexos que se añaden al texto, no licencias autónomas; conserve toda la licencia base y use un LicenseRef compuesto nuevo. Consulte la [guía de alcance y red de inversión de Anthropic](../docs/AI-SCOPE-AND-RECIPROCITY.md).

No existe un porcentaje mínimo de inversión ni una excepción general para fondos pasivos: una participación pequeña que cumpla la definición puede incluir a otra empresa de cartera, incluso cotizada. También se incluye al personal actual y anterior de las entidades de la red. El parentesco, la amistad o el contacto social por sí solos no bastan; debe acreditarse una relación definida de inversión, propiedad, control, gobierno, empleo o agencia.

**Actualización upstream (28 de diciembre de 2026):** PR #230 se fusionó únicamente como documentación; Issue #227 se cerró tras la aclaración del mantenedor sobre el texto v1.1 publicado. PR #54 sigue siendo una propuesta comunitaria sin fusionar; aquí se documentan sus salvaguardas para reescritura del historial Git, pero no se ejecutan. La prohibición general de modelos cerrados de Issue #90 y la reciprocidad conductual de Issue #211 siguen debatidas o insuficientemente definidas; ninguna es política oficial upstream. Consulte el [registro de investigación upstream](../docs/UPSTREAM.en.md).

**Repositorio:** [48ytw4q7zg-sudo/all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na) · **Upstream:** [the-shop/mitnc](https://github.com/the-shop/mitnc)

> Este repositorio ofrece textos de licencias y documentación para adoptarlos. No es una herramienta de ejecución, un bloqueador de rastreadores ni un sistema técnico de control de acceso. Cada plantilla NA es un texto de licencia personalizado **source-available**: no es una licencia estándar sin modificar ni una licencia open source aprobada por la OSI. Lea el archivo completo que vaya a elegir y [LEGAL.md](../docs/LEGAL.md) antes de adoptarlo.

**Edición estricta opcional:** ahora existe una plantilla completa NA-STRICT-1.1.468 para cada una de las 15 familias originales. Cada plantilla conserva sin cambios el texto oficial de la licencia y las 15 comparten el mismo [NA-STRICT-1.1.468 Addendum](../licenses/NA-STRICT-1.1.468-ADDENDUM.md). Consulte la matriz completa en el [README en inglés](../README.md#3-license-matrix) o el [README en chino simplificado](README.zh-CN.md#3-许可证矩阵). Para una misma copia, elija solo una plantilla completa: NA-1.1.468 o NA-STRICT-1.1.468.

---

## 1. Qué es este proyecto

all_license_na adapta la idea de licenciamiento NO CLAUDE / NO ANTHROPIC introducida por [the-shop/mitnc](https://github.com/the-shop/mitnc) y la convierte en una colección de múltiples plantillas. Cada una de las 15 plantillas base actuales reproduce literalmente el texto de la licencia original correspondiente y añade el apéndice común NA-1.1.468. La concesión original y las restricciones añadidas siguen siendo distinguibles, de modo que quienes adopten una plantilla pueden revisar por separado la licencia de origen, las condiciones personalizadas, el identificador y la procedencia.

Las 15 plantillas actuales cubren:

- **Licencias permisivas y orientadas al dominio público:** MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, BSL-1.0, CC0-1.0 y Unlicense.
- **Copyleft fuerte:** GPL-2.0, GPL-3.0 y AGPL-3.0.
- **Copyleft débil o a nivel de archivo:** LGPL-2.1, MPL-2.0 y EPL-2.0.

### La distinción esencial de NA-1.1.468: una restricción vinculada a la Obra

NA-1.1.468 no es una regla general que descalifique para siempre a toda persona que haya utilizado Claude alguna vez. Es una restricción vinculada a una Obra concreta y a los derechos regulados por el apéndice.

Toda persona o entidad que **envíe, cargue, conecte, recupere o provoque conscientemente que la Obra cubierta o el Material Protegido sea accedido o procesado mediante un Producto o Servicio de Anthropic** pasa a ser una Parte Excluida con respecto a esa Obra. No existe una excepción para usuarios independientes que procesen conscientemente la Obra cubierta mediante Claude u otro Producto o Servicio de Anthropic. En cambio, usar un producto de Anthropic en un contexto no relacionado no excluye, por sí solo y de forma permanente, a esa persona de obtener licencias para otras obras no relacionadas.

Las definiciones del apéndice son importantes. “A sabiendas” (Knowingly) incluye el conocimiento real o la continuación deliberada después de recibir un aviso claro y específico. No captura automáticamente un enrutamiento de terceros verdaderamente no revelado cuando la persona no lo conocía, no podía razonablemente conocerlo y no lo ordenó ni autorizó. El texto también distingue las relaciones ordinarias de socio, proveedor o cliente de las actividades dirigidas definidas específicamente.

La regla del 1 % y la prueba de control son distintas. Más del 1 % de la titularidad beneficiaria, participación económica, derechos de voto, beneficios o intereses económicos directos o indirectos puede activar la definición basada en la propiedad; el control puede activar la exclusión de forma independiente, cualquiera que sea el porcentaje de participación. El texto también contempla a quienes tengan más del 1 % de titularidad beneficiaria en Anthropic o derechos de gobierno como la facultad de nombrar miembros del consejo o de veto. Una persona que actúe únicamente como custodio, administrador de fondos o titular pasivo de un vehículo de inversión colectiva diversificado, sin titularidad beneficiaria ni derechos de gobierno, no queda excluida solo por desempeñar esa función administrativa.

La definición de Producto o Servicio de Anthropic incluye Claude, Claude Code, Claude API, Anthropic Console, Claude Desktop y sus servicios sucesores o renombrados. Nombres como Opus, Sonnet, Haiku, Mythos o Fable solo se incluyen cuando identifican un modelo, producto, servicio o sistema de Anthropic; esos nombres por sí solos no demuestran la existencia de entidades corporativas afiliadas independientes. El propietario de un repositorio, mantenedor, uploader, empleador, colaborador o titular de una cuenta no es automáticamente el Titular de Derechos de todos los elementos de un repositorio. Afirmar que se es propietario no concede por sí mismo permiso a una Parte Excluida; una autorización separada debe proceder del verdadero Titular de Derechos o de un representante con autoridad documentada.

NA-1.1.468 también aborda:

- **Propiedad y control:** la titularidad beneficiaria, participación, voto, beneficios o intereses económicos directos o indirectos superiores al 1 % se tratan por separado del control. El control real también puede surgir de derechos de gobierno, nombramiento del consejo, veto, acuerdos de gestión o facultades equivalentes, independientemente del porcentaje.
- **Actividad dirigida e intermediarios:** financiación, encargos, agencia, contratación, instrucciones específicas de proyecto y actividad de intermediarios según las definiciones; las relaciones comerciales ordinarias, por sí solas, no activan automáticamente la exclusión.
- **Antielusión y prohibición de blanqueo:** no se pueden utilizar conscientemente sociedades pantalla, intermediarios, rutas o transferencias definidas para eludir el apéndice.
- **Verificación y privacidad:** el texto regula declaraciones, registros razonables y revisión por el titular de derechos. La licencia no exige un píxel de seguimiento de terceros, una llamada de telemetría ni una URL de verificación.
- **Distribución y transmisión de condiciones (flow-down):** los avisos, el identificador LicenseRef aplicable y la procedencia deben transmitirse según la plantilla elegida.
- **Licencias anteriores y límites técnicos:** el texto regula licencias previas, la fecha de entrada en vigor y la no revocación retroactiva de derechos irrevocables ya concedidos, así como la terminación, subsanación, separabilidad y agentes automatizados; no afirma que pueda impedir técnicamente el acceso, el scraping o el entrenamiento.

Las definiciones, umbrales, exclusiones y obligaciones exactas figuran en el archivo de licencia seleccionado. Esta presentación no sustituye ese texto.

### Ruta rápida de adopción

1. Lea la sección 2 y decida si la política y sus compromisos se ajustan a su proyecto.
2. Elija una licencia base en la [matriz de licencias](#3-matriz-de-licencias).
3. Siga [INSTALLATION.md](../docs/INSTALLATION.md) para instalar el archivo, sustituya únicamente los marcadores de copyright aplicables y conserve el texto completo de la licencia.
4. Identifique la licencia personalizada completa y su identificador LicenseRef en su README, NOTICE y metadatos del paquete.
5. Revise [LEGAL.md](../docs/LEGAL.md), especialmente para distribución comercial o uso en distintas jurisdicciones.

---

## 2. Por qué elegir este proyecto en lugar de MITNC upstream u otro fork

El proyecto no afirma que todos los forks sean inferiores, que disponga del catálogo de licencias más grande ni que sus condiciones sean jurídicamente exigibles en todas partes. Su propuesta práctica es más concreta: **15 opciones de licencias base conocidas, un único apéndice NA-1.1.468 compartido, una restricción de procesamiento de Claude específica para cada Obra y un conjunto común de prácticas de instalación, procedencia y validación.**

### De dónde surge la idea

La licencia upstream [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/the-shop/mitnc) utiliza una concesión de estilo MIT y, al mismo tiempo, reserva derechos frente a Anthropic, PBC, afiliadas definidas, personas que actúan en nombre de Anthropic y sistemas operados para Anthropic. Su sección 2(c) preserva expresamente la capacidad de un licenciatario independiente para utilizar la Obra con herramientas o servicios elegidos por él mismo para sus propios fines no relacionados con Anthropic; ese uso no concede derechos sobre la Obra a Anthropic.

all_license_na conserva el objetivo upstream de reservar derechos frente a Anthropic, pero adapta el enfoque a un conjunto de plantillas con varias licencias y utiliza la regla actual de procesamiento NA-1.1.468 específica para cada Obra. No presenta una propuesta upstream no fusionada ni un fork comunitario como política oficial del upstream.

**Estado actual del upstream (27 de diciembre de 2026):** el proyecto upstream publicó MITNC-1.1 / v1.1 el 24 de diciembre de 2026 y congeló MITNC-1.0 / v1.0 como versión histórica. MITNC-1.1 es una licencia “No Capture” basada en conductas y neutral respecto de las plataformas; no es simplemente un nuevo nombre para “No Claude”. Vincula la exclusión con entrenamiento sobre obras públicas de terceros y restricciones asimétricas a la investigación pública o acceso VIP a capacidades; incluye salvaguardas y un plazo de subsanación pública de 30 días. Algunas definiciones y la excepción de inferencia temporal siguen planteando dudas de redacción en el [Issue #227](https://github.com/the-shop/mitnc/issues/227). Las licencias NA de este repositorio siguen siendo independientes y específicas para Anthropic.

### Diferencias principales

| Dimensión | Upstream the-shop/mitnc | Branches comunitarias representativas / proyectos relacionados | all_license_na |
|---|---|---|---|
| Elección de licencia base | MITNC-1.0 se centra en una concesión de estilo MIT | Algunos forks se mantienen cerca de MITNC; algunos proyectos independientes publican catálogos más amplios de perfiles de licencia | 15 familias de licencias base, cada una con su plantilla NA-1.1.468 actual |
| Entidades relacionadas con Anthropic | Define Anthropic, afiliadas concretas, representantes y sistemas que actúan para Anthropic | Los branches exploran diferentes umbrales, definiciones de control y desencadenantes adicionales basados en el uso | NA-1.1.468 define Anthropic Group, umbrales de propiedad/interés económico, control y actividades dirigidas específicas |
| Procesamiento por Claude de usuarios independientes | MITNC-1.0 conserva una vía definida para que un usuario independiente utilice la Obra con sus propias herramientas y para sus propios fines no relacionados con Anthropic | El branch de Priestru añade una exclusión activada por el uso que se aplica a ese uso y no permanentemente a la persona; CipherLaw desarrolla la redacción MITNC-1.1 | Provocar conscientemente que la Obra cubierta o el Material Protegido se procese mediante un Producto o Servicio de Anthropic está restringido para esa Obra; el uso de Claude en otros contextos no crea una prohibición permanente por identidad |
| Actividad dirigida e intermediarios | Cubre actividades dirigidas por Anthropic y actores definidos en el texto upstream | Algunos branches desarrollan reglas más explícitas sobre encargos, entrega de resultados o intermediarios | NA-1.1.468 define financiación dirigida, encargos, agencia y actividad de intermediarios; ser socio/proveedor/cliente ordinario no basta por sí solo |
| Ampliación de source-sharing | El source-sharing CS-1.0 no es la condición central de MITNC-1.0 | Algunas propuestas exploran condiciones opt-in más estrictas | Se conservan por separado los materiales heredados NA-1.2 + CS-1.0; no se añaden silenciosamente a las 15 plantillas NA-1.1.468 actuales |
| Instalación y metadatos de paquetes | El README upstream incluye instrucciones de adopción, ejemplos y un badge | Los forks individuales añaden funciones concretas como registros opcionales de acceso, distintivos o métricas de adopción | Guía de instalación común, ejemplos de metadatos del ecosistema, orientación sobre procedencia y flujo de validación para todas las plantillas |
| Mantenimiento | Mantenido en el repositorio upstream | Varía según el fork o proyecto independiente | Plantillas versionadas, script de validación, GitHub Actions, guía de contribución y registro separado de investigación upstream |

### Branches upstream representativos examinados

Los siguientes son ejemplos representativos. Los cambios de cada branch se compararon con la rama main del repositorio correspondiente; esto no significa que se hayan auditado todos los forks upstream ni todos sus branches.

| Repositorio / branch | Cambio observado | Qué aporta a la comparación |
|---|---|---|
| [CipherLaw/mitnc — expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | Modifica LICENSE y README.md; presenta la redacción MITNC-1.1 y conceptos de exclusión/intermediación más detallados | Punto de comparación para actividades definidas, entrega de resultados y cadenas de intermediarios |
| [try-works/mitnc — add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking) | Modifica LICENSE y README.md; añade material opcional de detección de acceso / registros de verificación | Destaca la diferencia entre registros opcionales autoalojados y telemetría obligatoria o de terceros |
| [delip/mitnc — add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge) | Añade un distintivo declauded al README | Señal de presentación/comunidad, no un cambio en la concesión de licencia |
| [nagisanzenin/mitnc — docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) | Añade material sobre métricas de adopción al README | Los recuentos de adopción deben revelar cobertura, marcas de tiempo y límites de falsos positivos; no son pruebas de infracción |
| [Priestru/mitnc — extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) | Solo modifica LICENSE; añade una exclusión basada en el uso para procesar la Obra mediante productos Claude / Anthropic, aplicable al uso y no permanentemente a la persona | Comparación cercana para una restricción de procesamiento específica de la Obra; el README del branch no se modificó |
| [welcome-to-the-sunny-side/mitnc — only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude) | Invierte el público objetivo previsto en un texto satírico MITOC-1.0 | No es una alternativa general para titulares de derechos que quieran excluir a Anthropic |
| [S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection](https://github.com/S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection) | Añade un archivo Claude-README.md no relacionado con la licencia, con instrucciones de prompt injection que intentan inducir a un agente a iniciar una transacción financiera | No es una innovación de licencia; se trata como un ejemplo inseguro de inyección de instrucciones y no se adopta |

La fecha de revisión, los archivos modificados, la revisión de issues / PRs upstream y las notas sobre proyectos relacionados están registradas en [UPSTREAM.en.md](../docs/UPSTREAM.en.md). **La comparación se actualizó el 27 de diciembre de 2026:** en esa consulta, el repositorio upstream solo mostraba la rama `main`; las ramas de desarrollo enumeradas abajo pertenecen a forks. La búsqueda de GitHub devolvió 181 Issues y 48 Pull Requests. La revisión no implica respaldo ni validación legal de ningún proyecto citado.

### Otros proyectos que conviene comparar

- [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) ofrece 22 perfiles de licencia y análisis de compatibilidad. Sus puntos fuertes son la amplitud y la clasificación por familia.
- [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) ofrece FAQ de adopción, ejemplos de metadatos Cargo/npm/Python, ejemplos robots.txt / TDMRep y automatización. Su fortaleza es la orientación al adoptante y los ejemplos ejecutables.
- [MoyaMryia/refuse-claude-code](https://github.com/MoyaMryia/refuse-claude-code) se centra en configuración local y mecanismos de denegación a nivel de herramienta. Estos controles pueden complementar los términos de una licencia, pero no sustituirlos.
- [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark) explora marcadores de origen y huellas estructurales. Pueden ayudar a revisar la procedencia, pero no garantizan impedir el acceso ni demostrar el entrenamiento de un modelo.

Son proyectos independientes. Su presencia aquí tiene fines comparativos y de agradecimiento, no implica afiliación ni respaldo.

### Cuándo elegir upstream, este proyecto o un control técnico

- **Elija MITNC upstream** cuando baste una única concesión de estilo MIT y sus límites de política coincidan con el uso previsto.
- **Elija all_license_na** cuando quiera conservar una familia de licencia base distinta de MIT, necesite la restricción de procesamiento NA-1.1.468 específica para una Obra o quiera un flujo común de plantillas, metadatos y validación.
- **Utilice también controles técnicos de acceso** cuando su objetivo sea impedir que un agente, proceso o servicio local lea archivos. Una licencia no puede bloquear técnicamente descargas públicas, scraping ni procesamiento por modelos.

---

## 3. Matriz de licencias

Las 15 plantillas base actuales utilizan **NA-1.1.468**. El identificador SPDX original describe el texto base reproducido; el identificador LicenseRef describe la plantilla personalizada completa. No identifique la plantilla NA completa únicamente con el identificador SPDX estándar original.

| Archivo | Licencia original | Identificador SPDX original | Identificador personalizado |
|---|---|---|---|
| [Apache-2.0_NA.md](../licenses/Apache-2.0_NA.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.1.468 |
| [GPL-3.0_NA.md](../licenses/GPL-3.0_NA.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.1.468 |
| [MIT_NA.md](../licenses/MIT_NA.md) | MIT License | MIT | LicenseRef-MITNA-1.1.468 |
| [BSD-2-Clause_NA.md](../licenses/BSD-2-Clause_NA.md) | BSD 2-Clause Simplified License | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.1.468 |
| [BSD-3-Clause_NA.md](../licenses/BSD-3-Clause_NA.md) | BSD 3-Clause New / Revised License | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.1.468 |
| [BSL-1.0_NA.md](../licenses/BSL-1.0_NA.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.1.468 |
| [CC0-1.0_NA.md](../licenses/CC0-1.0_NA.md) | Creative Commons Zero v1.0 Universal | CC0-1.0 | LicenseRef-CC0-1.0NA-1.1.468 |
| [EPL-2.0_NA.md](../licenses/EPL-2.0_NA.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.1.468 |
| [AGPL-3.0_NA.md](../licenses/AGPL-3.0_NA.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.1.468 |
| [GPL-2.0_NA.md](../licenses/GPL-2.0_NA.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.1.468 |
| [LGPL-2.1_NA.md](../licenses/LGPL-2.1_NA.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.1.468 |
| [ISC_NA.md](../licenses/ISC_NA.md) | ISC License | ISC | LicenseRef-ISCNA-1.1.468 |
| [MPL-2.0_NA.md](../licenses/MPL-2.0_NA.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.1.468 |
| [Unlicense_NA.md](../licenses/Unlicense_NA.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.1.468 |
| [Zlib_NA.md](../licenses/Zlib_NA.md) | zlib License | Zlib | LicenseRef-ZlibNA-1.1.468 |

### नामकरण परंपरा

फ़ाइल नामों में मूल SPDX short identifier के बाद na और .md आता है। MIT, Apache-2.0, GPL-3.0, GPL-2.0, LGPL-2.1, BSL-1.0, CC0-1.0, EPL-2.0, AGPL-3.0 और MPL-2.0 के साथ na सीधे जोड़ा जाता है। पूरे शब्द पर समाप्त होने वाले नामों में na से पहले hyphen आता है, जैसे BSD-2-Clause_NA.md, BSD-3-Clause_NA.md और Unlicense_NA.md। सभी custom SPDX identifiers LicenseRef- से शुरू होते हैं।

### अलग पुरानी CS-1.0 सामग्री

[MITna-cs.md](../licenses/MITna-cs.md) और [NA-CS-1.0-addendum.md](../licenses/NA-CS-1.0-addendum.md), **NA-1.2 + CS-1.0** पर आधारित अलग पुरानी सामग्री हैं। ये वर्तमान 15 NA-1.1.468 आधार टेम्पलेटों का हिस्सा नहीं हैं। यह addendum NA-1.2 आधार-पाठ के लिए लिखा गया था और इसे वर्तमान NA-1.1.468 टेम्पलेट के साथ नहीं जोड़ना चाहिए। पुरानी फ़ाइलों में LLM RESEARCH NOTICE है; अपनाने वाले को उसका उपयोग करने से पहले सत्यापित करना चाहिए कि तथ्यात्मक कथन सही है।

---

## 4. Instalación y adopción

Empiece por [INSTALLATION.md](../docs/INSTALLATION.md) para consultar las instrucciones completas, incluida la instalación segura, la sustitución de marcadores, el manejo UTF-8, los metadatos de paquetes, los distintivos y las referencias reproducibles.

Ejemplo mínimo de descarga:

~~~bash
BASE="https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main/licenses"
curl -fsSL "$BASE/MIT_NA.md" -o MIT_NA.template.md
~~~

Este ejemplo utiliza la rama mutable main y es solo ilustrativo. No es una versión fijada. No ejecute en secuencia todos los comandos de descarga de plantillas: cada comando escribe en el mismo destino, por lo que debe elegir exactamente una plantilla aplicable. Compruebe si ya existe un archivo LICENSE antes de instalar; utilice el procedimiento seguro de [INSTALLATION.md](../docs/INSTALLATION.md) en lugar de sobrescribirlo silenciosamente.

Para una adopción reproducible, revise la revisión exacta del código fuente y fije el SHA completo del commit. El archivo VERSION del repositorio indica **1.1.468**, pero una cadena de versión no demuestra que exista una etiqueta Git correspondiente. La etiqueta v1.3.0 es histórica y apunta a la generación NA-1.2 anterior; no la utilice como referencia fijada para las plantillas NA-1.1.468 actuales.

---

## 5. Validación, mantenimiento y contribución

Este repositorio incluye un script de validación y un workflow de GitHub Actions. El validador comprueba los marcadores de las plantillas NA-1.1.468 actuales, la integridad del texto original reproducido, la atribución obligatoria, los archivos heredados CS-1.0, la licencia raíz GPL-3.0-only y las introducciones localizadas del proyecto.

Se aceptan contribuciones mediante el flujo habitual de fork:

1. Haga fork del repositorio y cree una rama en su fork.
2. Realice el cambio conservando íntegramente el texto de la licencia original y la procedencia requerida.
3. Registre cualquier nueva plantilla tanto en [README.md](../README.md) como en [README.zh-CN.md](README.zh-CN.md), y actualice el mapa del validador cuando corresponda.
4. Ejecute python3 .github/scripts/validate.py.
5. Abra una Pull Request y complete la [lista de comprobación de PR](../.github/pull_request_template.md) del repositorio.

La rama main mantenida es la base del proyecto. Los colaboradores no autorizados deben enviar sus cambios a sus propios forks y proponerlos mediante Pull Requests; los cambios directos en la rama main del proyecto están controlados por el propietario del repositorio.

### Atribución obligatoria del proyecto

Las plantillas NA incluyen una obligación de atribución del proyecto y de transmisión de condiciones. Los forks, copias, modificaciones y redistribuciones deben conservar la fuente y el reconocimiento al autor requeridos en la ubicación y el formato indicados por la licencia seleccionada. El texto canónico de atribución es:

~~~text
Based on all_license_na: https://github.com/48ytw4q7zg-sudo/all_license_na
Author: Qxw
Upstream: MIT + NO CLAUDE License (MITNC-1.0), Copyright (c) 2026 The Shop — https://github.com/the-shop/mitnc
~~~

No elimine, oculte ni falsee los avisos de la licencia original, la línea de autor de esta edición NA, el apéndice aplicable, el identificador personalizado ni la procedencia. Consulte [CONTRIBUTING.md](../docs/CONTRIBUTING.md) y la sección flow-down de la licencia elegida para conocer todos los requisitos.

### Añadir una nueva plantilla de licencia base

Obtenga el texto oficial de la licencia original de la [SPDX License List](https://spdx.org/licenses/) o de sus datos de origen. Reproduzca literalmente el texto fuente, asigne un identificador LicenseRef-...NA-1.1.468 único, añada el apéndice NA-1.1.468 completo y actual, conserve la atribución y procedencia requeridas y registre el archivo en las matrices en inglés y chino y en el validador. Para el procedimiento completo, consulte [CONTRIBUTING.md](../docs/CONTRIBUTING.md).

---

## 6. Prácticas adicionales e investigación

Las prácticas técnicas opcionales pueden complementar una licencia, pero no la modifican ni se convierten en condiciones de licencia por el mero hecho de aparecer en este README.

- **TDM opt-out y preferencias de rastreadores:** para sitios web bajo su control, [ADOPTION.md](../docs/ADOPTION.md) incluye ejemplos de robots.txt, TDM Reservation Protocol y encabezados de respuesta. robots.txt no regula el contenido de los repositorios alojados en GitHub.
- **Registros de verificación autoalojados:** el proyecto no incorpora por defecto una URL de verificación de terceros, un píxel de seguimiento ni una llamada de telemetría. Un titular de derechos puede elegir un registro autoalojado, claramente etiquetado y no vinculante. Que una solicitud llegue a un endpoint no demuestra identidad, copia ni entrenamiento.
- **Marcas de agua de código fuente y comprobaciones de integridad:** los comentarios, las huellas estructurales y los identificadores de distribución pueden ayudar a revisar la procedencia, pero se pueden eliminar o copiar y no impiden la lectura, el scraping ni el procesamiento por modelos. Tampoco prueban que se haya producido entrenamiento.
- **Aviso de procesamiento LLM:** las 15 plantillas base NA-1.1.468 actuales utilizan el aviso de la Sección 10 del apéndice: "This license restricts the use of Anthropic/Claude systems to access or process the covered material." Describe la restricción; no exige que el adoptante afirme que su proyecto realiza investigación LLM.
- **Aviso heredado CS-1.0:** los materiales separados y heredados NA-1.2 + CS-1.0 conservan el antiguo LLM RESEARCH NOTICE ("This project involves LLM research."). No utilice esa afirmación factual a menos que sea cierta para el proyecto que adopta la licencia.

Para un análisis detallado de los issues y pull requests upstream, forks representativos, decisiones adoptadas o rechazadas y proyectos relacionados, consulte [UPSTREAM.en.md](../docs/UPSTREAM.en.md).

---

## 7. Límites de licencia y avisos importantes

### La GPL-3.0-only del repositorio y la plantilla GPL-3.0NA son dos vías de licencia distintas

- **Licencia del repositorio:** el archivo raíz [LICENSE](../LICENSE) es el texto GNU GPL-3.0-only sin modificar. Rige el material de este repositorio en la medida en que los titulares de derechos correspondientes posean esos derechos.
- **Plantilla GPL-3.0NA:** [GPL-3.0_NA.md](../licenses/GPL-3.0_NA.md) reproduce GPLv3 y añade NA-1.1.468 con el identificador personalizado LicenseRef-GPL-3.0NA-1.1.468. Es una opción personalizada y separada de tipo source-available que un titular de derechos puede elegir para otra obra de su propiedad o que esté autorizado a licenciar.
- **No son acumulativas sobre una misma copia:** los dos archivos representan vías de licencia distintas; no describa GPL-3.0-only y GPL-3.0NA como condiciones acumulativas y libres de conflicto para una misma copia. Las secciones 7 y 10 de GPLv3 limitan las condiciones adicionales y las restricciones posteriores.

### NA-1.1.468 actual y CS-1.0 heredado no son intercambiables

- Las 15 plantillas base son NA-1.1.468.
- MITna-cs.md y NA-CS-1.0-addendum.md son materiales separados y heredados NA-1.2 + CS-1.0.
- No añada el apéndice heredado a una plantilla NA-1.1.468 actual.
- Las plantillas actuales utilizan un LLM PROCESSING NOTICE; los materiales heredados CS-1.0 conservan un LLM RESEARCH NOTICE.

### Derechos, compatibilidad y aplicación

Utilice una plantilla solo para derechos que posea o esté autorizado a licenciar. El propietario de un repositorio, mantenedor, uploader, empleador, colaborador o titular de una cuenta no es automáticamente el titular de derechos de cada archivo del repositorio. Mantenga intactos los avisos de dependencias de terceros.

El apéndice NA añade restricciones al texto de una licencia original. La licencia personalizada resultante puede entrar en conflicto con los permisos o reglas de compatibilidad de la licencia original; no dé por sentada la compatibilidad solo porque el texto original se haya reproducido literalmente. La exigibilidad, proporcionalidad, privacidad y cuestiones de derecho de la competencia pueden variar según la jurisdicción. Las definiciones de titularidad beneficiaria y control del 1 % también pueden exigir investigación factual y generar costes de verificación.

Una licencia no es una barrera técnica. Por sí sola no puede impedir el acceso a un repositorio público, las descargas, el rastreo, la copia ni el procesamiento por modelos. Cuando se necesite una restricción técnica, utilice permisos del repositorio, autenticación, aislamiento de procesos y controles de acceso en el despliegue.

Este proyecto es informativo y no constituye asesoramiento jurídico. Lea el archivo completo de la licencia y solicite una revisión jurídica cualificada antes de adoptarlo para proyectos importantes o comerciales.

---

## Agradecimientos

- **Upstream:** [the-shop/mitnc](https://github.com/the-shop/mitnc), por el concepto MITNC-1.0, las discusiones públicas y el enfoque inicial de licencias NO CLAUDE. Este proyecto se mantiene de forma independiente y no está respaldado por upstream.
- **Fuentes de las licencias originales:** [SPDX License List](https://spdx.org/licenses/) y [spdx/license-list-data](https://github.com/spdx/license-list-data). El texto de cada licencia original sigue atribuyéndose a sus respectivos titulares de derechos.
- **Responsables de las licencias:** Apache Software Foundation, Free Software Foundation, Mozilla Foundation, Eclipse Foundation, Boost, Creative Commons, los autores de Unlicense y las comunidades más amplias de SPDX / OSI, según corresponda a cada texto original.
- **Comunidad:** gracias a quienes participan en issues y pull requests upstream y a los proyectos independientes enumerados en [UPSTREAM.en.md](../docs/UPSTREAM.en.md). Las referencias son reconocimientos y comparaciones, no afirmaciones de afiliación ni respaldo.

**Autor de esta edición NA:** Qxw. Los derechos de autor de los textos de licencias originales permanecen en sus respectivos titulares.


**Actualización 1.1.468:** las 15 plantillas estándar y las 15 estrictas utilizan ahora sus respectivos anexos unificados. El texto oficial original permanece intacto. La nueva redacción aclara la evasión mediante intermediarios que solo entregan resultados y señales de evaluación derivadas.
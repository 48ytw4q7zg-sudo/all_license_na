**🌐 Idioma:** [English](README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · **Español** · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

# all_license_na

**Una colección mantenida de 13 plantillas de licencia personalizadas NA-1.3 para proyectos que necesitan definir una exclusión NO ANTHROPIC / NO CLAUDE específica para cada obra sin verse obligados a utilizar una única vía de licencia al estilo MIT.**

[Licencia del repositorio: GPL-3.0-only](LICENSE) · [Plantilla de ejemplo: MITNA-1.3](MITna.md) · **Versión: 1.3.1** · [Registro de cambios](CHANGELOG.md)

> Este repositorio contiene textos de licencias y documentación para adoptarlos; no es una herramienta de ejecución ni un sistema técnico de control de acceso. Las plantillas NA son condiciones personalizadas de tipo source-available, no licencias estándar de código abierto aprobadas por OSI. Antes de adoptarlas, lea la licencia completa que vaya a elegir y los [límites legales](LEGAL.md).

---

## 1. Qué es este proyecto

all_license_na amplía la idea del proyecto original [the-shop/mitnc](https://github.com/the-shop/mitnc) para admitir varias licencias de base. Cada plantilla base actual conserva íntegramente el texto de la licencia correspondiente y añade un apéndice común NA-1.3.

Las 13 plantillas abarcan las familias MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, GPL-2.0, GPL-3.0, AGPL-3.0, LGPL-2.1, MPL-2.0, EPL-2.0, BSL-1.0, CC0-1.0 y Unlicense.

La distinción central de la política es que se aplica a **una obra concreta**: quien envíe deliberadamente la Obra cubierta o Material Protegido a un producto Claude / Anthropic queda excluido respecto de esa Obra. El uso de Claude en trabajos no relacionados no crea por sí solo una exclusión permanente basada en la identidad. El alcance exacto, las definiciones, las excepciones y las obligaciones de transmisión están en el archivo de licencia completo que se elija.

### Ruta rápida

1. Compare las diferencias entre este proyecto, el upstream y los forks comunitarios representativos en la sección 2.
2. Elija una licencia de base en la [matriz de licencias](#3-matriz-de-licencias).
3. Siga la [guía de instalación](INSTALLATION.md), sustituya los marcadores de copyright pertinentes y conserve el texto completo de la licencia.
4. Declare en la documentación del proyecto y en los metadatos del paquete el nombre completo de la licencia y su identificador personalizado LicenseRef.

---

## 2. Por qué elegir all_license_na en lugar de MITNC upstream u otro fork

El objetivo no es afirmar que todos los derivados sean inferiores ni que una sola política sirva para todos. La diferencia práctica es la combinación de **varias licencias de base, una política NA-1.3 específica para cada obra y un flujo común de adopción y validación**.

| Dimensión | upstream the-shop/mitnc | Derivados comunitarios representativos | all_license_na |
|---|---|---|---|
| Elección de licencia base | MITNC-1.0, de estilo MIT, como vía principal | Suelen centrarse en una política o cambio documental concreto | 13 familias de licencias base, cada una con plantilla NA-1.3 |
| Entidades excluidas | Define Anthropic y determinadas afiliadas, representantes y sistemas operados por Anthropic | Algunos forks proponen exclusiones más amplias por entidad, uso o entrega de resultados | NA-1.3 define Anthropic Group, relaciones de propiedad/control y actividades dirigidas concretas |
| Procesamiento con Claude | MITNC-1.0 se centra en excluir Anthropic y sus sistemas; su texto permite a usuarios independientes usar sus propias herramientas para fines propios no relacionados con Anthropic | Por ejemplo, la propuesta MITNC-1.1 de CipherLaw desarrolla más el lenguaje de exclusión y entrega de resultados | Enviar conscientemente la Obra a un producto Claude / Anthropic está restringido para esa Obra; el uso de Claude en trabajos ajenos no genera una prohibición personal permanente |
| Obligaciones adicionales de compartir código fuente | No son una condición central de MITNC-1.0 | Algunas propuestas estudian obligaciones opt-in más estrictas | Se conserva una variante CS-1.0 antigua con nombre propio; no se añade silenciosamente a las 13 plantillas NA-1.3 |
| Material de adopción | Incluye indicaciones de instalación, metadatos de paquetes y distintivos | Algunos forks añaden registros de acceso opcionales, distintivos o métricas de adopción | Guía común de instalación, ejemplos de metadatos, convenciones de procedencia, validador y GitHub Actions |
| Mantenimiento y trazabilidad | Mantenido por el upstream | Varía según el fork | Plantillas versionadas, proceso de contribución, comprobaciones CI y registro separado de revisión upstream |

**Ramas representativas examinadas:** [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion), [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking), [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge), [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics), [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) y [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude). Son ejemplos representativos; no significa que se hayan auditado todos los forks upstream. El alcance y los resultados se documentan en [UPSTREAM.en.md](UPSTREAM.en.md).

### Cuándo elegir cada alternativa

- **Elija MITNC upstream** si basta una licencia sencilla de estilo MIT y sus límites de política se ajustan a sus necesidades.
- **Elija all_license_na** si desea conservar otra familia de licencia base, necesita la restricción de procesamiento NA-1.3 específica para cada obra o quiere materiales comunes de instalación, metadatos y validación.
- **Añada también controles de acceso a nivel de herramienta** si su objetivo es impedir que un programa o agente local lea archivos. Una licencia no es una barrera técnica y por sí sola no puede impedir descargas, scraping ni procesamiento por modelos.

El proyecto independiente [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) ofrece 22 perfiles de licencia y análisis de compatibilidad. [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) ofrece FAQ de adopción, ejemplos de metadatos y automatización. Tienen alcances y compromisos de diseño distintos; este proyecto no afirma tener el catálogo más amplio.

---

## 3. Matriz de licencias

Las 13 plantillas base actuales utilizan NA-1.3. Los identificadores personalizados siguientes comienzan por LicenseRef porque son textos de licencia personalizados, no identificadores estándar de licencia SPDX.

| Archivo | Licencia original | ID SPDX original | Identificador personalizado |
|---|---|---|---|
| [Apache-2.0na.md](Apache-2.0na.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.3 |
| [GPL-3.0na.md](GPL-3.0na.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.3 |
| [MITna.md](MITna.md) | MIT License | MIT | LicenseRef-MITNA-1.3 |
| [BSD-2-Clause-na.md](BSD-2-Clause-na.md) | BSD 2-Clause | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.3 |
| [BSD-3-Clause-na.md](BSD-3-Clause-na.md) | BSD 3-Clause | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.3 |
| [BSL-1.0na.md](BSL-1.0na.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.3 |
| [CC0-1.0na.md](CC0-1.0na.md) | Creative Commons Zero 1.0 | CC0-1.0 | LicenseRef-CC0-1.0NA-1.3 |
| [EPL-2.0na.md](EPL-2.0na.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.3 |
| [AGPL-3.0na.md](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.3 |
| [GPL-2.0na.md](GPL-2.0na.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.3 |
| [LGPL-2.1na.md](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.3 |
| [MPL-2.0na.md](MPL-2.0na.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.3 |
| [Unlicense-na.md](Unlicense-na.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.3 |

### Material heredado separado

[MITna-cs.md](MITna-cs.md) y [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) son materiales heredados NA-1.2 + CS-1.0. No forman parte de las 13 plantillas base NA-1.3 actuales. No añada el addendum heredado a una plantilla NA-1.3 actual.

---

## 4. Instalar y adoptar

Comience por la [guía de instalación y migración](INSTALLATION.md). Cubre:

- cómo elegir y descargar un archivo de licencia;
- cómo conservar el texto original y el addendum NA completo;
- cómo sustituir los marcadores de copyright;
- instalación segura sin sobrescribir silenciosamente un LICENSE existente;
- metadatos de paquetes npm, Rust, Python y Maven;
- distintivos y referencias de origen reproducibles.

Para una prueba rápida, se puede descargar un archivo raw desde la rama actual main. main es mutable y no constituye una versión fijada. La etiqueta v1.3.0 es histórica y apunta a la generación anterior NA-1.2; no la utilice como referencia fija de las plantillas NA-1.3 actuales. Para una adopción reproducible, revise el commit exacto y fije su SHA completo.

---

## 5. Validación, mantenimiento y contribución

Este repositorio incluye un script de validación y un workflow de GitHub Actions que comprueban los marcadores de licencia, la integridad del texto original y la atribución obligatoria. Para contribuir, consulte [CONTRIBUTING.md](CONTRIBUTING.md).

- Haga fork del repositorio y trabaje en su propia rama.
- Conserve literalmente el texto original, la procedencia y el identificador personalizado LicenseRef.
- Al añadir una plantilla, actualice tanto el README como el mapa del validador.
- Ejecute el script de validación antes de abrir un Pull Request.
- La rama main es la base mantenida del repositorio; los cambios directos son revisados por el autor.

El propio repositorio utiliza la licencia estándar **GPL-3.0-only**. La plantilla personalizada GPL-3.0NA es una opción de licencia independiente para una obra licenciada por separado; no es una segunda capa acumulativa aplicada a la misma copia del repositorio. Consulte [LEGAL.md](LEGAL.md).

---

## 6. Documentación e investigación

| Documento | Contenido |
|---|---|
| [INSTALLATION.md](INSTALLATION.md) | Instalación, migración, marcadores, metadatos, distintivos y fijación de versiones |
| [ADOPTION.md](ADOPTION.md) | Avisos TDM opt-out, controles autohospedados, registros de verificación opcionales y límites de las marcas de agua |
| [LEGAL.md](LEGAL.md) | Condición source-available, separación GPL-3.0 / GPL-3.0NA, alcance NA-1.3 y límites de CS-1.0 heredado |
| [UPSTREAM.en.md](UPSTREAM.en.md) | Issues y PRs upstream, comparación de forks representativos, fortalezas y carencias |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Reglas de contribución, procedencia y validación |
| [CHANGELOG.md](CHANGELOG.md) | Historial de versiones del proyecto |

---

## 7. Límites importantes

- NA-1.3 es un texto de licencia personalizado de tipo source-available, no una licencia de código abierto aprobada por OSI. No identifique una plantilla NA únicamente como MIT, GPL, Apache u otro ID SPDX original.
- Utilice una plantilla solo para obras cuyos derechos posea o esté autorizado a relicenciar. No elimine avisos de dependencias de terceros.
- El LICENSE raíz es GPL-3.0-only estándar. GPL-3.0NA es una plantilla personalizada LicenseRef separada. No describa ambas como una licencia dual acumulativa y libre de conflictos para una misma obra.
- Las 13 plantillas actuales son NA-1.3. Los materiales CS-1.0 heredados se basan en NA-1.2 y deben permanecer separados.
- Las condiciones de una licencia no impiden técnicamente el acceso, el rastreo, las descargas ni el entrenamiento. Para restricciones técnicas, utilice permisos del repositorio, autenticación y controles de acceso en el despliegue.
- La exigibilidad, la proporcionalidad y la compatibilidad pueden variar según la jurisdicción. Esto no es asesoramiento jurídico; para usos importantes, solicite la revisión de un abogado cualificado.

**Autor:** Qxw. Los derechos de autor del texto de las licencias originales permanecen en sus respectivos titulares.

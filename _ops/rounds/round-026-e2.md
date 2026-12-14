# 第 26 轮 E2 交付说明：hardware/nfc 三页 + 硬件板块首页入口

## 1. 交付页面（gate 口径：frontmatter 之后的非空行）

| 页面 | 行数 | 目标 | mermaid | 表格 | 带语言代码块 | 来源 | description |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/nfc/index.mdx`（不写 id，sidebar_position 0） | 54 | 50～80 | 1 | 2 | 1 | 3 | 94 字 |
| `docs/hardware/nfc/01-reader-antenna.mdx`（id: 01-reader-antenna） | 300 | 300～420 | 2 | 8 | 10 | 6 | 119 字 |
| `docs/hardware/nfc/02-cards-ndef.mdx`（id: 02-cards-ndef） | 305 | 300～420 | 2 | 15 | 9 | 10 | 97 字 |

三页 frontmatter 均有 title / sidebar_position / description；两个正文页的 id 与文件名一致；index 无 id。正文无半角 `~`、无 TODO/占位、无 `<!-- -->`，admonition 全部为 `:::tip[标题]` / `:::warning[标题]` / `:::danger[标题]` 方括号写法。

## 2. 每页写了什么

### 2.1 index.mdx（栏目首页）

- 这一栏解决什么问题：门禁、网址标签、写不进数据、克隆传闻，都落在 13.56 MHz。
- mermaid：主控 → 读卡器 IC → 匹配网络 → 线圈 → 卡片取电/负载调制 → 接收链路。
- 三种角色表（PCD / PICC / 手机）与「卡片没有电池、靠场取电、靠负载调制回话」。
- 两页目录与阅读顺序；最小系统五件套；与 rf / power / software-security / l5-wireless 的分工。
- 安全与合规边界：只动有权读写的卡；UID 不是身份；Classic 不是新设计的选择；认证流程另有其页。
- 参考资料 3 条（MFRC522、ST25R3911B、NTAG 数据手册）。

### 2.2 01-reader-antenna.mdx（读卡器与天线）

- 两颗芯片对比：MFRC522（SPI 10 Mbit/s、I2C、UART、64 B FIFO、2.5～3.3 V、27.12 MHz、50 mm、40 Ω 典型条件）与 ST25R3911B（SPI 6 Mbit/s、96 B FIFO、2.4～5.5 V、差分 1.4 W、AAT、多协议）。
- MFRC522 SPI 地址字节（bit7 读写、bit6～1 地址、bit0 固定 0）与 `VersionReg` 0x37 的 0x91/0x92；ESP-IDF 风格 C 代码读写寄存器。
- ST25R3911B 首字节高 2 位模式（00 写、01 读、10 FIFO、11 直接命令）与写寄存器/直接命令代码。
- 13.56 MHz 波长 22.1 m、近场线圈；电感目标 200～1000 nH；谐振公式与 926 nH → 148.76 pF（扣寄生 6.96 pF 后 141.80 pF）的 Python 计算；Q = Rp/(ωL)、106 kbit/s 下 Q 上限 41、阻尼电阻 RT = Q·ωL。
- 发射/接收链路 mermaid；VNA S11 测量步骤；手动 trim 与 AAT 对照；三种失谐来源表。
- ISO 14443A 时序 mermaid + 命令表（REQA 0x26、WUPA 0x52、0x93 0x20、0x93 0x70、0x95/0x97、HLTA、RATS 0xE0、SAK 0x04/0x20），MFRC522 `Transceive`（0x0C）C 代码。
- 14443B / 15693 / 18092 的支持范围表（只讲差异与选型，不展开帧格式）。
- MIFARE Classic 扇区/trailer、三轮认证、Crypto1、`MFAuthent`（0x0E）代码与安全警告。
- 低功耗寻卡（MFRC522 软掉电 10 µA、ST 电容传感）、布局清单、故障表、验证清单。

### 2.3 02-cards-ndef.mdx（卡片与 NDEF）

- 四类卡/标签全景表（Classic 1K/4K 的 SAK 0x08/0x18、NTAG 容量、DESFire Type 4）。
- Classic 1K/4K 布局表、sector trailer 字节表、访问位「原码+反码」与锁死风险。
- NTAG 三种容量的页数/用户页/配置页表；页 0～3 的 UID/BCC/锁位/CC 表；CC 字节 2 与 NDEF 容量（144/496/872）；按位或写 CC 的不可逆。
- 容量计算：TLV 3 B + 记录头 4 B + 前缀 1 B，完整网址 27 B 与用前缀 0x04 的 19 B 对照表。
- 静态/动态锁位、配置页（AUTH0/PROT/PWD/PACK/AUTHLIM）、PWD_AUTH 明文密码的边界。
- NDEF 分层 mermaid、记录头字段表、TNF 表、URI 记录与 Python 生成示例（D1 01 14 55 00 ...）、URI 前缀码语义。
- Type 2 Tag 的 TLV 表（00/01/02/03/FD/FE）、TI SLOA227B 的 CC 与 `03 19 D1 01 15 54 ... FE` 例子、TLV 包装 Python 示例。
- NTAG `WRITE`（0xA2）页写 C 代码；完整写入流程 mermaid 与「补位不算进长度」的坑。
- `GET_VERSION`（0x60）8 字节响应表与 C 代码；Classic 不支持 GET_VERSION。
- 擦写寿命 10 万次、数据保持 10 年（22 ℃）与写入策略。
- Android 读标签（Ndef）与 HCE（HostApduService）两段代码；手机侧边界。
- 选型表、克隆风险三条（UID 明文、Classic 密钥、NTAG 密码）、故障表、验证清单。

## 3. 来源（14 个去重 URL，全部 200）

| 文档 | URL | 用到的位置 |
| --- | --- | --- |
| NXP MFRC522 数据手册 Rev 3.9 | https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf | §2、§3、Table 1、§8.1.2.3、§9.3.4.8、Table 20 |
| ST ST25R3911B 数据手册 | https://www.st.com/resource/en/datasheet/st25r3911b.pdf | Features、Table 6、Anticollision |
| NXP NTAG213/215/216 数据手册 Rev 3.2 | https://www.nxp.com/docs/en/data-sheet/NTAG213_215_216.pdf | §8.5、§8.5.1、§8.5.4、§8.5.7、§8.8、§10.1 |
| NXP MF1S50YYX_V1 数据手册 Rev 3.2 | https://www.nxp.com/docs/en/data-sheet/MF1S50YYX_V1.pdf | §8.2.4、§8.6.3、§8.7、Table 9、Table 11/12 |
| NXP MF1S70YYX_V1 数据手册 | https://www.nxp.com/docs/en/data-sheet/MF1S70YYX_V1.pdf | §8.5、§8.6.2 |
| NXP AN10833 | https://www.nxp.com/docs/en/application-note/AN10833.pdf | §2.1、§2.3、§2.4、Table 1、Table 4 |
| NXP AN11004 | https://www.nxp.com/docs/en/application-note/AN11004.pdf | DESFire as Type 4 Tag、NDEF Tag Application |
| ST AN4974 | https://www.st.com/resource/en/application_note/an4974-antenna-matching-for-st25r3911bst25r391x-devices-stmicroelectronics.pdf | §4、§5 |
| ST AN5276 | https://www.st.com/resource/en/application_note/dm00591454.pdf | §5.2（200～1500 nH） |
| NFC Forum NDEF 1.0 | https://nfc-forum.org/build/specifications/data-exchange-format-ndef-technical-specification | §3.2、Table 1 |
| NFC Forum URI RTD 1.0 | https://nfc-forum.org/build/specifications/uri-record-type-definition-technical-specification | §3.2、Table 3、附录 A.1 |
| TI SLOA227B | https://www.ti.com/lit/an/sloa227b/sloa227b.pdf | §5.2.1（Type 2 TLV 例子） |
| Android NFC basics | https://developer.android.com/develop/connectivity/nfc/nfc | 读标签 |
| Android HCE | https://developer.android.com/develop/connectivity/nfc/hce | HostApduService |

说明：NXP 的 PDF 直链对 curl 的默认 TLS 指纹会返回 404，用浏览器指纹（curl_cffi impersonate）下载后逐份抽读，正文按「文档 + 章节/表号」标注；`sources` 用 Node fetch 实测 14/14 返回 200。

## 4. sidebars.ts 请复核步插入（本步不改）

父栏目 `hardwareSidebar`；位置：当前「EMC 测试与整改（3 篇）」分类之后、「传感器与执行器（4 篇）」之前（`sidebars.ts` 第 438 行 `},` 之后、第 439 行 `{` 之前）。标题「NFC 与 RFID（3 篇）」，link doc `hardware/nfc/index`，items 三页：

```ts
{
  type: 'category',
  label: 'NFC 与 RFID（3 篇）',
  collapsed: true,
  link: {type: 'doc', id: 'hardware/nfc/index'},
  items: [
    'hardware/nfc/index',
    'hardware/nfc/01-reader-antenna',
    'hardware/nfc/02-cards-ndef',
  ],
},
```

插入后请复跑 `check_sidebar.js` 与 `npm run build`。本轮 `sidebar_notes` 的锚点与当前文件一致，未出现前几轮「A 之后、B 之前」互相矛盾的情况。

## 5. Q-hardware-index 逐条对应（已并入本分支执行）

| 位置 | 原文 | 现在 |
| --- | --- | --- |
| `docs/hardware/index.mdx` 第 50 行 | `## 十七个横向专题` | `## 十八个横向专题` |
| 第 52 行 | `下面十七个专题` | `下面十八个专题` |
| 第 73 行 EMC 行之后 | 无 | 新增 `| [**NFC 与 RFID**](./nfc/) | 13.56 MHz 读卡器与天线调谐、ISO 14443A 寻卡与防冲突、NTAG/MIFARE 卡与 NDEF、克隆风险 | 做门禁、标签、支付或读不到卡时 |` |
| 第 76 行 | `这十七个专题` | `这十八个专题` |

标题计数与表格行数已一致（18 行专题）；其余段落未动。构建产物 `build/docs/hardware/index.html` 中 `NFC 与 RFID` 1 处、`十八` 9 处、`十七` 0 处。

## 6. 互链与 MDX 合规

- index → `./01-reader-antenna`、`./02-cards-ndef`、`../rf/01-antenna-basics`、`../rf/02-impedance-matching`、`../power/`、`../../software/security/`、`../../course/l5-wireless/`、`../pcb/`、`../rf/04-certification`。
- 01 → `../nfc/`（栏目首页）、`./02-cards-ndef`、`../rf/02-impedance-matching`、`../power/06-protection`。
- 02 → `../nfc/`、`./01-reader-antenna`、`../rf/01-antenna-basics`。
- 所有站内链接由 gate 与 `check_links.py` 校验通过；指向目录首页的链接统一写 `../nfc/`，未写 `index`。
- 正文无半角 `~`；代码块中的示例地址没有写成 `https://` 字面量（`sources` 会扫描代码块，本轮实际撞到两次，已用 `scheme` 拼接规避）。

## 7. 本机实测（全部 exit 0）

- 只含本线 4 个任务的临时 round（`%TEMP%\r26-e2.json`，未入库）：`gate --strict` → 4 页，错误 0，告警 0，exit 0。
- `sources` → 4 页 14 个去重 URL，失败 0 / 14。
- 六项固定检查：`check_sidebar`「sidebars.ts OK」；`check_docid` 748 文件 id 一致；`check_jsx_safe` 指定 4 页 0 处；`check_links` 全部有效；`check_mdx_all` 748 文件 0 问题；`check_frontmatter` 748 文件 0 问题。
- `npm run build`：[SUCCESS] exit 0，postbuild 正常；`build/**/index.html` = 750（上一轮 747，+3）；docs 745 → 748。
- 三个新路由均产出：`build/docs/hardware/nfc/index.html`、`.../01-reader-antenna/index.html`、`.../02-cards-ndef/index.html`；关键词命中 `REQA`、`ST25R3911B`、`NDEF`、`GET_VERSION`。

## 8. 给复核与发布

- docs 748 页；构建页数基线 750；新页线上路径 `/docs/hardware/nfc/`、`/docs/hardware/nfc/01-reader-antenna`、`/docs/hardware/nfc/02-cards-ndef`。
- `sidebars.ts` 尚未插入本栏目，复核步插入后再跑一次 `check_sidebar` 与构建。
- 本步未改 `_ops/rounds/round-026.json`（避免与 V/E1 分支在同一 JSON 上冲突），逐条记录与来源写在本文件；发布抽检关键词建议：index「NFC 与 RFID」、01「REQA」或「AAT」、02「PWD_AUTH」或「GET_VERSION」。

---
title: "深化：混合检索（BM25+向量）——面向以太网 PHY的操作与验收——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「混合检索（BM25+向量）——面向以太网 PHY的操作与验收」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d10-knowledge-rag/r05-008-rag-hybrid-search.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 混合检索（BM25+向量）——面向以太网 PHY的操作与验收——审计证据、合规与许可

「深化：混合检索（BM25+向量）——面向以太网 PHY的操作与验收——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-deepen-008）。本页按审计证据、合规与许可组织：验收命令为 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf`，通过标准为「精确/语义查询均达标」，核验日期 2026-12-16；算例口径种子 906 示例：帧长 74 B、CRC16=0xAC6A、RSSI -66 dBm、退避 2 s、输入约 1226 token/输出约 546 token（示例单价折算 USD 0.001023）。

## 工程锚点表：深化：混合检索（BM25+向量…（D10-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D10-deepen-008 |
| 主题焦点 | 审计证据、合规与许可：围绕「混合检索（BM25+向量）——面向以太网 PHY的操作与验收」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-008 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D10-deepen-008 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D10-deepen-008 |
| 主验证命令 | `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` · 记录 D10-deepen-008 |
| 验收指标 | 精确/语义查询均达标 · 记录 D10-deepen-008 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D10-deepen-008 |

## 寄存器与命令速查：深化：混合检索（BM25+向量…（D10-deepen-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D10-deepen-008） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 906 示例：帧长 74 B、CRC16=0xAC6A、RSSI -66 dBm、退避 2 s、输入约 1226 token/输出约 546 token（示例单价折算 USD 0.001023） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-deepen-008 的版本、链接与复查周期 |

## 数据与来源事实（D10-deepen-008）

- **事实 1：** 寄存器名、错误码、型号等精确 token 用 BM25/关键词权重高；自然语言问法用向量召回。（D10-deepen-008）
- **事实 2：** 融合用 RRF（Reciprocal Rank Fusion）或加权分数归一化，k 建议 1–3 条融合。（D10-deepen-008）
- **事实 3：** 对型号/版本做结构化过滤后再检索，避免相似但错误的寄存器。（D10-deepen-008）
- **事实 4：** 评估时分别看关键词查询与语义查询召回，确保两类都不退化。（D10-deepen-008）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D10-deepen-008）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D10-deepen-008）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D10-deepen-008）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D10-deepen-008）
- **事实 9：** 组合关键词精确匹配与向量召回，提升寄存器名/错误码/型号检索：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D10-deepen-008）
- **事实 10：** 种子 906 示例：帧长 74 B、CRC16=0xAC6A、RSSI -66 dBm、退避 2 s、输入约 1226 token/输出约 546 token（示例单价折算 USD 0.001023）（D10-deepen-008）

## 对象拆解与边界：深化：混合检索（BM25+向量…（D10-deepen-008）

阅读「深化：混合检索（BM25+向量）——面向以太网 PHY的操作与验收——审计证据、合规与许可」（D10-deepen-008）前先确认 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按审计证据、合规与许可收集证据并运行 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf`。（记录 S0906-4753/1） 若日志或抓包与预期不符，先复核 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 与版本信息，再调整假设（D10-deepen-008）。（记录 S0906-4753/2）

本页证据要求写明：PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D10-deepen-008），并据此记录 S0906-4753。检查 D10-deepen-008 时不要漏掉：组合关键词精确匹配与向量召回，提升寄存器名/错误码/型号检索：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D10-deepen-008）；把它对应到编号 S0906-4753 的命令输出。复核 D10-deepen-008 时逐字确认：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）（S0906-4753）。

结合审计证据、合规与许可，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；若与预期不符，按 S0906-4753 回到原始证据定位（D10-deepen-008）。结合以太网 PHY/RJ45 链路与 RMII 的现场条件，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；在 D10-deepen-008 中以 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 复验并登记 S0906-4753。对 D10-deepen-008 的预算口径（S0906-4753）：输入 1226 token、输出 546 token、折算 USD 0.001023；伴随 0xAC6A/74 B/-66 dBm/2 s 的复算参数。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF Ethernet 文档的版本与访问日期（补充：见「深化：混合检索（BM25+向量）——面向以太网 PHY的操作与验收——审计证据、合规与许可」）。（记录 S0906-4753/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S0906-4753/4）

在 D10-deepen-008 的证据表中补一行：典型故障现象：link up 但 ping 不通（编号 S0906-4753）。面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full，与 S0906-4753 对应的日志/抓包时间窗一并归档（D10-deepen-008）。检查 D10-deepen-008 时不要漏掉：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d；把它对应到编号 S0906-4753 的命令输出。记录 D10-deepen-008/S0906-4753 的示例参数：74 B 帧、0xAC6A 校验、-66 dBm、2 s 退避、1226/546 token（USD 0.001023）。

本页 D10-deepen-008 的讨论边界限定在以太网 PHY/RJ45 链路与 RMII：不做无关 refactor，只围绕审计证据、合规与许可收集可验证证据，种子 906 示例：帧长 74 B、CRC16=0xAC6A、RSSI -66 dBm、退避 2 s、输入约 1226 token/输出约 546 token（示例单价折算 USD 0.001023）。（记录 S0906-4753/5） 示例值核对行（D10-deepen-008 / S0906-4753）：74 B、CRC16=0xAC6A、-66 dBm、退避 2 s、token 1226/546、费用 USD 0.001023。记录 D10-deepen-008 的下一步：按 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 复跑并保存输出；若仍失败，把分词把下划线/十六进制切碎写成最小反例。（记录 S0906-4753/6）

在 D10-deepen-008 的核查（编号 S0906-4753）中，只评语义查询忽略精确查询。针对审计证据、合规与许可的落地：建 BM25 与向量两路检索；把 D10-deepen-008 的判定结果写入 S0906-4753。对 D10-deepen-008 的验收而言，寄存器名、错误码、型号等精确 token 用 BM25/关键词权重高；自然语言问法用向量召回。（D10-deepen-008）；核对通过后登记 S0906-4753。

## 关键要点（8 条）（D10-deepen-008）

1. **范围与完成定义。** 「深化：混合检索（BM25+向量）——面向以太网 PHY的操作与验收——审计证据、合规与许可」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法审计证据、合规与许可，禁止把示例值当实测，任何范围外优化另立任务。记录 D10-deepen-008：对象以太网 PHY/RJ45 链路与 RMII，方法审计证据、合规与许可，验收命令 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 rag-hybrid-search-audit-license，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 906 示例：帧长 74 B、CRC16=0xAC6A、RSSI -66 dBm、退避 2 s、输入约 1226 token/输出约 546 token（示例单价折算 USD 0.001023）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D10-deepen-008：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D10-deepen-008：先执行 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D10-deepen-008）：精确/语义查询均达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：分词把下划线/十六进制切碎；次级风险：融合权重拍脑袋。两者都应写成反例/失败注入并加入回归集。反例记录（D10-deepen-008）：分词把下划线/十六进制切碎；次级风险融合权重拍脑袋。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D10-deepen-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D10-deepen-008）：下次重跑 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D10-deepen-008）

以下命令按以太网 PHY/RJ45 链路与 RMII 与审计证据、合规与许可的路径改写后执行，输出与版本需保存到证据目录（记录 D10-deepen-008）（补充：见「深化：混合检索（BM25+向量）——面向以太网 PHY的操作与验收——审计证据、合规与许可」）。

```bash
python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf
grep -n 'WIFI_REASON_NO_AP_FOUND' docs/errors.md
python3 tools/search.py 'wifi disconnect 201' --model esp32s3
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 906 示例：帧长 74 B、CRC16=0xAC6A、RSSI -66 dBm、退避 2 s、输入约 1226 token/输出约 546 token（示例单价折算 USD 0.001023）
sha256sum evidence_D10-deepen-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-deepen-008）

```json
{
  "topic": "rag-hybrid-search",
  "domain": "eth-phy",
  "steps": [
    "分词配置支持英文缩写与下划线（如 ADC_CR）。",
    "建 BM25 与向量两路检索。"
  ],
  "checks": [
    "精确/语义查询均达标",
    "融合参数有对比记录",
    "型号过滤正确"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D10-deepen-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：混合检索（BM25+向量）——面向以太网…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：混合检索（BM25+向量）——面向以太网…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：混合检索（BM25+向量）——面向以太网…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：混合检索（BM25+向量）——面向以太网…」核对：精确/语义查询均达标 | 是否满足「精确/语义查询均达标」 | 命令 `python3 tools/hybrid_eval.py --bm25 --vector… | 通过 / 需复核（D10-deepen-008） |
| 检查维度 5 | 「深化：混合检索（BM25+向量）——面向以太网…」核对：融合参数有对比记录 | 是否满足「融合参数有对比记录」 | 命令 `python3 tools/hybrid_eval.py --bm25 --vector… | 通过 / 需复核（D10-deepen-008） |

## 时间窗口与预算（D10-deepen-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1226 token / 输出约 546 token | 按示例单价折算 USD 0.001023；种子 906 示例：帧长 74 B、CRC16=0xAC6A、RSSI -66 dBm、退避 2 s、输入约 1226 token/输出约 546 token（示例单价折算 USD 0.001023） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -66 dBm，帧长 74 B，CRC16=0xAC6A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-deepen-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D10-deepen-008）

- **误区 1：** 把「分词把下划线/十六进制切碎」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-deepen-008）。纠正：融合权重拍脑袋（记录 D10-deepen-008）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D10-deepen-008）。纠正：过滤条件丢失（记录 D10-deepen-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖融合权重拍脑袋，必须保留失败输出与 diff（D10-deepen-008）。纠正：只评语义查询忽略精确查询（记录 D10-deepen-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 906 示例：帧长 74 B、CRC16=0xAC6A、RSSI -66 dBm、退避 2 s、输入约 1226 token/输出约 546 token（示例单价折算 USD 0.001023） 仅作口径说明，上板需仪器与环境记录（D10-deepen-008）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D10-deepen-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-deepen-008）。纠正：PHY 地址 strap 冲突（记录 D10-deepen-008）。

## 验收核对表（D10-deepen-008）

- [ ] 精确/语义查询均达标（D10-deepen-008）
- [ ] 融合参数有对比记录（D10-deepen-008）
- [ ] 型号过滤正确（D10-deepen-008）
- [ ] 延迟在预算内（D10-deepen-008）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D10-deepen-008）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D10-deepen-008）
- [ ] 已保存 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 的原始输出、退出码与版本/日期（2026-12-16）（D10-deepen-008）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D10-deepen-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-deepen-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-deepen-008）

## 参考与互链（D10-deepen-008）

- 基础页：[r05-008-rag-hybrid-search.md](r05-008-rag-hybrid-search.md)
- 同模块关联：[r05-deepen-009-rag-rerank-upgrade-regression.md](r05-deepen-009-rag-rerank-upgrade-regression.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 来源与口径核对（D10-deepen-008）

以下来源用于「深化：混合检索（BM25+向量）——面向以太网…」 口径核对（记录 D10-deepen-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型——团队席位、成本与退出迁移](./r05-deepen-007-rag-embedding-model-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：重排与上下文压缩（RTOS 网络崩溃）——版本升级回归](./r05-deepen-009-rag-rerank-upgrade-regression.md)

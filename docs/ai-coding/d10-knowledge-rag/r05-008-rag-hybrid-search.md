---
title: "混合检索（BM25+向量）——面向以太网 PHY的操作与验收"
description: "组合关键词精确匹配与向量召回，提升寄存器名/错误码/型号检索；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 混合检索（BM25+向量）——面向以太网 PHY的操作与验收

「混合检索（BM25+向量）——面向以太网 PHY的操作与验收」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-new-008）。本页按混合检索（BM25+向量） 组织：验收命令为 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf`，通过标准为「精确/语义查询均达标」，核验日期 2026-12-16；算例口径种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004）。

## 场景锚点与输入事实：混合检索（BM25+向量）——面向以太网…（D10-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D10-new-008 |
| 主题焦点 | 组合关键词精确匹配与向量召回，提升寄存器名/错误码/型号检索；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) /… · 记录 D10-new-008 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D10-new-008 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D10-new-008 |
| 主验证命令 | `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` · 记录 D10-new-008 |
| 验收指标 | 精确/语义查询均达标 · 记录 D10-new-008 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D10-new-008 |

## 参数、时序与日志速查：混合检索（BM25+向量）——面向以太网…（D10-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D10-new-008） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-new-008 的版本、链接与复查周期 |

## 10 条具体事实（D10-new-008）

- **事实 1：** 寄存器名、错误码、型号等精确 token 用 BM25/关键词权重高；自然语言问法用向量召回。（D10-new-008）
- **事实 2：** 融合用 RRF（Reciprocal Rank Fusion）或加权分数归一化，k 建议 1–3 条融合。（D10-new-008）
- **事实 3：** 对型号/版本做结构化过滤后再检索，避免相似但错误的寄存器。（D10-new-008）
- **事实 4：** 评估时分别看关键词查询与语义查询召回，确保两类都不退化。（D10-new-008）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D10-new-008）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D10-new-008）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D10-new-008）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D10-new-008）
- **事实 9：** 组合关键词精确匹配与向量召回，提升寄存器名/错误码/型号检索：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D10-new-008）
- **事实 10：** 种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004）（D10-new-008）

## 工程边界与上下文：混合检索（BM25+向量）——面向以太网…（D10-new-008）

把「混合检索（BM25+向量）——面向以太网 PHY的操作与验收」当作一次可复跑的小工程（D10-new-008）：对象以太网 PHY/RJ45 链路与 RMII，关键约束 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，并用混合检索（BM25+向量） 固定变量。（记录 S0893-7614/1） 每条结论都对应 ESP-IDF Ethernet 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D10-new-008）。（记录 S0893-7614/2）

对 D10-new-008 的验收而言，日志样例：E (3400) eth: phy read timeout addr=0；核对通过后登记 S0893-7614。复核清单第 D10-new-008 项：分词把下划线/十六进制切碎（编号 S0893-7614）。本页证据要求写明：分词配置支持英文缩写与下划线（如 ADC_CR），并据此记录 S0893-7614。

从以太网 PHY/RJ45 链路与 RMII 的观测点出发，建 BM25 与向量两路检索；D10-new-008 的复跑结果记入 S0893-7614。把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：寄存器名、错误码、型号等精确 token 用 BM25/关键词权重高；自然语言问法用向量召回。（D10-new-008），最终以 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 输出复核（D10-new-008 / S0893-7614）。本页 S0893-7614 复算样例：0x7E6D（CRC16）、61 B 载荷、-53 dBm、8 s、1213/533 token、USD 0.001004，记录于 D10-new-008。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「混合检索（BM25+向量）——面向以太网 PHY的操作与验收」）。（记录 S0893-7614/3） 最终交付包含：证据包、命令记录、种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004） 的预算说明、风险清单与验收签字。（记录 S0893-7614/4）

具体到 D10-new-008：对型号/版本做结构化过滤后再检索，避免相似但错误的寄存器。（D10-new-008）。执行混合检索（BM25+向量） 时注意：RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D10-new-008）；最终由 D10-new-008 的清单核验（S0893-7614）。围绕 D10-new-008，PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D10-new-008）；该条对应记录编号 S0893-7614。记录 D10-new-008/S0893-7614 的示例参数：61 B 帧、0x7E6D 校验、-53 dBm、8 s 退避、1213/533 token（USD 0.001004）。

「混合检索（BM25+向量）——面向以太网 PHY的操作与验收」是 D10-new-008 的核心记录：对象以太网 PHY/RJ45 链路与 RMII，方法混合检索（BM25+向量），所有数值均标注来源/测试条件，种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004）。（记录 S0893-7614/5） 编号 S0893-7614（D10-new-008）的算例条件：CRC16=0x7E6D，帧长 61 B，信号 -53 dBm，重试退避 8 s，预算 1213+533 token（USD 0.001004）。最终交付包含：证据包、命令记录、种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004） 的预算说明、风险清单与验收签字。（记录 S0893-7614/6）

将组合关键词精确匹配与向量召回，提升寄存器名/错误码/型号检索：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D10-new-008） 列为 D10-new-008 的必填证据（编号 S0893-7614）。从以太网 PHY/RJ45 链路与 RMII 的观测点出发，10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）；D10-new-008 的复跑结果记入 S0893-7614。现场记录要点：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms；填写时附上 D10-new-008 与编号 S0893-7614。

## 操作要点（8 条）（D10-new-008）

1. **范围与完成定义。** 处理「混合检索（BM25+向量）——面向以太网 PHY的操作与验收」时先固定完成定义：以 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 复跑并满足「精确/语义查询均达标」，改动范围限定在以太网 PHY/RJ45 链路与 RMII，不顺手修改无关模块。记录 D10-new-008：对象以太网 PHY/RJ45 链路与 RMII，方法混合检索（BM25+向量），验收命令 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf`。
2. **输入证据与上下文。** 把 ESP-IDF Ethernet 文档的适用版本、章节与本地 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 rag-hybrid-search，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004） 仅用于说明计算口径。核验口径 D10-new-008：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D10-new-008：先执行 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖精确/语义查询均达标与异常路径；保留 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D10-new-008）：精确/语义查询均达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：分词把下划线/十六进制切碎；次级风险：融合权重拍脑袋。两者都应写成反例/失败注入并加入回归集。反例记录（D10-new-008）：分词把下划线/十六进制切碎；次级风险融合权重拍脑袋。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004） 记录。边界记录（D10-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D10-new-008）：下次重跑 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D10-new-008）

以下命令按以太网 PHY/RJ45 链路与 RMII 与混合检索（BM25+向量） 的路径改写后执行，输出与版本需保存到证据目录（记录 D10-new-008）。

```bash
python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf
grep -n 'WIFI_REASON_NO_AP_FOUND' docs/errors.md
python3 tools/search.py 'wifi disconnect 201' --model esp32s3
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004）
sha256sum evidence_D10-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-new-008）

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

## 风险与证据矩阵（D10-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「混合检索（BM25+向量）——面向以太网…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「混合检索（BM25+向量）——面向以太网…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「混合检索（BM25+向量）——面向以太网…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「混合检索（BM25+向量）——面向以太网…」核对：精确/语义查询均达标 | 是否满足「精确/语义查询均达标」 | 命令 `python3 tools/hybrid_eval.py --bm25 --vector… | 通过 / 需复核（D10-new-008） |
| 检查维度 5 | 「混合检索（BM25+向量）——面向以太网…」核对：融合参数有对比记录 | 是否满足「融合参数有对比记录」 | 命令 `python3 tools/hybrid_eval.py --bm25 --vector… | 通过 / 需复核（D10-new-008） |

## 成本与时间口径（D10-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1213 token / 输出约 533 token | 按示例单价折算 USD 0.001004；种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 61 B，CRC16=0x7E6D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D10-new-008）

- **误区 1：** 把「分词把下划线/十六进制切碎」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-new-008）。纠正：融合权重拍脑袋（记录 D10-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D10-new-008）。纠正：过滤条件丢失（记录 D10-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖融合权重拍脑袋，必须保留失败输出与 diff（D10-new-008）。纠正：只评语义查询忽略精确查询（记录 D10-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 893 示例：帧长 61 B、CRC16=0x7E6D、RSSI -53 dBm、退避 8 s、输入约 1213 token/输出约 533 token（示例单价折算 USD 0.001004） 仅作口径说明，上板需仪器与环境记录（D10-new-008）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D10-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-new-008）。纠正：PHY 地址 strap 冲突（记录 D10-new-008）。

## 验收检查清单（D10-new-008）

- [ ] 精确/语义查询均达标（D10-new-008）
- [ ] 融合参数有对比记录（D10-new-008）
- [ ] 型号过滤正确（D10-new-008）
- [ ] 延迟在预算内（D10-new-008）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D10-new-008）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D10-new-008）
- [ ] 已保存 `python3 tools/hybrid_eval.py --bm25 --vector --fusion rrf` 的原始输出、退出码与版本/日期（2026-12-16）（D10-new-008）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D10-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-new-008）

## 关联页面（D10-new-008）

- 配套深化页：[r05-deepen-008-rag-hybrid-search-audit-license.md](r05-deepen-008-rag-hybrid-search-audit-license.md)
- 同模块关联：[r05-012-rag-eval-set.md](r05-012-rag-eval-set.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 引用来源与核验（D10-new-008）

以下来源用于「混合检索（BM25+向量）——面向以太网 PHY的操作与验收」 口径核对（记录 D10-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型](./r05-007-rag-embedding-model.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：重排与上下文压缩（RTOS 网络崩溃）](./r05-009-rag-rerank.md)

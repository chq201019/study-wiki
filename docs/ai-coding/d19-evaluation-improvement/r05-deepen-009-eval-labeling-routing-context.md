---
title: "深化：专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「 专题：标注规范与一致性（以太网 PHY）」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r05-009-eval-labeling.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志

「深化：专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-009）。本页按模型路由、上下文窗口与长日志组织：验收命令为 `python3 tools/label_agreement.py --a labels_a.jsonl --b labels…`，通过标准为「标注手册完整」，核验日期 2026-12-16；算例口径种子 111 示例：帧长 119 B、CRC16=0xC3BF、RSSI -41 dBm、退避 2 s、输入约 431 token/输出约 231 token（示例单价折算 USD 0.000407）。

## 工程锚点表：深化：专题：标注规范与一致性…（D19-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D19-deepen-009 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「 专题：标注规范与一致性（以太网 PHY）」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-009 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D19-deepen-009 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D19-deepen-009 |
| 主验证命令 | `python3 tools/label_agreement.py --a labels_a.jsonl --b labels…` · 记录 D19-deepen-009 |
| 验收指标 | 标注手册完整 · 记录 D19-deepen-009 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D19-deepen-009 |

## 故障现象与参数对照：深化：专题：标注规范与一致性（以太网…（D19-deepen-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D19-deepen-009） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 111 示例：帧长 119 B、CRC16=0xC3BF、RSSI -41 dBm、退避 2 s、输入约 431 token/输出约 231 token（示例单价折算 USD 0.000407） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-009 的版本、链接与复查周期 |

## 数据与来源事实（D19-deepen-009）

- **事实 1：** 标注手册给每类标签定义、正反例与边界（如根因 vs 触发条件）。（D19-deepen-009）
- **事实 2：** 双人独立标注 ≥20% 样本计算 Cohen's kappa/一致率，低于阈值重训。（D19-deepen-009）
- **事实 3：** 争议样本由第三人裁决并更新手册。（D19-deepen-009）
- **事实 4：** 标注版本化，样本与标签变更留痕。（D19-deepen-009）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D19-deepen-009）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D19-deepen-009）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D19-deepen-009）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D19-deepen-009）
- **事实 9：** 为故障根因/严重度/修复正确性制定标注规范并测一致性：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D19-deepen-009）
- **事实 10：** 种子 111 示例：帧长 119 B、CRC16=0xC3BF、RSSI -41 dBm、退避 2 s、输入约 431 token/输出约 231 token（示例单价折算 USD 0.000407）（D19-deepen-009）

## 场景拆解与适用边界：深化：专题：标注规范与一致性…（D19-deepen-009）

「深化：专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志」（D19-deepen-009）不假设读者记住手册细节，先把以太网 PHY/RJ45 链路与 RMII 的寄存器/协议字段与模型路由、上下文窗口与长日志的观测点放到同一证据目录。（记录 S0111-9349/1） 风险前置检查：标签定义模糊导致不一致；同时避免单人标注无校验。两项都要写成失败注入或回归用例（补充：见「深化：专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志」）。（记录 S0111-9349/2）

检查 D19-deepen-009 时不要漏掉：PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D19-deepen-009）；把它对应到编号 S0111-9349 的命令输出。现场核对项（D19-deepen-009）：为故障根因/严重度/修复正确性制定标注规范并测一致性：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D19-deepen-009），同时保留 S0111-9349 的原始输出。具体到 D19-deepen-009：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）。

结合以太网 PHY/RJ45 链路与 RMII 的现场条件，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；在 D19-deepen-009 中以 `python3 tools/label_agreement.py --a labels_a.jsonl --b labels…` 复验并登记 S0111-9349。结合模型路由、上下文窗口与长日志，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；若与预期不符，按 S0111-9349 回到原始证据定位（D19-deepen-009）。对 D19-deepen-009 的预算口径（S0111-9349）：输入 431 token、输出 231 token、折算 USD 0.000407；伴随 0xC3BF/119 B/-41 dBm/2 s 的复算参数。

每条结论都对应 ESP-IDF Ethernet 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D19-deepen-009）（补充：见「深化：专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志」）。（记录 S0111-9349/3） 本页 D19-deepen-009 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S0111-9349/4）

复核 D19-deepen-009 时逐字确认：典型故障现象：link up 但 ping 不通（S0111-9349）。结合模型路由、上下文窗口与长日志，日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full；若与预期不符，按 S0111-9349 回到原始证据定位（D19-deepen-009）。现场核对项（D19-deepen-009）：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d，同时保留 S0111-9349 的原始输出。本页 S0111-9349 复算样例：0xC3BF（CRC16）、119 B 载荷、-41 dBm、2 s、431/231 token、USD 0.000407，记录于 D19-deepen-009。

面向以太网 PHY/RJ45 链路与 RMII 的「深化：专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志」（D19-deepen-009）：先列模型路由、上下文窗口与长日志的输入/输出与判定阈值，再运行 `python3 tools/label_agreement.py --a labels_a.jsonl --b labels…` 对照结果。（记录 S0111-9349/5） 编号 S0111-9349（D19-deepen-009）的算例条件：CRC16=0xC3BF，帧长 119 B，信号 -41 dBm，重试退避 2 s，预算 431+231 token（USD 0.000407）。本页算例/预算口径：种子 111 示例：帧长 119 B、CRC16=0xC3BF、RSSI -41 dBm、退避 2 s、输入约 431 token/输出约 231 token（示例单价折算 USD 0.000407）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S0111-9349/6）

将标注手册给每类标签定义、正反例与边界（如根因 vs 触发条件）。（D19-deepen-009） 列为 D19-deepen-009 的必填证据（编号 S0111-9349）。在以太网 PHY/RJ45 链路与 RMII 任务里，争议样本由第三人裁决并更新手册。（D19-deepen-009），随后用 D19-deepen-009/S0111-9349 的记录对照预期。对 D19-deepen-009 而言，RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D19-deepen-009），这是后续判定与回归的依据（S0111-9349）。

## 落地步骤要点（8 条）（D19-deepen-009）

1. **范围与完成定义。** 「深化：专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法模型路由、上下文窗口与长日志，禁止把示例值当实测，任何范围外优化另立任务。记录 D19-deepen-009：对象以太网 PHY/RJ45 链路与 RMII，方法模型路由、上下文窗口与长日志，验收命令 `python3 tools/label_agreement.py --a labels_a.jsonl --b labels…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 eval-labeling-routing-context，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 111 示例：帧长 119 B、CRC16=0xC3BF、RSSI -41 dBm、退避 2 s、输入约 431 token/输出约 231 token（示例单价折算 USD 0.000407）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 111 示例：帧长 119 B、CRC16=0xC3BF、RSSI -41 dBm、退避 2 s、输入约 431 token/输出约 231 token（示例单价折算 USD 0.000407） 仅用于说明计算口径。核验口径 D19-deepen-009：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D19-deepen-009：先执行 `python3 tools/label_agreement.py --a labels_a.jsonl --b labels…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D19-deepen-009）：标注手册完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D19-deepen-009）：标签定义模糊导致不一致；次级风险单人标注无校验。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D19-deepen-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D19-deepen-009）：下次重跑 `python3 tools/label_agreement.py --a labels_a.jsonl --b labels…`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D19-deepen-009）

以下命令按以太网 PHY/RJ45 链路与 RMII 与模型路由、上下文窗口与长日志的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-009）（补充：见「深化：专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志」）。

```bash
python3 tools/label_agreement.py --a labels_a.jsonl --b labels_b.jsonl
python3 tools/label_schema_check.py labels.jsonl
grep -c '根因\|触发' labels.jsonl
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 111 示例：帧长 119 B、CRC16=0xC3BF、RSSI -41 dBm、退避 2 s、输入约 431 token/输出约 231 token（示例单价折算 USD 0.000407）
sha256sum evidence_D19-deepen-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-009）

```json
{
  "topic": "eval-labeling",
  "domain": "eth-phy",
  "steps": [
    "编写标注手册与示例。",
    "双标 20% 样本并计算一致性。"
  ],
  "checks": [
    "标注手册完整",
    "一致率达到阈值",
    "争议有裁决/修订"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D19-deepen-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：标注规范与一致性（以太网 PHY…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：专题：标注规范与一致性（以太网 PHY…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：专题：标注规范与一致性（以太网 PHY…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：专题：标注规范与一致性（以太网 PHY…」核对：标注手册完整 | 是否满足「标注手册完整」 | 命令 `python3 tools/label_agreement.py --a… | 通过 / 需复核（D19-deepen-009） |
| 检查维度 5 | 「深化：专题：标注规范与一致性（以太网 PHY…」核对：一致率达到阈值 | 是否满足「一致率达到阈值」 | 命令 `python3 tools/label_agreement.py --a… | 通过 / 需复核（D19-deepen-009） |

## 时间窗口与预算（D19-deepen-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 431 token / 输出约 231 token | 按示例单价折算 USD 0.000407；种子 111 示例：帧长 119 B、CRC16=0xC3BF、RSSI -41 dBm、退避 2 s、输入约 431 token/输出约 231 token（示例单价折算 USD 0.000407） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 119 B，CRC16=0xC3BF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D19-deepen-009）

- **误区 1：** 把「标签定义模糊导致不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-009）。纠正：单人标注无校验（记录 D19-deepen-009）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D19-deepen-009）。纠正：争议无裁决记录（记录 D19-deepen-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖单人标注无校验，必须保留失败输出与 diff（D19-deepen-009）。纠正：标签变更未版本化（记录 D19-deepen-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 111 示例：帧长 119 B、CRC16=0xC3BF、RSSI -41 dBm、退避 2 s、输入约 431 token/输出约 231 token（示例单价折算 USD 0.000407） 仅作口径说明，上板需仪器与环境记录（D19-deepen-009）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D19-deepen-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-009）。纠正：PHY 地址 strap 冲突（记录 D19-deepen-009）。

## 放行检查（D19-deepen-009）

- [ ] 标注手册完整（D19-deepen-009）
- [ ] 一致率达到阈值（D19-deepen-009）
- [ ] 争议有裁决/修订（D19-deepen-009）
- [ ] 标签版本可追溯（D19-deepen-009）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D19-deepen-009）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D19-deepen-009）
- [ ] 已保存 `python3 tools/label_agreement.py --a labels_a.jsonl --b labels…` 的原始输出、退出码与版本/日期（2026-12-16…（D19-deepen-009）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D19-deepen-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-009）

## 相关条目（D19-deepen-009）

- 基础页：[r05-009-eval-labeling.md](r05-009-eval-labeling.md)
- 同模块关联：[r05-deepen-007-eval-quality-metrics-capture-perm.md](r05-deepen-007-eval-quality-metrics-capture-perm.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与访问日期（D19-deepen-009）

以下来源用于「深化：专题：标注规范与一致性（以太网 PHY…」 口径核对（记录 D19-deepen-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）

---

**上一篇**：[成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发](./r05-deepen-008-eval-cost-latency-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RTOS 网络崩溃项目持续改进闭环指南——团队席位、成本与退出迁移](./r05-deepen-010-eval-continuous-improve-team-seat.md)

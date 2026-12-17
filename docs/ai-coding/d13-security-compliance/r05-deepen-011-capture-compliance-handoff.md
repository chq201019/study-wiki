---
title: "深化：抓包合规与告知：以太网 PHY R05 实战——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「抓包合规与告知：以太网 PHY R05 实战」补充 以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r05", "安全、隐私与合规许可", "深化", "r05-独立深化", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d13-security-compliance/r05-011-capture-compliance.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：抓包合规与告知：以太网 PHY R05 实战——团队交接与知识沉淀

「深化：抓包合规与告知：以太网 PHY R05 实战——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-deepen-011）。 本页按 团队交接与知识沉淀 组织：验收命令为 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…`，通过标准为「授权/范围/时间记录」，核验日期 2026-12-16；算例口径 种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708）。

## 事实与参数锚点：深化：抓包合规与告知：以太网 PHY…（D13-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D13-deepen-011 |
| 主题焦点 | 团队交接与知识沉淀：围绕「抓包合规与告知：以太网 PHY R05 实战」补充 以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-011 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D13-deepen-011 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D13-deepen-011 |
| 主验证命令 | `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…` · 记录 D13-deepen-011 |
| 验收指标 | 授权/范围/时间记录 · 记录 D13-deepen-011 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D13-deepen-011 |

## 协议参数与错误码速查：深化：抓包合规与告知：以太网 PHY R05…（D13-deepen-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象 以太网 PHY（D13-deepen-011） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-deepen-011 的版本、链接与复查周期 |

## 事实与参数记录（D13-deepen-011）

- **事实 1：** 只抓取自有设备/授权测试网络的流量，避免捕获无关用户数据。（D13-deepen-011）
- **事实 2：** 抓包前记录授权范围、目的与时间窗，只取必要接口与过滤条件。（D13-deepen-011）
- **事实 3：** 对外共享前脱敏，保存期限最小化，禁止用于未授权分析。（D13-deepen-011）
- **事实 4：** BLE/Wi-Fi 空口监听可能涉及监听法规，遵守当地法律与组织政策。（D13-deepen-011）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D13-deepen-011）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D13-deepen-011）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D13-deepen-011）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D13-deepen-011）
- **事实 9：** 抓包/空口监听的数据最小化、授权、脱敏与法律合规边界：本页采用 以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D13-deepen-011）
- **事实 10：** 种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708）（D13-deepen-011）

## 场景拆解与适用边界：深化：抓包合规与告知：以太网 PHY…（D13-deepen-011）

页面 D13-deepen-011 以 以太网 PHY/RJ45 链路与 RMII 为中心，不做范围外改动；主线 团队交接与知识沉淀，种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708）。（记录 S4224-2069/1） 执行顺序采用单变量：先记录基线 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S4224-2069/2）

把以下内容写入 D13-deepen-011 的复现记录：只抓取自有设备/授权测试网络的流量，避免捕获无关用户数据。（D13-deepen-011）（S4224-2069）。 复核清单第 D13-deepen-011 项：对外共享前脱敏，保存期限最小化，禁止用于未授权分析。（D13-deepen-011）（编号 S4224-2069）。 本页证据要求写明：RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口（补充：见「深化：抓包合规与告知：以太网 PHY R05 实战——团队交接与知识沉淀」）。（D13-deepen-011），并据此记录 S4224-2069。

执行 团队交接与知识沉淀 时注意：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D13-deepen-011）；最终由 D13-deepen-011 的清单核验（S4224-2069）。 结合 以太网 PHY/RJ45 链路与 RMII 的现场条件，以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节（补充：见「深化：抓包合规与告知：以太网 PHY R05 实战——团队交接与知识沉淀」）。（D13-deepen-011）；在 D13-deepen-011 中以 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…` 复验并登记 S4224-2069。 记录 D13-deepen-011/S4224-2069 的示例参数：32 B 帧、0xE880 校验、-84 dBm、16 s 退避、344/504 token（USD 0.000708）。

风险前置检查：无授权捕获整网流量；同时避免 抓包含第三方个人信息。两项都要写成失败注入或回归用例（补充：见「深化：抓包合规与告知：以太网 PHY R05 实战——团队交接与知识沉淀」）。（记录 S4224-2069/3） 最终交付包含：证据包、命令记录、种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708） 的预算说明、风险清单与验收签字。（记录 S4224-2069/4）

具体到 D13-deepen-011：种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708）（D13-deepen-011）。 面向 以太网 PHY/RJ45 链路与 RMII，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；若偏差超阈值，按 D13-deepen-011 的步骤回退（S4224-2069）。 在 D13-deepen-011 的证据表中补一行：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3（编号 S4224-2069）。 对 D13-deepen-011 的预算口径（S4224-2069）：输入 344 token、输出 504 token、折算 USD 0.000708；伴随 0xE880/32 B/-84 dBm/16 s 的复算参数。

D13-deepen-011 记录的对象为 以太网 PHY/RJ45 链路与 RMII，主验证命令 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…`；本文用 团队交接与知识沉淀 组织事实、操作与反例，种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708）。（记录 S4224-2069/5） 编号 S4224-2069（D13-deepen-011）的算例条件：CRC16=0xE880，帧长 32 B，信号 -84 dBm，重试退避 16 s，预算 344+504 token（USD 0.000708）。 本页算例/预算口径：种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S4224-2069/6）

现场记录要点：典型故障现象：link up 但 ping 不通；填写时附上 D13-deepen-011 与编号 S4224-2069。 从风险控制角度，日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full；在 D13-deepen-011 中把它写成失败注入或回归用例（S4224-2069）。 工作底稿里应保留这一条：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d（D13-deepen-011 / S4224-2069）（补充：见「深化：抓包合规与告知：以太网 PHY R05 实战——团队交接与知识沉淀」）。

## 落地步骤要点（8 条）（D13-deepen-011）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…` 的退出码/摘要，再决定是否修改配置或代码。 记录 D13-deepen-011：对象 以太网 PHY/RJ45 链路与 RMII，方法 团队交接与知识沉淀，验收命令 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…`。
2. **输入证据与上下文。** 把 ESP-IDF Ethernet 文档 的适用版本、章节与本地 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 capture-compliance-handoff，来源锚点 ESP-IDF Ethernet 文档，算例/预算 种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D13-deepen-011：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D13-deepen-011：先执行 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D13-deepen-011）：授权/范围/时间记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D13-deepen-011）：无授权捕获整网流量；次级风险 抓包含第三方个人信息。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D13-deepen-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D13-deepen-011）：下次重跑 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D13-deepen-011）

以下命令按 以太网 PHY/RJ45 链路与 RMII 与 团队交接与知识沉淀 的路径改写后执行，输出与版本需保存到证据目录（记录 D13-deepen-011）（补充：见「深化：抓包合规与告知：以太网 PHY R05 实战——团队交接与知识沉淀」）。

```bash
tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8883'
capinfos cap.pcap | head -20
python3 tools/pcap_redact.py --check cap.pcap
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708）
sha256sum evidence_D13-deepen-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-deepen-011）

```json
{
  "topic": "capture-compliance",
  "domain": "eth-phy",
  "steps": [
    "填写抓包申请/授权与范围。",
    "使用最小过滤与时长。"
  ],
  "checks": [
    "授权/范围/时间记录",
    "最小过滤与时长",
    "脱敏与期限"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D13-deepen-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：抓包合规与告知：以太网 PHY R05…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：抓包合规与告知：以太网 PHY R05…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：抓包合规与告知：以太网 PHY R05…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：抓包合规与告知：以太网 PHY R05…」核对：授权/范围/时间记录 | 是否满足「授权/范围/时间记录」 | 命令 `tcpdump -i eth0 -c 500 -w cap.pcap 'host… | 通过 / 需复核（D13-deepen-011） |
| 检查维度 5 | 「深化：抓包合规与告知：以太网 PHY R05…」核对：最小过滤与时长 | 是否满足「最小过滤与时长」 | 命令 `tcpdump -i eth0 -c 500 -w cap.pcap 'host… | 通过 / 需复核（D13-deepen-011） |

## 资源与成本口径（D13-deepen-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 344 token / 输出约 504 token | 按示例单价折算 USD 0.000708；种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -84 dBm，帧长 32 B，CRC16=0xE880 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-deepen-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D13-deepen-011）

- **误区 1：** 把「无授权捕获整网流量」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-deepen-011）。 纠正：抓包含第三方个人信息（记录 D13-deepen-011）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档 的适用版本/章节需与 以太网 PHY/RJ45 链路与 RMII 匹配（D13-deepen-011）。 纠正：长期保存未删除（记录 D13-deepen-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 抓包含第三方个人信息，必须保留失败输出与 diff（D13-deepen-011）。 纠正：公开分享含凭据 pcap（记录 D13-deepen-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4224 示例：帧长 32 B、CRC16=0xE880、RSSI -84 dBm、退避 16 s、输入约 344 token/输出约 504 token（示例单价折算 USD 0.000708） 仅作口径说明，上板需仪器与环境记录（D13-deepen-011）。 纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D13-deepen-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-deepen-011）。 纠正：PHY 地址 strap 冲突（记录 D13-deepen-011）。

## 交付前自查（D13-deepen-011）

- [ ] 授权/范围/时间记录（D13-deepen-011）
- [ ] 最小过滤与时长（D13-deepen-011）
- [ ] 脱敏与期限（D13-deepen-011）
- [ ] 审计可复查（D13-deepen-011）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D13-deepen-011）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D13-deepen-011）
- [ ] 已保存 `tcpdump -i eth0 -c 500 -w cap.pcap 'host 192.0.2.10 and port 8…` 的原始输出、退出码与版本/日期（2026-12-16…（D13-deepen-011）
- [ ] 已核对 ESP-IDF Ethernet 文档 的适用版本/章节并标注来源（D13-deepen-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-deepen-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-deepen-011）

## 延伸阅读（D13-deepen-011）

- R05 基础页：[r05-011-capture-compliance.md](r05-011-capture-compliance.md)
- 同模块关联：[r05-deepen-007-log-retention-policy-cross-tool.md](r05-deepen-007-log-retention-policy-cross-tool.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 引用来源与核验（D13-deepen-011）

以下来源用于「深化：抓包合规与告知：以太网 PHY R05…」R05 口径核对（记录 D13-deepen-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-011）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-011）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-011）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-011）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-011）

---
title: "深化：以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照"
description: "跨工具同任务对照：围绕「以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d13-security-compliance/r05-007-log-retention-policy.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照

「深化：以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-deepen-007）。本页按跨工具同任务对照组织：验收命令为 `find /var/log/debug -type f -mtime +30 -delete`，通过标准为「保留期按分级配置」，核验日期 2026-12-16；算例口径种子 3836 示例：帧长 124 B、CRC16=0x783C、RSSI -81 dBm、退避 2 s、输入约 1356 token/输出约 596 token（示例单价折算 USD 0.001122）。

## 事实与参数锚点：深化：以太网 PHY/RJ45 链路与…（D13-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D13-deepen-007 |
| 主题焦点 | 跨工具同任务对照：围绕「以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-007 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D13-deepen-007 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D13-deepen-007 |
| 主验证命令 | `find /var/log/debug -type f -mtime +30 -delete` · 记录 D13-deepen-007 |
| 验收指标 | 保留期按分级配置 · 记录 D13-deepen-007 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D13-deepen-007 |

## 硬件/网络参数速查：深化：以太网 PHY/RJ45 链路与…（D13-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D13-deepen-007） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3836 示例：帧长 124 B、CRC16=0x783C、RSSI -81 dBm、退避 2 s、输入约 1356 token/输出约 596 token（示例单价折算 USD 0.001122） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-deepen-007 的版本、链接与复查周期 |

## 事实与参数记录（D13-deepen-007）

- **事实 1：** 按数据分级设置保留期（如调试日志 30 天、pcap 7 天、机密项目 24 h 或即时删除）。（D13-deepen-007）
- **事实 2：** 留存期间脱敏/加密，访问最小化并记录审计。（D13-deepen-007）
- **事实 3：** 到期自动清理并验证删除（对象存储版本/备份也要覆盖）。（D13-deepen-007）
- **事实 4：** 事故调查需要延长的需审批并登记。（D13-deepen-007）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D13-deepen-007）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D13-deepen-007）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D13-deepen-007）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D13-deepen-007）
- **事实 9：** 规定调试日志/抓包/模型对话的保留期限、脱敏与删除流程：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D13-deepen-007）
- **事实 10：** 种子 3836 示例：帧长 124 B、CRC16=0x783C、RSSI -81 dBm、退避 2 s、输入约 1356 token/输出约 596 token（示例单价折算 USD 0.001122）（D13-deepen-007）

## 问题背景与适用边界：深化：以太网 PHY/RJ45 链路与…（D13-deepen-007）

本页 D13-deepen-007 处理「深化：以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照」，对象锁定为以太网 PHY/RJ45 链路与 RMII，方法以跨工具同任务对照为主线，先固定种子 3836 示例：帧长 124 B、CRC16=0x783C、RSSI -81 dBm、退避 2 s、输入约 1356 token/输出约 596 token（示例单价折算 USD 0.001122）。（记录 S3836-7854/1） 风险前置检查：日志无限期堆积；同时避免删除漏掉备份/对象存储旧版本。两项都要写成失败注入或回归用例（补充：见「深化：以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照」）。（记录 S3836-7854/2）

具体到 D13-deepen-007：规定调试日志/抓包/模型对话的保留期限、脱敏与删除流程：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D13-deepen-007）。在 D13-deepen-007 的证据表中补一行：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）（编号 S3836-7854）。具体到 D13-deepen-007：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms。

针对跨工具同任务对照的落地：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；把 D13-deepen-007 的判定结果写入 S3836-7854。执行跨工具同任务对照时注意：典型故障现象：link up 但 ping 不通；最终由 D13-deepen-007 的清单核验（S3836-7854）。本页 S3836-7854 复算样例：0x783C（CRC16）、124 B 载荷、-81 dBm、2 s、1356/596 token、USD 0.001122，记录于 D13-deepen-007。

操作时先读 ESP-IDF Ethernet 文档的版本与章节，再对照本地 `find /var/log/debug -type f -mtime +30 -delete` 输出；若结果不符，回到 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 检查配置差异（补充：见「深化：以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照」）。（记录 S3836-7854/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S3836-7854/4）

对 D13-deepen-007 的验收而言，日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full；核对通过后登记 S3836-7854。执行跨工具同任务对照时注意：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d；最终由 D13-deepen-007 的清单核验（S3836-7854）。在 D13-deepen-007 的核查（编号 S3836-7854）中，抽查对象存储/备份是否残留。示例值核对行（D13-deepen-007 / S3836-7854）：124 B、CRC16=0x783C、-81 dBm、退避 2 s、token 1356/596、费用 USD 0.001122。

阅读「深化：以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照」（D13-deepen-007）前先确认 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按跨工具同任务对照收集证据并运行 `find /var/log/debug -type f -mtime +30 -delete`。（记录 S3836-7854/5） 本页 S3836-7854 复算样例：0x783C（CRC16）、124 B 载荷、-81 dBm、2 s、1356/596 token、USD 0.001122，记录于 D13-deepen-007。验收以「保留期按分级配置」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S3836-7854/6）

对 D13-deepen-007 的验收而言，留存期间脱敏/加密，访问最小化并记录审计。（D13-deepen-007）；核对通过后登记 S3836-7854。面向以太网 PHY/RJ45 链路与 RMII，事故调查需要延长的需审批并登记。（D13-deepen-007）；若偏差超阈值，按 D13-deepen-007 的步骤回退（S3836-7854）。复核 D13-deepen-007 时逐字确认：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D13-deepen-007）（S3836-7854）。

## 落地步骤要点（8 条）（D13-deepen-007）

1. **范围与完成定义。** 「深化：以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法跨工具同任务对照，禁止把示例值当实测，任何范围外优化另立任务。记录 D13-deepen-007：对象以太网 PHY/RJ45 链路与 RMII，方法跨工具同任务对照，验收命令 `find /var/log/debug -type f -mtime +30 -delete`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Ethernet 文档，噪声日志先裁剪并保留行号。本页输入标识 log-retention-policy-cross-tool，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 3836 示例：帧长 124 B、CRC16=0x783C、RSSI -81 dBm、退避 2 s、输入约 1356 token/输出约 596 token（示例单价折算 USD 0.001122）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D13-deepen-007：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D13-deepen-007：先执行 `find /var/log/debug -type f -mtime +30 -delete` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D13-deepen-007）：保留期按分级配置；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：日志无限期堆积；次级风险：删除漏掉备份/对象存储旧版本。两者都应写成反例/失败注入并加入回归集。反例记录（D13-deepen-007）：日志无限期堆积；次级风险删除漏掉备份/对象存储旧版本。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D13-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D13-deepen-007）：下次重跑 `find /var/log/debug -type f -mtime +30 -delete`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D13-deepen-007）

以下命令按以太网 PHY/RJ45 链路与 RMII 与跨工具同任务对照的路径改写后执行，输出与版本需保存到证据目录（记录 D13-deepen-007）（补充：见「深化：以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照」）。

```bash
find /var/log/debug -type f -mtime +30 -delete
python3 tools/retention_audit.py --policy retention.yaml
ls -l debug_pack/ | head -30
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 3836 示例：帧长 124 B、CRC16=0x783C、RSSI -81 dBm、退避 2 s、输入约 1356 token/输出约 596 token（示例单价折算 USD 0.001122）
sha256sum evidence_D13-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-deepen-007）

```json
{
  "topic": "log-retention-policy",
  "domain": "eth-phy",
  "steps": [
    "制定分级保留表。",
    "实现定时清理与删除审计。"
  ],
  "checks": [
    "保留期按分级配置",
    "自动清理与审计",
    "备份同步删除"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D13-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：以太网 PHY/RJ45 链路与…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：以太网 PHY/RJ45 链路与…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：以太网 PHY/RJ45 链路与…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：以太网 PHY/RJ45 链路与…」核对：保留期按分级配置 | 是否满足「保留期按分级配置」 | 命令 `find /var/log/debug -type f -mtime +30… | 通过 / 需复核（D13-deepen-007） |
| 检查维度 5 | 「深化：以太网 PHY/RJ45 链路与…」核对：自动清理与审计 | 是否满足「自动清理与审计」 | 命令 `find /var/log/debug -type f -mtime +30… | 通过 / 需复核（D13-deepen-007） |

## 资源与成本口径（D13-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1356 token / 输出约 596 token | 按示例单价折算 USD 0.001122；种子 3836 示例：帧长 124 B、CRC16=0x783C、RSSI -81 dBm、退避 2 s、输入约 1356 token/输出约 596 token（示例单价折算 USD 0.001122） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -81 dBm，帧长 124 B，CRC16=0x783C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D13-deepen-007）

- **误区 1：** 把「日志无限期堆积」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-deepen-007）。纠正：删除漏掉备份/对象存储旧版本（记录 D13-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D13-deepen-007）。纠正：脱敏只在展示层（记录 D13-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖删除漏掉备份/对象存储旧版本，必须保留失败输出与 diff（D13-deepen-007）。纠正：清理无审计记录（记录 D13-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3836 示例：帧长 124 B、CRC16=0x783C、RSSI -81 dBm、退避 2 s、输入约 1356 token/输出约 596 token（示例单价折算 USD 0.001122） 仅作口径说明，上板需仪器与环境记录（D13-deepen-007）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D13-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-deepen-007）。纠正：PHY 地址 strap 冲突（记录 D13-deepen-007）。

## 签字前检查（D13-deepen-007）

- [ ] 保留期按分级配置（D13-deepen-007）
- [ ] 自动清理与审计（D13-deepen-007）
- [ ] 备份同步删除（D13-deepen-007）
- [ ] 季度复核记录（D13-deepen-007）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D13-deepen-007）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D13-deepen-007）
- [ ] 已保存 `find /var/log/debug -type f -mtime +30 -delete` 的原始输出、退出码与版本/日期（2026-12-16）（D13-deepen-007）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D13-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-deepen-007）

## 关联阅读（D13-deepen-007）

- 基础页：[r05-007-log-retention-policy.md](r05-007-log-retention-policy.md)
- 同模块关联：[r05-deepen-005-mcp-tool-permissions-audit-license.md](r05-deepen-005-mcp-tool-permissions-audit-license.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与口径核对（D13-deepen-007）

以下来源用于「深化：以太网 PHY/RJ45 链路与 RMII场景下的日志留存…」 口径核对（记录 D13-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-007）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-007）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-007）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-007）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-007）

---

**上一篇**：[依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归](./r05-deepen-006-dependency-supply-chain-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[本地模型隐私与隔离——面向RTOS 网络崩溃的操作与验收——失败案例复盘](./r05-deepen-008-local-model-privacy-failure-postmortem.md)

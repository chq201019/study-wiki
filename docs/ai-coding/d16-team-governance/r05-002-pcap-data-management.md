---
title: "以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理"
description: "抓包文件的命名、存储、权限、保留期与共享流程；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "eth-phy", "topic/ethernet"]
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

# 以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理

「以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-new-002）。本页按抓包数据管理组织：验收命令为 `find pcap/ -name '*.pcap*' -size +100M -ls | head`，通过标准为「命名元数据齐全」，核验日期 2026-12-16；算例口径种子 6365 示例：帧长 13 B、CRC16=0xA5CD、RSSI -80 dBm、退避 1 s、输入约 1085 token/输出约 245 token（示例单价折算 USD 0.00062）。

## 场景锚点与输入事实：以太网 PHY/RJ45 链路与…（D16-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D16-new-002 |
| 主题焦点 | 抓包文件的命名、存储、权限、保留期与共享流程；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) /… · 记录 D16-new-002 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D16-new-002 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D16-new-002 |
| 主验证命令 | `find pcap/ -name '*.pcap*' -size +100M -ls \| head` · 记录 D16-new-002 |
| 验收指标 | 命名元数据齐全 · 记录 D16-new-002 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D16-new-002 |

## 现场速查卡：以太网 PHY/RJ45 链路与…（D16-new-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D16-new-002） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6365 示例：帧长 13 B、CRC16=0xA5CD、RSSI -80 dBm、退避 1 s、输入约 1085 token/输出约 245 token（示例单价折算 USD 0.00062） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-new-002 的版本、链接与复查周期 |

## 可核验事实（10 条）（D16-new-002）

- **事实 1：** 命名规范：日期_项目_设备_接口_问题ID.pcapng；附元数据 JSON（版本/信道/过滤/时长）。（D16-new-002）
- **事实 2：** 原文件存加密目录/对象存储，访问最小化；共享只发脱敏摘要或受控链接。（D16-new-002）
- **事实 3：** 按密级设置保留期与自动清理，删除需审计。（D16-new-002）
- **事实 4：** 关键故障样本去敏后进入回归夹具库并标注授权。（D16-new-002）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D16-new-002）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D16-new-002）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D16-new-002）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D16-new-002）
- **事实 9：** 抓包文件的命名、存储、权限、保留期与共享流程：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D16-new-002）
- **事实 10：** 种子 6365 示例：帧长 13 B、CRC16=0xA5CD、RSSI -80 dBm、退避 1 s、输入约 1085 token/输出约 245 token（示例单价折算 USD 0.00062）（D16-new-002）

## 工程边界与上下文：以太网 PHY/RJ45 链路与…（D16-new-002）

把「以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理」当作一次可复跑的小工程（D16-new-002）：对象以太网 PHY/RJ45 链路与 RMII，关键约束 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，并用抓包数据管理固定变量。（记录 S6365-7933/1） 事实依据来自 ESP-IDF Ethernet 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…。（记录 S6365-7933/2）

现场核对项（D16-new-002）：以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节（补充：见「以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理」）。（D16-new-002），同时保留 S6365-7933 的原始输出。复核 D16-new-002 时逐字确认：种子 6365 示例：帧长 13 B、CRC16=0xA5CD、RSSI -80 dBm、退避 1 s、输入约 1085 token/输出约 245 token（示例单价折算 USD 0.00062）（D16-new-002）（S6365-7933）。对 D16-new-002 而言，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05，这是后续判定与回归的依据（S6365-7933）。

另一条可核验信息：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D16-new-002 / S6365-7933）（补充：见「以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理」）。结合以太网 PHY/RJ45 链路与 RMII 的现场条件，典型故障现象：link down（carrier=0）；在 D16-new-002 中以 `find pcap/ -name '*.pcap*' -size +100M -ls | head` 复验并登记 S6365-7933。记录 D16-new-002/S6365-7933 的示例参数：13 B 帧、0xA5CD 校验、-80 dBm、1 s 退避、1085/245 token（USD 0.00062）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理」）。（记录 S6365-7933/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S6365-7933/4）

在 D16-new-002 的核查（编号 S6365-7933）中，典型故障现象：高速丢包/CRC 错误增长。在以太网 PHY/RJ45 链路与 RMII 任务里，日志样例：E (3400) eth: phy read timeout addr=0，随后用 D16-new-002/S6365-7933 的记录对照预期。现场核对项（D16-new-002）：无限期保存占用磁盘/合规风险，同时保留 S6365-7933 的原始输出。对 D16-new-002 的预算口径（S6365-7933）：输入 1085 token、输出 245 token、折算 USD 0.00062；伴随 0xA5CD/13 B/-80 dBm/1 s 的复算参数。

阅读「以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理」（D16-new-002）前先确认 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按抓包数据管理收集证据并运行 `find pcap/ -name '*.pcap*' -size +100M -ls | head`。（记录 S6365-7933/5） 本页 D16-new-002 的种子算例（S6365-7933）：帧长 13 B、CRC16=0xA5CD、RSSI -80 dBm、退避 1 s、输入约 1085 token/输出约 245 token（USD 0.00062）。本页 D16-new-002 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S6365-7933/6）

复核清单第 D16-new-002 项：命名规范：日期_项目_设备_接口_问题ID.pcapng；附元数据 JSON（版本/信道/过滤/时长）。（D16-new-002）（编号 S6365-7933）。面向以太网 PHY/RJ45 链路与 RMII，按密级设置保留期与自动清理，删除需审计。（D16-new-002）；若偏差超阈值，按 D16-new-002 的步骤回退（S6365-7933）。在 D16-new-002 的核查（编号 S6365-7933）中，RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D16-new-002）。

## 交付要点（8 条）（D16-new-002）

1. **范围与完成定义。** 「以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法抓包数据管理，禁止把示例值当实测，任何范围外优化另立任务。记录 D16-new-002：对象以太网 PHY/RJ45 链路与 RMII，方法抓包数据管理，验收命令 `find pcap/ -name '*.pcap*' -size +100M -ls | head`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Ethernet 文档，噪声日志先裁剪并保留行号。本页输入标识 pcap-data-management，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 6365 示例：帧长 13 B、CRC16=0xA5CD、RSSI -80 dBm、退避 1 s、输入约 1085 token/输出约 245 token（示例单价折算 USD 0.00062）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D16-new-002：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `find pcap/ -name '*.pcap*' -size +100M -ls | head` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D16-new-002：先执行 `find pcap/ -name '*.pcap*' -size +100M -ls | head` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D16-new-002）：命名元数据齐全；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D16-new-002）：抓包命名无信息无法检索；次级风险共享目录人人可读。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D16-new-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D16-new-002）：下次重跑 `find pcap/ -name '*.pcap*' -size +100M -ls | head`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D16-new-002）

以下命令按以太网 PHY/RJ45 链路与 RMII 与抓包数据管理的路径改写后执行，输出与版本需保存到证据目录（记录 D16-new-002）。

```bash
find pcap/ -name '*.pcap*' -size +100M -ls | head
python3 tools/pcap_meta.py verify pcap/
python3 tools/retention_audit.py --policy pcap_retention.yaml
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 6365 示例：帧长 13 B、CRC16=0xA5CD、RSSI -80 dBm、退避 1 s、输入约 1085 token/输出约 245 token（示例单价折算 USD 0.00062）
sha256sum evidence_D16-new-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-new-002）

```json
{
  "topic": "pcap-data-management",
  "domain": "eth-phy",
  "steps": [
    "制定命名与元数据模板。",
    "配置受限存储与保留策略。"
  ],
  "checks": [
    "命名元数据齐全",
    "存储权限受限",
    "保留期执行"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D16-new-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「以太网 PHY/RJ45 链路与 RMII场景下的抓…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「以太网 PHY/RJ45 链路与 RMII场景下的抓…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「以太网 PHY/RJ45 链路与 RMII场景下的抓…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「以太网 PHY/RJ45 链路与 RMII场景下的抓…」核对：命名元数据齐全 | 是否满足「命名元数据齐全」 | 命令 `find pcap/ -name '*.pcap*' -size +100M -ls \|… | 通过 / 需复核（D16-new-002） |
| 检查维度 5 | 「以太网 PHY/RJ45 链路与 RMII场景下的抓…」核对：存储权限受限 | 是否满足「存储权限受限」 | 命令 `find pcap/ -name '*.pcap*' -size +100M -ls \|… | 通过 / 需复核（D16-new-002） |

## 资源与成本口径（D16-new-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1085 token / 输出约 245 token | 按示例单价折算 USD 0.00062；种子 6365 示例：帧长 13 B、CRC16=0xA5CD、RSSI -80 dBm、退避 1 s、输入约 1085 token/输出约 245 token（示例单价折算 USD 0.00062） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -80 dBm，帧长 13 B，CRC16=0xA5CD | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-new-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D16-new-002）

- **误区 1：** 把「抓包命名无信息无法检索」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-new-002）。纠正：共享目录人人可读（记录 D16-new-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D16-new-002）。纠正：无限期保存占用磁盘/合规风险（记录 D16-new-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖共享目录人人可读，必须保留失败输出与 diff（D16-new-002）。纠正：夹具含客户数据（记录 D16-new-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6365 示例：帧长 13 B、CRC16=0xA5CD、RSSI -80 dBm、退避 1 s、输入约 1085 token/输出约 245 token（示例单价折算 USD 0.00062） 仅作口径说明，上板需仪器与环境记录（D16-new-002）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D16-new-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-new-002）。纠正：PHY 地址 strap 冲突（记录 D16-new-002）。

## 放行检查（D16-new-002）

- [ ] 命名元数据齐全（D16-new-002）
- [ ] 存储权限受限（D16-new-002）
- [ ] 保留期执行（D16-new-002）
- [ ] 夹具脱敏并登记（D16-new-002）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D16-new-002）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D16-new-002）
- [ ] 已保存 `find pcap/ -name '*.pcap*' -size +100M -ls | head` 的原始输出、退出码与版本/日期（2026-12-16）（D16-new-002）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D16-new-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-new-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-new-002）

## 参考与互链（D16-new-002）

- 配套深化页：[r05-deepen-002-pcap-data-management-audit-license.md](r05-deepen-002-pcap-data-management-audit-license.md)
- 同模块关联：[r05-003-review-gates.md](r05-003-review-gates.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 来源与访问日期（D16-new-002）

以下来源用于「以太网 PHY/RJ45 链路与 RMII场景下的抓包数据管理」 口径核对（记录 D16-new-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-002）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-002）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-002）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-002）

---

**上一篇**：[团队网络调试规范：LoRaWAN 实战](./r05-001-team-network-debug-spec.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评审与合并门禁——面向RTOS 网络崩溃的操作与验收](./r05-003-review-gates.md)

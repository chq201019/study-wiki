---
title: "深化：以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「以太网 PHY项目TCP 粘包/半包与长度字段审查指南」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d07-ai-code-review/r05-005-review-tcp-framing.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀

「深化：以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-deepen-005）。本页按团队交接与知识沉淀组织：验收命令为 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …`，通过标准为「任意分片下解析结果一致」，核验日期 2026-12-16；算例口径种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841）。

## 本页信息卡：深化：以太网 PHY项目TCP 粘包…（D07-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D07-deepen-005 |
| 主题焦点 | 团队交接与知识沉淀：围绕「以太网 PHY项目TCP 粘包/半包与长度字段审查指南」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D07-deepen-005 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D07-deepen-005 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D07-deepen-005 |
| 主验证命令 | `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` · 记录 D07-deepen-005 |
| 验收指标 | 任意分片下解析结果一致 · 记录 D07-deepen-005 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D07-deepen-005 |

## 故障现象与参数对照：深化：以太网 PHY项目TCP 粘包…（D07-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D07-deepen-005） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-deepen-005 的版本、链接与复查周期 |

## 具体事实（10 项）（D07-deepen-005）

- **事实 1：** TCP 是字节流：一次 recv 可能返回半包、多包或 1 字节，必须按长度字段/分隔符循环组帧。（D07-deepen-005）
- **事实 2：** 长度字段要做上限校验（如 ≤4 KB/64 KB）与剩余长度计算，防止整数溢出与内存放大。（D07-deepen-005）
- **事实 3：** 解析器必须处理 0 长度、最大长度、分片跨缓冲与非法 magic 并返回错误，不越界读。（D07-deepen-005）
- **事实 4：** 发送端注意 MSS 1460 分片与部分写（send 返回小于 len 时循环发送）。（D07-deepen-005）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D07-deepen-005）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D07-deepen-005）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D07-deepen-005）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D07-deepen-005）
- **事实 9：** 审查 TCP 流式读取的组帧、长度上限与缓冲区边界：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D07-deepen-005）
- **事实 10：** 种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841）（D07-deepen-005）

## 场景说明与限制条件：深化：以太网 PHY项目TCP 粘包…（D07-deepen-005）

对「深化：以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀」而言（D07-deepen-005），最省时间的顺序是先核对 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按团队交接与知识沉淀执行并保留 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` 的原始输出。（记录 S7561-8331/1） 每条结论都对应 ESP-IDF Ethernet 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D07-deepen-005）。（记录 S7561-8331/2）

对 D07-deepen-005 的验收而言，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；核对通过后登记 S7561-8331。本页证据要求写明：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3，并据此记录 S7561-8331。工作底稿里应保留这一条：典型故障现象：link up 但 ping 不通（D07-deepen-005 / S7561-8331）（补充：见「深化：以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀」）。

结合团队交接与知识沉淀，典型故障现象：高速丢包/CRC 错误增长；若与预期不符，按 S7561-8331 回到原始证据定位（D07-deepen-005）。执行团队交接与知识沉淀时注意：日志样例：E (3400) eth: phy read timeout addr=0；最终由 D07-deepen-005 的清单核验（S7561-8331）。编号 S7561-8331（D07-deepen-005）的算例条件：CRC16=0x2CB9，帧长 9 B，信号 -66 dBm，重试退避 2 s，预算 881+481 token（USD 0.000841）。

若日志或抓包与预期不符，先复核 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 与版本信息，再调整假设（D07-deepen-005）（补充：见「深化：以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀」）。（记录 S7561-8331/3） 最终交付包含：证据包、命令记录、种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841） 的预算说明、风险清单与验收签字。（记录 S7561-8331/4）

工作底稿里应保留这一条：按 recv 边界拆包导致半包解析失败（D07-deepen-005 / S7561-8331）。结合以太网 PHY/RJ45 链路与 RMII 的现场条件，审查 recv 循环/缓冲管理与长度解析函数；在 D07-deepen-005 中以 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` 复验并登记 S7561-8331。检查 D07-deepen-005 时不要漏掉：用抓包对比应用日志确认组帧一致；把它对应到编号 S7561-8331 的命令输出。本页 S7561-8331 复算样例：0x2CB9（CRC16）、9 B 载荷、-66 dBm、2 s、881/481 token、USD 0.000841，记录于 D07-deepen-005。

页面 D07-deepen-005 面向需要交付结果的读者：核心是以太网 PHY/RJ45 链路与 RMII 的团队交接与知识沉淀，参数按 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 核对，种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841）。（记录 S7561-8331/5） 对 D07-deepen-005 的预算口径（S7561-8331）：输入 881 token、输出 481 token、折算 USD 0.000841；伴随 0x2CB9/9 B/-66 dBm/2 s 的复算参数。完成后把本页 D07-deepen-005 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7561-8331/6）

具体到 D07-deepen-005：长度字段要做上限校验（如 ≤4 KB/64 KB）与剩余长度计算，防止整数溢出与内存放大。（D07-deepen-005）。结合团队交接与知识沉淀，发送端注意 MSS 1460 分片与部分写（send 返回小于 len 时循环发送）。（D07-deepen-005）；若与预期不符，按 S7561-8331 回到原始证据定位（D07-deepen-005）。将 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯（补充：见「深化：以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀」）。（D07-deepen-005） 列为 D07-deepen-005 的必填证据（编号 S7561-8331）。

## 关键结论与口径（8 条）（D07-deepen-005）

1. **范围与完成定义。** 处理「深化：以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀」时先固定完成定义：以 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` 复跑并满足「任意分片下解析结果一致」，改动范围限定在以太网 PHY/RJ45 链路与 RMII，不顺手修改无关模块。记录 D07-deepen-005：对象以太网 PHY/RJ45 链路与 RMII，方法团队交接与知识沉淀，验收命令 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 review-tcp-framing-handoff，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841） 仅用于说明计算口径。核验口径 D07-deepen-005：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D07-deepen-005：先执行 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D07-deepen-005）：任意分片下解析结果一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D07-deepen-005）：按 recv 边界拆包导致半包解析失败；次级风险长度字段未校验被超大值分配内存。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841） 记录。边界记录（D07-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D07-deepen-005）：下次重跑 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …`，更新来源日期与遗留项清单。

## 可执行示例与模板（D07-deepen-005）

以下命令按以太网 PHY/RJ45 链路与 RMII 与团队交接与知识沉淀的路径改写后执行，输出与版本需保存到证据目录（记录 D07-deepen-005）（补充：见「深化：以太网 PHY项目TCP 粘包/半包与长度字段审查指南——团队交接与知识沉淀」）。

```bash
tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq -e tcp.len -e tcp.payload
tcpdump -i any -nn -s0 'tcp port 8080' -w tcp.pcap
ss -tanp | grep 8080
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841）
sha256sum evidence_D07-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-deepen-005）

```json
{
  "topic": "review-tcp-framing",
  "domain": "eth-phy",
  "steps": [
    "审查 recv 循环/缓冲管理与长度解析函数。",
    "构造 1 字节分片、粘包、超长长度与非法 magic 输入。"
  ],
  "checks": [
    "任意分片下解析结果一致",
    "非法长度被拒绝不崩溃",
    "部分写循环完整发送"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D07-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：以太网 PHY项目TCP 粘包…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：以太网 PHY项目TCP 粘包…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：以太网 PHY项目TCP 粘包…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：以太网 PHY项目TCP 粘包…」核对：任意分片下解析结果一致 | 是否满足「任意分片下解析结果一致」 | 命令 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T… | 通过 / 需复核（D07-deepen-005） |
| 检查维度 5 | 「深化：以太网 PHY项目TCP 粘包…」核对：非法长度被拒绝不崩溃 | 是否满足「非法长度被拒绝不崩溃」 | 命令 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T… | 通过 / 需复核（D07-deepen-005） |

## 成本与时间口径（D07-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 881 token / 输出约 481 token | 按示例单价折算 USD 0.000841；种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -66 dBm，帧长 9 B，CRC16=0x2CB9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D07-deepen-005）

- **误区 1：** 把「按 recv 边界拆包导致半包解析失败」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-deepen-005）。纠正：长度字段未校验被超大值分配内存（记录 D07-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D07-deepen-005）。纠正：部分写未处理造成截断（记录 D07-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖长度字段未校验被超大值分配内存，必须保留失败输出与 diff（D07-deepen-005）。纠正：断开后半包缓冲泄漏（记录 D07-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7561 示例：帧长 9 B、CRC16=0x2CB9、RSSI -66 dBm、退避 2 s、输入约 881 token/输出约 481 token（示例单价折算 USD 0.000841） 仅作口径说明，上板需仪器与环境记录（D07-deepen-005）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D07-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-deepen-005）。纠正：PHY 地址 strap 冲突（记录 D07-deepen-005）。

## 验收核对表（D07-deepen-005）

- [ ] 任意分片下解析结果一致（D07-deepen-005）
- [ ] 非法长度被拒绝不崩溃（D07-deepen-005）
- [ ] 部分写循环完整发送（D07-deepen-005）
- [ ] 连接断开无泄漏（D07-deepen-005）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D07-deepen-005）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D07-deepen-005）
- [ ] 已保存 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` 的原始输出、退出码与版本/日期（2026-12-16…（D07-deepen-005）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D07-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-deepen-005）

## 延伸阅读（D07-deepen-005）

- 基础页：[r05-005-review-tcp-framing.md](r05-005-review-tcp-framing.md)
- 同模块关联：[r05-deepen-002-review-tls-config-failure-postmortem.md](r05-deepen-002-review-tls-config-failure-postmortem.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与口径核对（D07-deepen-005）

以下来源用于「深化：以太网 PHY项目TCP 粘包/半包与长度字段审查指南——…」 口径核对（记录 D07-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-005）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-005）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-005）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-005）

---

**上一篇**：[专题：Wi-Fi 重连退避与事件审查（LoRaWAN）——自动化脚本与批处理](./r05-deepen-004-review-wifi-reconnect-automation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战——网络出口、代理与离线](./r05-deepen-006-review-socket-leak-egress-offline.md)

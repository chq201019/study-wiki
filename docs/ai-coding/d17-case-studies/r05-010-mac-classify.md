---
title: "MAC 地址合法性/组播/本地管理位分类主机模型"
description: "主机模型实测案例 mac-classify：无线/网络 / 以太网 MAC；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "mac-classify · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "mac-classify"
sources:
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MAC 地址合法性/组播/本地管理位分类主机模型

「MAC 地址合法性/组播/本地管理位分类主机模型」不假设读者已记住手册细节，因此把对象「mac-classify 主机模型实验（以太网 PHY/RJ45 链路与 RMII）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-010）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 8150 示例：帧长 118 B、CRC16=0x28F6、RSSI -50 dBm、退避 1 s、输入约 1470 token/输出约 590 token（示例单价折算 USD 0.001149）。

## 场景锚点与输入事实：MAC 地址合法性/组播/本地管理位分类…（D17-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | mac-classify 主机模型实验（以太网 PHY/RJ45 链路与 RMII） · 记录 D17-new-010 |
| 主题焦点 | 主机模型实测案例 mac-classify：无线/网络 / 以太网 MAC；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-010 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D17-new-010 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D17-new-010 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-010 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-010 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D17-new-010 |

## 寄存器与命令速查：MAC 地址合法性/组播/本地管理位分类主机…（D17-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D17-new-010） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8150 示例：帧长 118 B、CRC16=0x28F6、RSSI -50 dBm、退避 1 s、输入约 1470 token/输出约 590 token（示例单价折算 USD 0.001149） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-010 的版本、链接与复查周期 |

## 可核验事实（10 条）（D17-new-010）

- **事实 1：** 实测对象：mac-classify「MAC 地址合法性/组播/本地管理位分类主机模型」，领域无线/网络 / 以太网 MAC，记录 D17-new-010
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `mac-classify` 目录运行
- **事实 4：** diff 事实：+6/-4 行（hunks=1），涉及源码/测试共 31 行
- **事实 5：** 测试事实：修复前 3/7（rc=1），修复后 7/7（rc=0），尾行 PASS 7/7
- **事实 6：** 耗时事实：修复前 44.84 ms，修复后 43.19 ms，合计 88.03 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 70 token、输出估算 89 token，折算 USD 0.000128（示例单价口径）
- **事实 8：** 缺陷与修复：首版用首字节 bit1 判断组播、bit0 判断本地管理，位定义颠倒，且不校验 6 组十六进制格式，非法字符串被当合法地址。修复：解析 6 组 2 位十六进制：bit0=1 为组播（全 FF 同时为广播），bit1=1 为本地管理；格式错误抛 ValueError。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-010）
- **事实 10：** 来源与复现：RFC 894 IP over Ethernet 等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/mac-classify`，核验日期 2026-12-16（记录 D17-new-010）

## 场景拆解与工程边界：MAC 地址合法性/组播/本地管理位分类…（D17-new-010）

对「MAC 地址合法性/组播/本地管理位分类主机模型」而言（D17-new-010），最省时间的顺序是先核对 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按网络调试证据链执行并保留 `python3 test_impl.py` 的原始输出。（记录 S8150-4209/1） 团队复用时把本页的检查清单和模板放入以太网 PHY/RJ45 链路与 RMII 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S8150-4209/2）

现场记录要点：保存修复前失败输出与基线耗时；填写时附上 D17-new-010 与编号 S8150-4209。对 D17-new-010 而言，运行测试脚本确认由失败转全部通过，这是后续判定与回归的依据（S8150-4209）。现场核对项（D17-new-010）：环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017，同时保留 S8150-4209 的原始输出。

针对网络调试证据链的落地：命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `mac-classify` 目录运行；把 D17-new-010 的判定结果写入 S8150-4209。执行网络调试证据链时注意：测试事实：修复前 3/7（rc=1），修复后 7/7（rc=0），尾行 PASS 7/7；最终由 D17-new-010 的清单核验（S8150-4209）。对 D17-new-010 的预算口径（S8150-4209）：输入 1470 token、输出 590 token、折算 USD 0.001149；伴随 0x28F6/118 B/-50 dBm/1 s 的复算参数。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「MAC 地址合法性/组播/本地管理位分类主机模型」）。（记录 S8150-4209/3） 完成后把本页 D17-new-010 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S8150-4209/4）

复核清单第 D17-new-010 项：费用口径：输入估算 70 token、输出估算 89 token，折算 USD 0.000128（示例单价口径）（编号 S8150-4209）。执行网络调试证据链时注意：验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-010）；最终由 D17-new-010 的清单核验（S8150-4209）。对 D17-new-010 的验收而言，10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）；核对通过后登记 S8150-4209。编号 S8150-4209（D17-new-010）的算例条件：CRC16=0x28F6，帧长 118 B，信号 -50 dBm，重试退避 1 s，预算 1470+590 token（USD 0.001149）。

面向以太网 PHY/RJ45 链路与 RMII 的「MAC 地址合法性/组播/本地管理位分类主机模型」（D17-new-010）：先列网络调试证据链的输入/输出与判定阈值，再运行 `python3 test_impl.py` 对照结果。（记录 S8150-4209/5） 本页 D17-new-010 的种子算例（S8150-4209）：帧长 118 B、CRC16=0x28F6、RSSI -50 dBm、退避 1 s、输入约 1470 token/输出约 590 token（USD 0.001149）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「MAC 地址合法性/组播/本地管理位分类主机模型」）。（记录 S8150-4209/6）

围绕 D17-new-010，RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms；该条对应记录编号 S8150-4209。在以太网 PHY/RJ45 链路与 RMII 任务里，典型故障现象：link down（carrier=0），随后用 D17-new-010/S8150-4209 的记录对照预期。本页证据要求写明：典型故障现象：高速丢包/CRC 错误增长，并据此记录 S8150-4209。

## 实践要点速览（8 条）（D17-new-010）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 test_impl.py` 的退出码/摘要，再决定是否修改配置或代码。记录 D17-new-010：对象 mac-classify 主机模型实验（以太网 PHY/RJ45 链路与 RMII），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 把 RFC 894 IP over Ethernet 的适用版本、章节与本地 `python3 test_impl.py` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 mac-classify，来源锚点 RFC 894 IP over Ethernet，算例/预算种子 8150 示例：帧长 118 B、CRC16=0x28F6、RSSI -50 dBm、退避 1 s、输入约 1470 token/输出约 590 token（示例单价折算 USD 0.001149）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D17-new-010：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D17-new-010：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D17-new-010）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：首版用首字节 bit1 判断组播、bit0 判断本地管理，位定义颠倒，且不校验 6 组十六进制格式…；次级风险：把主机模型实测结果冒充开发板上板实测。两者都应写成反例/失败注入并加入回归集。反例记录（D17-new-010）：首版用首字节 bit1 判断组播、bit0 判断本地管理，位定义颠倒，且不校验 6 组十六进制格式…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8150 示例：帧长 118 B、CRC16=0x28F6、RSSI -50 dBm、退避 1 s、输入约 1470 token/输出约 590 token（示例单价折算 USD 0.001149） 记录。边界记录（D17-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D17-new-010）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-010）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | MAC 地址合法性/组播/本地管理位分类主机模型；领域无线/网络 / 以太网 MAC；记录 D17-new-010 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 6 行、删除 4 行（hunks=1）；涉及源码/测试合计 31 行 |
| 测试结果 | 修复前 3/7 通过（rc=1）；修复后 7/7 通过（rc=0）；尾行 `PASS 7/7` |
| 耗时（墙钟） | 修复前 44.84 ms；修复后 43.19 ms；合计 88.03 ms（本机实测） |
| Token/费用口径 | 输入估算 70 token、输出估算 89 token，按示例单价折算 USD 0.000128；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版用首字节 bit1 判断组播、bit0 判断本地管理，位定义颠倒，且不校验 6 组十六进制格式，非法字符串被当合法地址。修复：解析 6 组 2 位十六进制：bit0=1 为组播（全 FF 同时为广播），bit1=1 为本地管理；格式错误抛 ValueError。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-010） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/mac-classify`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-010）

```text
PASS 3/7
```

### 修复后输出尾行（D17-new-010）

```text
PASS 7/7
```

### 关键代码与 diff 摘要（D17-new-010）

```diff
--- before

+++ after

@@ -3,6 +3,8 @@

 def run(mac):
-    first = int(mac.split(":")[0], 16)
-    mult = bool(first & 0x02)
-    local = bool(first & 0x01)
-    broadcast = mac.upper() == "FF:FF:FF:FF:FF:FF"
+    if not isinstance(mac, str) or not re.fullmatch(r"(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}", mac):
+        raise ValueError("mac")
+    octets = [int(x, 16) for x in mac.split(":")]
+    mult = bool(octets[0] & 0x01)
+    local = bool(octets[0] & 0x02)
+    broadcast = all(o == 0xFF for o in octets)
     return (mult, local, broadcast)
```

## 反例与修正（D17-new-010）

- **误区 1：** 把「首版用首字节 bit1 判断组播、bit0 判断本地管理，位定义颠倒，且不校验 6 组十六进制格式…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-010）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 894 IP over Ethernet 的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D17-new-010）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-010）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8150 示例：帧长 118 B、CRC16=0x28F6、RSSI -50 dBm、退避 1 s、输入约 1470 token/输出约 590 token（示例单价折算 USD 0.001149） 仅作口径说明，上板需仪器与环境记录（D17-new-010）。纠正：首版用首字节 bit1 判断组播、bit0 判断本地管理，位定义颠倒，且不校验 6 组十六进制格式，非法字符串被当合法地址。（记录 D17-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-010）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-010）。

## 验收检查清单（D17-new-010）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-010）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-010）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-010）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-010）
- [ ] 明确标注 host-model 非开发板实测（D17-new-010）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-010）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-010）
- [ ] 已核对 RFC 894 IP over Ethernet 的适用版本/章节并标注来源（D17-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-010）

## 关联页面（D17-new-010）

- 配套深化页：[r05-deepen-010-ipv4-cidr.md](r05-deepen-010-ipv4-cidr.md)
- 同模块关联：[r05-002-coap-option.md](r05-002-coap-option.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与核验日期（D17-new-010）

以下来源用于「MAC 地址合法性/组播/本地管理位分类主机模型」 口径核对（记录 D17-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）

---

**上一篇**：[NFC NDEF URI 前缀压缩编码主机模型](./r05-009-ndef-uri.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TLS 证书剩余有效期天数计算主机模型](./r05-011-tls-cert-days.md)

---
title: "IPv4 CIDR 子网/广播/可用主机计算主机模型"
description: "主机模型深化实测 ipv4-cidr：TCP/IP / IPv4 子网；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r05-010-mac-classify.md"
case_env: "ipv4-cidr · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "ipv4-cidr"
sources:
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 3021 31 位前缀 · https://www.rfc-editor.org/rfc/rfc3021.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1918 私有 IPv4 地址 · https://www.rfc-editor.org/rfc/rfc1918.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# IPv4 CIDR 子网/广播/可用主机计算主机模型

「IPv4 CIDR 子网/广播/可用主机计算主机模型」不假设读者已记住手册细节，因此把对象「ipv4-cidr 主机模型实验（以太网 PHY/RJ45 链路与 RMII）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-deepen-010）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 8163 示例：帧长 11 B、CRC16=0x56F3、RSSI -63 dBm、退避 8 s、输入约 1483 token/输出约 123 token（示例单价折算 USD 0.000592）。

## 事实与参数锚点：IPv4 CIDR 子网/广播…（D17-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ipv4-cidr 主机模型实验（以太网 PHY/RJ45 链路与 RMII） · 记录 D17-deepen-010 |
| 主题焦点 | 主机模型深化实测 ipv4-cidr：TCP/IP / IPv4 子网；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测） · 记录 D17-deepen-010 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D17-deepen-010 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D17-deepen-010 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-010 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-deepen-010 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D17-deepen-010 |

## 协议字段与现象速查：IPv4 CIDR 子网/广播…（D17-deepen-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D17-deepen-010） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8163 示例：帧长 11 B、CRC16=0x56F3、RSSI -63 dBm、退避 8 s、输入约 1483 token/输出约 123 token（示例单价折算 USD 0.000592） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-deepen-010 的版本、链接与复查周期 |

## 事实与参数记录（D17-deepen-010）

- **事实 1：** 实测对象：ipv4-cidr「IPv4 CIDR 子网/广播/可用主机计算主机模型」，领域 TCP/IP / IPv4 子网，记录 D17-deepen-010
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `ipv4-cidr` 目录运行
- **事实 4：** diff 事实：+25/-5 行（hunks=3），涉及源码/测试共 51 行
- **事实 5：** 测试事实：修复前 1/7（rc=1），修复后 7/7（rc=0），尾行 PASS 7/7
- **事实 6：** 耗时事实：修复前 36.17 ms，修复后 43.16 ms，合计 79.33 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 107 token、输出估算 248 token，折算 USD 0.00033（示例单价口径）
- **事实 8：** 缺陷与修复：首版按 hosts=2^(32-prefix)-2 计算且首末地址固定 +1/-1，/31 得到 0 个主机、/32 得到 -1，未按 RFC 3021 处理点对点与单主机前缀。修复：/24 常规：network=ip&mask、broadcast=network|~mask、first/last 取中间；/31 两点皆可用、/32 单主机；前缀 0–32，非法 IP/前缀抛 ValueError。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-deepen-010）
- **事实 10：** 来源与复现：RFC 791 IPv4 等 3 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/ipv4-cidr`，核验日期 2026-12-16（记录 D17-deepen-010）

## 对象拆解与边界：IPv4 CIDR 子网/广播…（D17-deepen-010）

D17-deepen-010 记录的对象为 ipv4-cidr 主机模型实验（以太网 PHY/RJ45 链路与 RMII），主验证命令 `python3 test_impl.py`；本文用网络调试证据链组织事实、操作与反例，种子 8163 示例：帧长 11 B、CRC16=0x56F3、RSSI -63 dBm、退避 8 s、输入约 1483 token/输出约 123 token（示例单价折算 USD 0.000592）。（记录 S8163-1017/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S8163-1017/2）

对 D17-deepen-010 的验收而言，10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）；核对通过后登记 S8163-1017。在 D17-deepen-010 的核查（编号 S8163-1017）中，RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms。把以下内容写入 D17-deepen-010 的复现记录：典型故障现象：link down（carrier=0）（S8163-1017）。

在执行记录中补充：典型故障现象：link up 但 ping 不通，并由 D17-deepen-010 的验收清单核对（S8163-1017）。面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full，与 S8163-1017 对应的日志/抓包时间窗一并归档（D17-deepen-010）。示例值核对行（D17-deepen-010 / S8163-1017）：11 B、CRC16=0x56F3、-63 dBm、退避 8 s、token 1483/123、费用 USD 0.000592。

每条结论都对应 RFC 791 IPv4 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D17-deepen-010）。（记录 S8163-1017/3） 本页 D17-deepen-010 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8163-1017/4）

复核清单第 D17-deepen-010 项：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d（编号 S8163-1017）。把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：把主机模型实测结果冒充开发板上板实测，最终以 `python3 test_impl.py` 输出复核（D17-deepen-010 / S8163-1017）。将示例值/测试计数与服务端记录不一致列为 D17-deepen-010 的必填证据（编号 S8163-1017）。本页 D17-deepen-010 的种子算例（S8163-1017）：帧长 11 B、CRC16=0x56F3、RSSI -63 dBm、退避 8 s、输入约 1483 token/输出约 123 token（USD 0.000592）。

D17-deepen-010 把「IPv4 CIDR 子网/广播/可用主机计算主机模型」当作可验证工程：对象 ipv4-cidr 主机模型实验（以太网 PHY/RJ45 链路与 RMII），方法网络调试证据链，预算口径种子 8163 示例：帧长 11 B、CRC16=0x56F3、RSSI -63 dBm、退避 8 s、输入约 1483 token/输出约 123 token（示例单价折算 USD 0.000592）。（记录 S8163-1017/5） 编号 S8163-1017（D17-deepen-010）的算例条件：CRC16=0x56F3，帧长 11 B，信号 -63 dBm，重试退避 8 s，预算 1483+123 token（USD 0.000592）。遗留项须写清影响范围、临时绕过方式与到期复查日；D17-deepen-010 记录不得只留结论。（记录 S8163-1017/6）

对 D17-deepen-010 而言，修复后目标测试全部通过且输出尾行为 PASS n/n，这是后续判定与回归的依据（S8163-1017）。在执行记录中补充：耗时/token 估算口径与页内字段一致，并由 D17-deepen-010 的验收清单核对（S8163-1017）。现场核对项（D17-deepen-010）：在最小实现上应用修复并复查 diff，同时保留 S8163-1017 的原始输出。

## 实践要点速览（8 条）（D17-deepen-010）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 test_impl.py` 的退出码/摘要，再决定是否修改配置或代码。记录 D17-deepen-010：对象 ipv4-cidr 主机模型实验（以太网 PHY/RJ45 链路与 RMII），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 把 RFC 791 IPv4 的适用版本、章节与本地 `python3 test_impl.py` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 ipv4-cidr，来源锚点 RFC 791 IPv4，算例/预算种子 8163 示例：帧长 11 B、CRC16=0x56F3、RSSI -63 dBm、退避 8 s、输入约 1483 token/输出约 123 token（示例单价折算 USD 0.000592）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D17-deepen-010：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D17-deepen-010：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D17-deepen-010）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D17-deepen-010）：首版按 hosts=2^(32-prefix)-2 计算且首末地址固定 +1/-1，/31 得到 0 个主机、/32…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8163 示例：帧长 11 B、CRC16=0x56F3、RSSI -63 dBm、退避 8 s、输入约 1483 token/输出约 123 token（示例单价折算 USD 0.000592） 记录。边界记录（D17-deepen-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D17-deepen-010）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-deepen-010）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | IPv4 CIDR 子网/广播/可用主机计算主机模型；领域 TCP/IP / IPv4 子网；记录 D17-deepen-010 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 25 行、删除 5 行（hunks=3）；涉及源码/测试合计 51 行 |
| 测试结果 | 修复前 1/7 通过（rc=1）；修复后 7/7 通过（rc=0）；尾行 `PASS 7/7` |
| 耗时（墙钟） | 修复前 36.17 ms；修复后 43.16 ms；合计 79.33 ms（本机实测） |
| Token/费用口径 | 输入估算 107 token、输出估算 248 token，按示例单价折算 USD 0.00033；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版按 hosts=2^(32-prefix)-2 计算且首末地址固定 +1/-1，/31 得到 0 个主机、/32 得到 -1，未按 RFC 3021 处理点对点与单主机前缀。修复：/24 常规：network=ip&mask、broadcast=network\|~mask、first/last 取中间；/31 两点皆可用、/32 单主机；前缀 0–32，非法 IP/前缀抛 ValueError。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-deepen-010） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/ipv4-cidr`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-deepen-010）

```text
PASS 1/7
```

### 修复后输出尾行（D17-deepen-010）

```text
PASS 7/7
```

### 关键代码与 diff 摘要（D17-deepen-010）

```diff
--- before

+++ after

@@ -1,5 +1,22 @@

+def _fmt(v):
+    return ".".join(str((v >> s) & 0xFF) for s in (24, 16, 8, 0))
+
 def run(cidr):
-    ip, p = cidr.split("/")
-    p = int(p)
-    o = [int(x) for x in ip.split(".")]
+    if not isinstance(cidr, str) or cidr.count("/") != 1:
+        raise ValueError("cidr")
+    ip, ps = cidr.split("/")
+    try:
+        p = int(ps)
+    except ValueError:
```

## 常见误区（D17-deepen-010）

- **误区 1：** 把「首版按 hosts=2^(32-prefix)-2 计算且首末地址固定 +1/-1，/31 得到 0…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-deepen-010）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-010）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 791 IPv4 的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D17-deepen-010）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-deepen-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-deepen-010）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-deepen-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8163 示例：帧长 11 B、CRC16=0x56F3、RSSI -63 dBm、退避 8 s、输入约 1483 token/输出约 123 token（示例单价折算 USD 0.000592） 仅作口径说明，上板需仪器与环境记录（D17-deepen-010）。纠正：首版按 hosts=2^(32-prefix)-2 计算且首末地址固定 +1/-1，/31 得到 0 个主机、/32 得到 -1…（记录 D17-deepen-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-deepen-010）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-010）。

## 交付前自查（D17-deepen-010）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-deepen-010）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-deepen-010）
- [ ] diff 仅包含必要改动且可逐行解释（D17-deepen-010）
- [ ] 耗时/token 估算口径与页内字段一致（D17-deepen-010）
- [ ] 明确标注 host-model 非开发板实测（D17-deepen-010）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-deepen-010）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-deepen-010）
- [ ] 已核对 RFC 791 IPv4 的适用版本/章节并标注来源（D17-deepen-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-deepen-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-deepen-010）

## 相关页面（D17-deepen-010）

- 基础页：[r05-010-mac-classify.md](r05-010-mac-classify.md)
- 同模块关联：[r05-deepen-005-udp-checksum.md](r05-deepen-005-udp-checksum.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与口径核对（D17-deepen-010）

以下来源用于「IPv4 CIDR 子网/广播/可用主机计算主机模型」 口径核对（记录 D17-deepen-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-010）
- RFC 3021 31 位前缀：[https://www.rfc-editor.org/rfc/rfc3021.html](https://www.rfc-editor.org/rfc/rfc3021.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-010）
- RFC 1918 私有 IPv4 地址：[https://www.rfc-editor.org/rfc/rfc1918.html](https://www.rfc-editor.org/rfc/rfc1918.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-010）

---

**上一篇**：[NFC NDEF TLV 长短长度解析主机模型](./r05-deepen-009-ndef-tlv.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-001-d17-boundary-clamp](./r06-001-d17-boundary-clamp.md)

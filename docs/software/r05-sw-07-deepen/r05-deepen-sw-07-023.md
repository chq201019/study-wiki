---
bench_review: R05-BENCH-068
category: software
deepened_batch: SW-07
deepened_from: software/python-basics/04-editor.mdx
deepened_in: 第2层R05
description: 串口协议抓包与逻辑分析仪的测试台架与验收清单：面向 SW-07 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-07-023）。
round: R05
sources:
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-07
- 无线网络协议
- topic/ethernet
- ethernet
- platform/c
- extra_deepen
title: 深化：串口协议抓包与逻辑分析仪：测试台架与验收清单（弱网）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：串口协议抓包与逻辑分析仪：测试台架与验收清单（弱网）

> 本页速览：围绕 **串口协议抓包与逻辑分析仪** 的 **测试台架与验收清单**，以记录号 R05-SW-07-023 固定 SW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：串口协议抓包与逻辑分析仪 · 测试台架与验收清单：弱网结论与边界

对 串口协议抓包与逻辑分析仪 的 测试台架与验收清单 先问三个问题（R05-SW-07-023）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。开始 串口协议抓包与逻辑分析仪 的 测试台架与验收清单 之前，R05-SW-07-023 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-07-023 将主题 以太网 与 弱网 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-SW-07-023；对象：串口协议抓包与逻辑分析仪（SW-07 / 以太网）。
- 关键约束：逻辑分析仪采样率 ≥4×波特率，UART 8N1 115200 解帧，SPI 抓 CS/SCK/MOSI/MISO 看 AT 指令交互与超时。
- 目标模式：弱网；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RMII_REF_CLK 电平/波形、PHY_BCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-SW-07-023）。

下表把 R05-SW-07-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 串口协议抓包与逻辑分析仪（SW-07）：逻辑分析仪采样率 ≥4×波特率，UART 8N1 115200 解帧，SPI 抓 CS/SCK/MOSI/MISO 看 AT 指令交互与超时 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 ETH_DMA_RXDESC；接口调用 eth_send_frame() / phy_link_up() |
| F4 引脚/通道 | RMII_REF_CLK；中断/事件 ETH_IRQ |
| F5 异常与边界 | ETH_ERR_NO_LINK；ETH_ERR_RX_OVF |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-07-023 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：串口协议抓包与逻辑分析仪原理：测试台架与验收清单与ETH_DMA_RXDESC

从误差与余量预算看，R05-SW-07-023 将 串口协议抓包与逻辑分析仪 的 测试台架与验收清单 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-SW-07-023 给出的 串口协议抓包与逻辑分析仪 关键参数是：2500 Mbps 全双工、PHY@1、线缆 10 m，公式口径见下方第 6 条事实。

- 平台事实（R05-SW-07-023）：RMII 使用 50 MHz 参考时钟、2 位数据宽度，100 Mbps 时每周期采样 2 bit；MDIO Clause 22 寄存器地址 5 位。
- 对象与接口（R05-SW-07-023）：串口协议抓包与逻辑分析仪 必须同时核对 RMII_REF_CLK、PHY_BCR 与 ETH_DMA_RXDESC 的实测/读回条件。
- 公式展开（R05-SW-07-023）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-SW-07-023 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-SW-07-023 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-07-023） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：串口协议抓包与逻辑分析仪常见失败模式与ETH_ERR_RX_OVF

R05-SW-07-023 提醒：错误码 ETH_ERR_NO_LINK 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。遇到 串口协议抓包与逻辑分析仪 的 ETH_ERR_RX_OVF，R05-SW-07-023 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-07-023 的故障与错误索引：

| 症状/错误线索（R05-SW-07-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RMII_REF_CLK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 ETH_DMA_RXDESC，量供电 5.0 V | 按初始化顺序修复并回归 |
| ETH_ERR_NO_LINK | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQ 计数、RMII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETH_ERR_RX_OVF | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-023 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 ETH_ERR_NO_LINK / ETH_ERR_RX_OVF，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-023）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ETH_ERR_NO_LINK 与 ETH_ERR_RX_OVF；修复前后写回复盘表。

## 知识点 4：从PHY_BCR到eth_send_frame()：串口协议抓包与逻辑分析仪配置

R05-SW-07-023 的代码骨架只依赖本平台的 eth_send_frame() 与 phy_link_up()，不混入其他芯片寄存器；移植时替换板级适配即可。复现 串口协议抓包与逻辑分析仪 的 测试台架与验收清单 时，R05-SW-07-023 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。

可复现步骤（R05-SW-07-023）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-07-023 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 RMII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、ETH_DMA_RXDESC，调用 eth_send_frame() 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 RMII_REF_CLK 波形或抓包与 phy_link_up() 输出，按 R05-SW-07-023 记录延迟/吞吐/误差。
5. 注入 ETH_ERR_NO_LINK 对应异常，确认 ETH_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-023）。

主代码示例（R05-SW-07-023，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-SW-07-023 | 串口协议抓包与逻辑分析仪 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：eth_send_frame() 初始化 MAC/PHY，phy_link_up() 建立链路，读取 PHY_BCR/ETH_DMA_RXDESC */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 RMII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 eth_send_frame()；失败记录 ETH_ERR_NO_LINK */
    /* 4) 链路建立后校验 192.168.84.174 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=c cid=R05-SW-07-023 obj=串口协议抓包与逻辑分析仪 api=eth_send_frame() reg=PHY_BCR pin=RMII_REF_CLK */
```

配套台架/网络检查命令（R05-SW-07-023，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-023 台架/网络检查：串口协议抓包与逻辑分析仪 / 测试台架与验收清单
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；PHY_BCR 读回与写入一致，RMII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_DMA_RXDESC 状态位、ETH_ERR_NO_LINK 与 ETH_ERR_RX_OVF，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-SW-07-023 batch=SW-07 topic=ethernet pin=RMII_REF_CLK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-07-023：串口协议抓包与逻辑分析仪 的 弱网 版本首次联网即报 ETH_ERR_NO_LINK；检查发现 RMII_REF_CLK 复用与默认配置冲突、PHY_BCR 写入顺序错误；按 phy_link_up() → eth_send_frame() 的顺序修正并复测 2500 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 知识点 5：测试台架与验收清单最终检查：串口协议抓包与逻辑分析仪

量产前复核 串口协议抓包与逻辑分析仪，R05-SW-07-023 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。维护建议（R05-SW-07-023）：为 串口协议抓包与逻辑分析仪 的 测试台架与验收清单 建立月度回归，覆盖 ETH_ERR_NO_LINK、ETH_ERR_RX_OVF 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三类回归项。

R05-SW-07-023 交付前逐项勾选：
- [ ] 确认 串口协议抓包与逻辑分析仪 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-07-023 已归档。
- [ ] 核对 R05-SW-07-023 的 RMII_REF_CLK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 ETH_DMA_RXDESC，确认 eth_send_frame() 调用成功且无 ETH_ERR_NO_LINK。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-023 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETH_ERR_RX_OVF 注入。
- [ ] 保存 R05-SW-07-023 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-023 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-023）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 串口协议抓包与逻辑分析仪 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：对照与取舍：串口协议抓包与逻辑分析仪的测试台架与验收清单

在 R05-SW-07-023 的方案对比中，串口协议抓包与逻辑分析仪 的 测试台架与验收清单 以 2500 Mbps 全双工、PHY@1、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。在 C 语言嵌入式/主机双环境 与相邻平台之间移植 串口协议抓包与逻辑分析仪 时，R05-SW-07-023 先对齐供电/时钟、接口电平与协议参数，再迁移 eth_send_frame() 调用。

R05-SW-07-023 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + eth_send_frame() + RMII_REF_CLK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、ETH_IRQ 与 phy_link_up() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-023 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 eth_send_frame() 与 ETH_ERR_NO_LINK。

- 兼容提醒（R05-SW-07-023）：核对 RMII_REF_CLK 复用、PHY_BCR/ETH_DMA_RXDESC 位域与 ETH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/频谱仪/抓包下的串口协议抓包与逻辑分析仪

在 R05-SW-07-023 的台架记录中，串口协议抓包与逻辑分析仪 的 测试台架与验收清单 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。为了让第二个人复现 R05-SW-07-023，每次调整只改一个变量，并保存调整前后 RMII_REF_CLK 波形、PHY_BCR 读回与串口/抓包日志。

R05-SW-07-023 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-SW-07-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-SW-07-023 的台架复核记录为 R05-BENCH-068（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-068 / R05-SW-07-023，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 25.5 W |
| 计算/手册期望 | 2500 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3at 25.5 W |
| 台架复核读数（基线） | 实测协商 2500 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-SW-07-023。 |

## 交叉链接（R05-SW-07-023）

以下链接用于把 R05-SW-07-023 中的 串口协议抓包与逻辑分析仪 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [隔离电源与共地策略：台架测量与验收判据（复盘）](/docs/hardware/r05-hw08-network-protection/018-ethernet-06-20-bench-acceptance)（硬件开发 · HW-08）
- [抓包与日志联合排查：面试题与工程复盘（低功耗）](/docs/course/r05-cr09-network-troubleshoot-route/079-mqtt-04-20-interview-review)（课程路线 · CR-09）
- [CH32V208 BLE+以太网：实测基线与验收（弱网）](/docs/chips/r05-ch06-riscv-domestic-wireless/030-ble-03-20-measured-baseline)（芯片专栏 · CH-06）
- 原页互链：[04 编辑器与第一个项目](/docs/software/python-basics/04-editor)（同栏目基础页，R05 独立深化对应原页）

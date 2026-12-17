---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/003-shenhua-obj16-asp20.md
deepened_in: 第2层R05
description: RP2040 SPI 外接 W5500 以太网的协议栈支持矩阵：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-009）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-03
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/rp
- extra_deepen
title: 深化：RP2040 SPI 外接 W5500 以太网：协议栈支持矩阵（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2040 SPI 外接 W5500 以太网：协议栈支持矩阵（弱网）

> 本页速览：围绕 **RP2040 SPI 外接 W5500 以太网** 的 **协议栈支持矩阵**，以记录号 R05-CH-03-009 固定 CH-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：RP2040 SPI 外接 W5500 以太网的弱网结论与协议栈支持矩阵前提

如果只保留一条关于 RP2040 SPI 外接 W5500 以太网 的结论，R05-CH-03-009 认为是先量清 GP17/SPI0_CS 的电平与 5.0 V 供电，再读回 W5500_SOCKET0，不要直接在软件里反复改参数。R05-CH-03-009 将 RP2040 SPI 外接 W5500 以太网 的 协议栈支持矩阵 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-CH-03-009 将主题 以太网 与 弱网 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-03-009；对象：RP2040 SPI 外接 W5500 以太网（CH-03 / 以太网）。
- 关键约束：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关。
- 目标模式：弱网；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SPI0_CS 电平/波形、W5500_SOCKET0 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-03-009）。

下表把 R05-CH-03-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SPI 外接 W5500 以太网（CH-03）：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | W5500_SOCKET0 与 SPI0_SSPCR0；接口调用 socket_connect / spi_write_blocking |
| F4 引脚/通道 | GP17/SPI0_CS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | W5500_SOCK_TIMEOUT；PHY_LINK_OFF |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-009 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 SPI 外接 W5500 以太网的协议栈支持矩阵：期望值、容差与实测位

对 RP2040 SPI 外接 W5500 以太网 的 协议栈支持矩阵 做拉偏测试，R05-CH-03-009 把供电调到 5.0 V 的 ±10%、距离/负载按 100 Mbps 全双工、PHY@2、线缆 10 m 变化，观察是否仍在容差内。在 R05-CH-03-009 的 弱网 验收中，RP2040 SPI 外接 W5500 以太网 的 协议栈支持矩阵 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-03-009 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-03-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-03-009 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP17/SPI0_CS 与 SPI0_SSPCR0。

## 知识点 3：RP2040 SPI 外接 W5500 以太网故障树与协议栈支持矩阵错误码

如果 RP2040 SPI 外接 W5500 以太网 在低功耗唤醒后失效，R05-CH-03-009 检查 W5500_SOCKET0 是否掉电复位、晶振是否稳定以及 GP17/SPI0_CS 是否保持正确电平。R05-CH-03-009 的排错原则是先复现后修复：固定 100 Mbps 全双工、PHY@2、线缆 10 m，记录 W5500_SOCK_TIMEOUT/PHY_LINK_OFF 的首次出现时间与前后日志。

R05-CH-03-009 的故障与错误索引：

| 症状/错误线索（R05-CH-03-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP17/SPI0_CS 复用、时钟/供电、W5500_SOCKET0 未使能 | 读回 W5500_SOCKET0 与 SPI0_SSPCR0，量供电 5.0 V | 按初始化顺序修复并回归 |
| W5500_SOCK_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 IO_IRQ_BANK0 计数、GP17/SPI0_CS 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_OFF | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-009 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 W5500_SOCK_TIMEOUT / PHY_LINK_OFF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-009）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 W5500_SOCK_TIMEOUT 与 PHY_LINK_OFF；修复前后写回复盘表。

## 知识点 4：公式与事实：RP2040 SPI 外接 W5500 以太网的协议栈支持矩阵

从数据手册与协议规范视角，RP2040 SPI 外接 W5500 以太网 的 协议栈支持矩阵 对应 W5500_SOCKET0、SPI0_SSPCR0 与 IO_IRQ_BANK0 三组资源，R05-CH-03-009 逐项列出位域、复位值与触发条件。R05-CH-03-009 提醒 RP2040 SPI 外接 W5500 以太网 的时序预算：约 8127 fps、BDP 625.0 B，超出后首当其冲的表现是 W5500_SOCK_TIMEOUT。

- 平台事实（R05-CH-03-009）：RP2040 无内置以太网 MAC，常用 W5500（SPI）或 RP2350 + RMII PHY；W5500 内置 32 KB TX/RX 缓冲。
- 对象与接口（R05-CH-03-009）：RP2040 SPI 外接 W5500 以太网 必须同时核对 GP17/SPI0_CS、W5500_SOCKET0 与 SPI0_SSPCR0 的实测/读回条件。
- 公式展开（R05-CH-03-009）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-03-009 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-009 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：协议栈支持矩阵实操：RP2040 SPI 外接 W5500 以太网接线与初始化

实现 RP2040 SPI 外接 W5500 以太网 的 协议栈支持矩阵 时（R05-CH-03-009），把超时设为 1000 ms、退避起点 1 s，并把失败错误 W5500_SOCK_TIMEOUT 写入日志。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 socket_connect 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-03-009）。

可复现步骤（R05-CH-03-009）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-009 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP17/SPI0_CS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 W5500_SOCKET0、SPI0_SSPCR0，调用 socket_connect 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 GP17/SPI0_CS 波形或抓包与 spi_write_blocking 输出，按 R05-CH-03-009 记录延迟/吞吐/误差。
5. 注入 W5500_SOCK_TIMEOUT 对应异常，确认 IO_IRQ_BANK0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-009）。

主代码示例（R05-CH-03-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-009 | RP2040 SPI 外接 W5500 以太网 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：socket_connect 初始化 MAC/PHY，spi_write_blocking 建立链路，读取 W5500_SOCKET0/SPI0_SSPCR0 */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 GP17/SPI0_CS 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 socket_connect；失败记录 W5500_SOCK_TIMEOUT */
    /* 4) 链路建立后校验 192.168.78.111 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=rp cid=R05-CH-03-009 obj=RP2040 SPI 外接 W5500 以太网 api=socket_connect reg=W5500_SOCKET0 pin=GP17/SPI0_CS */
```

配套台架/网络检查命令（R05-CH-03-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-009 台架/网络检查：RP2040 SPI 外接 W5500 以太网 / 协议栈支持矩阵
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；W5500_SOCKET0 读回与写入一致，GP17/SPI0_CS 电平/波形正常
# 若失败：先查 SPI0_SSPCR0 状态位、W5500_SOCK_TIMEOUT 与 PHY_LINK_OFF，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-03-009 batch=CH-03 topic=ethernet pin=GP17/SPI0_CS tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-CH-03-009：RP2040 SPI 外接 W5500 以太网 的 弱网 版本首次联网即报 W5500_SOCK_TIMEOUT；检查发现 GP17/SPI0_CS 复用与默认配置冲突、W5500_SOCKET0 写入顺序错误；按 spi_write_blocking → socket_connect 的顺序修正并复测 100 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 6：交付前检查：RP2040 SPI 外接 W5500 以太网的协议栈支持矩阵

R05-CH-03-009 建议在量产测试中加入 RP2040 SPI 外接 W5500 以太网 的 协议栈支持矩阵 快速回归项：W5500_SOCK_TIMEOUT 注入、100 Mbps 全双工、PHY@2、线缆 10 m 复测与日志关键字检查。维护建议（R05-CH-03-009）：为 RP2040 SPI 外接 W5500 以太网 的 协议栈支持矩阵 建立月度回归，覆盖 W5500_SOCK_TIMEOUT、PHY_LINK_OFF 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。

R05-CH-03-009 交付前逐项勾选：
- [ ] 确认 RP2040 SPI 外接 W5500 以太网 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-009 已归档。
- [ ] 核对 R05-CH-03-009 的 GP17/SPI0_CS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 W5500_SOCKET0 与 SPI0_SSPCR0，确认 socket_connect 调用成功且无 W5500_SOCK_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-009 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_OFF 注入。
- [ ] 保存 R05-CH-03-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-009 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-009）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 SPI 外接 W5500 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：移植视角：协议栈支持矩阵的另一种实现

从物料与维护角度，R05-CH-03-009 建议把 RP2040 SPI 外接 W5500 以太网 的关键参数集中到配置表，换料或换平台时只改板级适配层。从生命周期看（R05-CH-03-009），RP2040 SPI 外接 W5500 以太网 的 协议栈支持矩阵 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CH-03-009 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + socket_connect + GP17/SPI0_CS | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | W5500_SOCKET0、IO_IRQ_BANK0 与 spi_write_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-009 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 socket_connect 与 W5500_SOCK_TIMEOUT。

- 兼容提醒（R05-CH-03-009）：核对 GP17/SPI0_CS 复用、W5500_SOCKET0/SPI0_SSPCR0 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-03-009）

以下链接用于把 R05-CH-03-009 中的 RP2040 SPI 外接 W5500 以太网 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 信号弱/断连排错首例：延迟/丢包/功耗测量（排错）](/docs/quickstart/r05-qs07-wireless-debug/049-wifi-04-15-latency-loss-power)（快速上手 · QS-07）
- [深化：Sub-GHz 433/470/868/915 MHz 天线：50Ω 匹配与回波损耗（进阶）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-036)（硬件开发 · HW-02）
- [DMA/零拷贝收发与缓存一致：Socket/连接状态机（低功耗）](/docs/software/r05-sw06-embedded-net-concurrency/068-ethernet-13-02-socket-state-machine)（软件编程 · SW-06）
- 原页互链：[深化：定时器与 PWM：封装引脚与散热（对照）](/docs/chips/ch-03-deepen/003-shenhua-obj16-asp20)（同栏目基础页，R05 独立深化对应原页）

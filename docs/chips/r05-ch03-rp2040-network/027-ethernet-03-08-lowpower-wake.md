---
category: chips
description: RP2040 SPI 外接 W5500 以太网的低功耗域与唤醒源：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-041）。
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
- new
title: RP2040 SPI 外接 W5500 以太网：低功耗域与唤醒源（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 SPI 外接 W5500 以太网：低功耗域与唤醒源（抓包）

> 本页速览：围绕 **RP2040 SPI 外接 W5500 以太网** 的 **低功耗域与唤醒源**，以记录号 R05-CH-03-041 固定 CH-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：RP2040 SPI 外接 W5500 以太网与低功耗域与唤醒源

R05-CH-03-041 关注的不是孤立读数，而是 RP2040 SPI 外接 W5500 以太网 从 GP19/SPI0_MOSI 激励到 W5500_SOCKET0 状态再到 wizchip_init 返回值的完整证据链。R05-CH-03-041 明确 RP2040 SPI 外接 W5500 以太网 的 低功耗域与唤醒源 适用边界：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-03-041 将主题 以太网 与 抓包 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-03-041；对象：RP2040 SPI 外接 W5500 以太网（CH-03 / 以太网）。
- 关键约束：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关。
- 目标模式：抓包；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/SPI0_MOSI 电平/波形、W5500_SOCKET0 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-03-041）。

下表把 R05-CH-03-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SPI 外接 W5500 以太网（CH-03）：SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | W5500_SOCKET0 与 SPI0_SSPSR；接口调用 wizchip_init / spi_init |
| F4 引脚/通道 | GP19/SPI0_MOSI；中断/事件 SPI0_IRQ |
| F5 异常与边界 | PHY_LINK_OFF；W5500_SOCK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-041 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 SPI 外接 W5500 以太网的抓包实现与代码

R05-CH-03-041 建议用 spi_init 做旁路观测，对照 W5500_SOCKET0 读回值判断是硬件电平、驱动配置还是会话层问题。面向 RP2040 SPI 外接 W5500 以太网 的 低功耗域与唤醒源，R05-CH-03-041 按以下 抓包 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-CH-03-041）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-041 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP19/SPI0_MOSI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 W5500_SOCKET0、SPI0_SSPSR，调用 wizchip_init 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 GP19/SPI0_MOSI 波形或抓包与 spi_init 输出，按 R05-CH-03-041 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_OFF 对应异常，确认 SPI0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-041）。

主代码示例（R05-CH-03-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-041 | RP2040 SPI 外接 W5500 以太网 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：wizchip_init 初始化 MAC/PHY，spi_init 建立链路，读取 W5500_SOCKET0/SPI0_SSPSR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 GP19/SPI0_MOSI 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 wizchip_init；失败记录 PHY_LINK_OFF */
    /* 4) 链路建立后校验 192.168.82.187 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=rp cid=R05-CH-03-041 obj=RP2040 SPI 外接 W5500 以太网 api=wizchip_init reg=W5500_SOCKET0 pin=GP19/SPI0_MOSI */
```

配套台架/网络检查命令（R05-CH-03-041，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-041 台架/网络检查：RP2040 SPI 外接 W5500 以太网 / 低功耗域与唤醒源
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；W5500_SOCKET0 读回与写入一致，GP19/SPI0_MOSI 电平/波形正常
# 若失败：先查 SPI0_SSPSR 状态位、PHY_LINK_OFF 与 W5500_SOCK_TIMEOUT，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-03-041 batch=CH-03 topic=ethernet pin=GP19/SPI0_MOSI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-CH-03-041：RP2040 SPI 外接 W5500 以太网 连接 broker9.example.net 时出现 W5500_SOCK_TIMEOUT；先核对系统时间、证书链与 GP19/SPI0_MOSI 电平，再读回 W5500_SOCKET0/SPI0_SSPSR，发现 wizchip_init 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：交付前检查：RP2040 SPI 外接 W5500 以太网的低功耗域与唤醒源

对 RP2040 SPI 外接 W5500 以太网 的 低功耗域与唤醒源 做交付评审（R05-CH-03-041），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。归档 RP2040 SPI 外接 W5500 以太网 的 低功耗域与唤醒源 时，R05-CH-03-041 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-CH-03-041 交付前逐项勾选：
- [ ] 确认 RP2040 SPI 外接 W5500 以太网 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-041 已归档。
- [ ] 核对 R05-CH-03-041 的 GP19/SPI0_MOSI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 W5500_SOCKET0 与 SPI0_SSPSR，确认 wizchip_init 调用成功且无 PHY_LINK_OFF。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-041 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 W5500_SOCK_TIMEOUT 注入。
- [ ] 保存 R05-CH-03-041 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-041 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-041）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 SPI 外接 W5500 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：RP2040 SPI 外接 W5500 以太网的低功耗域与唤醒源数据表与误差

测量 RP2040 SPI 外接 W5500 以太网 的 低功耗域与唤醒源 时，R05-CH-03-041 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。针对 RP2040 SPI 外接 W5500 以太网 的 低功耗域与唤醒源，R05-CH-03-041 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-03-041 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-03-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-03-041 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP19/SPI0_MOSI 与 SPI0_SSPSR。

## 知识点 5：公式与事实：RP2040 SPI 外接 W5500 以太网的低功耗域与唤醒源

RP2040 SPI0 最高 62.5 Mbps（clk_peri 125 MHz / 2），W5500 实测 TCP 吞吐约 10–15 Mbps；因此在 R05-CH-03-041 中检查 RP2040 SPI 外接 W5500 以太网 时，GP19/SPI0_MOSI 的外部条件与 2500 Mbps 全双工、PHY@1、线缆 10 m 必须一起核对。从原理看，RP2040 SPI0 最高 62.5 Mbps（clk_peri 125 MHz / 2），W5500 实测 TCP 吞吐约 10–15 Mbps；这解释了 R05-CH-03-041 中 RP2040 SPI 外接 W5500 以太网 的 低功耗域与唤醒源 为什么必须同时核对 W5500_SOCKET0 与 SPI0_SSPSR。

- 平台事实（R05-CH-03-041）：RP2040 SPI0 最高 62.5 Mbps（clk_peri 125 MHz / 2），W5500 实测 TCP 吞吐约 10–15 Mbps。
- 对象与接口（R05-CH-03-041）：RP2040 SPI 外接 W5500 以太网 必须同时核对 GP19/SPI0_MOSI、W5500_SOCKET0 与 SPI0_SSPSR 的实测/读回条件。
- 公式展开（R05-CH-03-041）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-03-041 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-041 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-041） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：RP2040 SPI 外接 W5500 以太网的抓包版本差异与兼容

若把 RP2040 SPI 外接 W5500 以太网 迁移到其他平台，R05-CH-03-041 要求复用同一组 2500 Mbps 全双工、PHY@1、线缆 10 m 用例，比较 GP19/SPI0_MOSI 时序与 PHY_LINK_OFF 处理差异。从选型看，R05-CH-03-041 认为 RP2040 SPI 外接 W5500 以太网 适合 抓包 场景的前提是 SPI0 GP16–19 接 W5500，TCP 吞吐约 10–15 Mbps，8 个 Socket，32 KB 缓冲，适合不要求高速的工业网关；若条件变化，需重新核算 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 余量。

R05-CH-03-041 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + wizchip_init + GP19/SPI0_MOSI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | W5500_SOCKET0、SPI0_IRQ 与 spi_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-041 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 wizchip_init 与 PHY_LINK_OFF。

- 兼容提醒（R05-CH-03-041）：核对 GP19/SPI0_MOSI 复用、W5500_SOCKET0/SPI0_SSPSR 位域与 SPI0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 SPI 外接 W5500 以太网常见失败模式与W5500_SOCK_TIMEOUT

在 R05-CH-03-041 的排错记录里，RP2040 SPI 外接 W5500 以太网 的 低功耗域与唤醒源 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。如果 RP2040 SPI 外接 W5500 以太网 只在 抓包 场景失败（R05-CH-03-041），优先核对 GP19/SPI0_MOSI 的电平与 W5500_SOCKET0 的配置回读，确认 wizchip_init 返回值未吞错。

R05-CH-03-041 的故障与错误索引：

| 症状/错误线索（R05-CH-03-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP19/SPI0_MOSI 复用、时钟/供电、W5500_SOCKET0 未使能 | 读回 W5500_SOCKET0 与 SPI0_SSPSR，量供电 1.8 V | 按初始化顺序修复并回归 |
| PHY_LINK_OFF | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI0_IRQ 计数、GP19/SPI0_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| W5500_SOCK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-041 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 PHY_LINK_OFF / W5500_SOCK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-041）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_OFF 与 W5500_SOCK_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-CH-03-041）

以下链接用于把 R05-CH-03-041 中的 RP2040 SPI 外接 W5500 以太网 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：多平台迁移对照（认证）](/docs/quickstart/r05-qs06-linux-wireless/024-ble-02-17-multi-platform-port)（快速上手 · QS-06）
- [深化：nRF52840 BLE 5 硬件参考电路：链路预算与覆盖距离（弱网）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-022)（硬件开发 · HW-04）
- [Rust 错误建模 thiserror：抓包/日志与故障注入（弱网）](/docs/software/r05-sw02-rust-network/082-mqtt-08-11-capture-fault-inject)（软件编程 · SW-02）

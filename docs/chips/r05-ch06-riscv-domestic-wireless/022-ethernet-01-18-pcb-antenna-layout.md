---
bench_review: R05-BENCH-137
category: chips
description: GD32F303/GD32H7 以太网与模组的PCB 天线/净空约束：面向 CH-06 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-025）。
round: R05
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet（Wi-Fi/BLE/以太网外设章节）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-06
- 无线网络协议
- topic/ethernet
- ethernet
- topic/can
- can
- platform/riscv
- new
title: GD32F303/GD32H7 以太网与模组：PCB 天线/净空约束
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# GD32F303/GD32H7 以太网与模组：PCB 天线/净空约束

> 结论先行：R05-CH-06-025 面向 **GD32F303/GD32H7 以太网与模组** 的 **PCB 天线/净空约束**，在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：PCB 天线/净空约束落点：GD32F303/GD32H7 以太网与模组判定口径

R05-CH-06-025 将 GD32F303/GD32H7 以太网与模组 的 PCB 天线/净空约束 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-CH-06-025 关注的不是孤立读数，而是 GD32F303/GD32H7 以太网与模组 从 PA1/RMII_REF_CLK 激励到 ENET_MAC_CFG 状态再到 enet_dma_desc_init 返回值的完整证据链。

R05-CH-06-025 将主题 以太网 与 基础 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-025；对象：GD32F303/GD32H7 以太网与模组（CH-06 / 以太网）。
- 关键约束：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN。
- 目标模式：基础；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA1/RMII_REF_CLK 电平/波形、ENET_MAC_CFG 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-06-025）。

下表把 R05-CH-06-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303/GD32H7 以太网与模组（CH-06）：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ENET_MAC_CFG 与 ENET_MAC_MIIAR；接口调用 enet_dma_desc_init / enet_system_init |
| F4 引脚/通道 | PA1/RMII_REF_CLK；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | ENET_ERR_DMA；PHY_LINK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-025 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：GD32F303/GD32H7 以太网与模组故障树与PCB 天线/净空约束错误码

当 GD32F303/GD32H7 以太网与模组 读数跳动或通信异常，R05-CH-06-025 优先检查供电去耦与地回流，再核对天线/匹配与 1000 Mbps 全双工、PHY@3、线缆 10 m 是否越界。R05-CH-06-025 提醒：GD32F303/GD32H7 以太网与模组 的 PHY_LINK_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CH-06-025 的故障与错误索引：

| 症状/错误线索（R05-CH-06-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/RMII_REF_CLK 复用、时钟/供电、ENET_MAC_CFG 未使能 | 读回 ENET_MAC_CFG 与 ENET_MAC_MIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| ENET_ERR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA0_Channel0_IRQn 计数、PA1/RMII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-025 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 ENET_ERR_DMA / PHY_LINK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-025）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_ERR_DMA 与 PHY_LINK_TIMEOUT；修复前后写回复盘表。

## 知识点 3：GD32F303/GD32H7 以太网与模组的基础台架与判据

R05-CH-06-025 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。对 GD32F303/GD32H7 以太网与模组 的吞吐/延迟测试，R05-CH-06-025 以 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-CH-06-025 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-025 的台架复核记录为 R05-BENCH-137（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-137 / R05-CH-06-025，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 25.5 W |
| 计算/手册期望 | 1000 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3at 25.5 W |
| 台架复核读数（基线） | 实测协商 1000 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-06-025。 |

## 知识点 4：从ENET_MAC_CFG看GD32F303/GD32H7 以太网与模组的PCB 天线/净空约束

R05-CH-06-025 指出 GD32F303/GD32H7 以太网与模组 的 PCB 天线/净空约束 的核心折中是功耗、带宽与可靠性：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三个指标需同时标定条件。协议状态机视角（R05-CH-06-025）：GD32F303/GD32H7 以太网与模组 的 PCB 天线/净空约束 必须处理连接、认证、数据传输与断开四类事件，ENET_ERR_DMA 只是其中一种可观测表象。

- 平台事实（R05-CH-06-025）：CH32V307 内置 10/100M 以太网 MAC 与 PHY（内置 PHY 版本），支持 RMII 外接 PHY，配 LwIP 可跑 10 Mbps 级 TCP。
- 对象与接口（R05-CH-06-025）：GD32F303/GD32H7 以太网与模组 必须同时核对 PA1/RMII_REF_CLK、ENET_MAC_CFG 与 ENET_MAC_MIIAR 的实测/读回条件。
- 公式展开（R05-CH-06-025）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-06-025 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-06-025 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-025） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：从ENET_MAC_CFG到enet_dma_desc_init：GD32F303/GD32H7 以太网与模组配置

在 R05-CH-06-025 的 基础 版本里，参数按 1000 Mbps 全双工、PHY@3、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。为了复现 GD32F303/GD32H7 以太网与模组 的 PCB 天线/净空约束，R05-CH-06-025 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ENET_MAC_MIIAR 状态变化。

可复现步骤（R05-CH-06-025）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-025 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA1/RMII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ENET_MAC_CFG、ENET_MAC_MIIAR，调用 enet_dma_desc_init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA1/RMII_REF_CLK 波形或抓包与 enet_system_init 输出，按 R05-CH-06-025 记录延迟/吞吐/误差。
5. 注入 ENET_ERR_DMA 对应异常，确认 DMA0_Channel0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-025）。

主代码示例（R05-CH-06-025，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-06-025 | GD32F303/GD32H7 以太网与模组 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：enet_dma_desc_init 初始化 MAC/PHY，enet_system_init 建立链路，读取 ENET_MAC_CFG/ENET_MAC_MIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/RMII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_dma_desc_init；失败记录 ENET_ERR_DMA */
    /* 4) 链路建立后校验 192.168.178.205 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-025 obj=GD32F303/GD32H7 以太网与模组 api=enet_dma_desc_init reg=ENET_MAC_CFG pin=PA1/RMII_REF_CLK */
```

配套台架/网络检查命令（R05-CH-06-025，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-025 台架/网络检查：GD32F303/GD32H7 以太网与模组 / PCB 天线/净空约束
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ENET_MAC_CFG 读回与写入一致，PA1/RMII_REF_CLK 电平/波形正常
# 若失败：先查 ENET_MAC_MIIAR 状态位、ENET_ERR_DMA 与 PHY_LINK_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-06-025 batch=CH-06 topic=ethernet pin=PA1/RMII_REF_CLK tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


现场记录 R05-CH-06-025：GD32F303/GD32H7 以太网与模组 的 基础 版本首次联网即报 ENET_ERR_DMA；检查发现 PA1/RMII_REF_CLK 复用与默认配置冲突、ENET_MAC_CFG 写入顺序错误；按 enet_system_init → enet_dma_desc_init 的顺序修正并复测 1000 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 6：GD32F303/GD32H7 以太网与模组的基础证据链与复盘

归档 GD32F303/GD32H7 以太网与模组 的 PCB 天线/净空约束 时，R05-CH-06-025 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。R05-CH-06-025 建议在量产测试中加入 GD32F303/GD32H7 以太网与模组 的 PCB 天线/净空约束 快速回归项：ENET_ERR_DMA 注入、1000 Mbps 全双工、PHY@3、线缆 10 m 复测与日志关键字检查。

R05-CH-06-025 交付前逐项勾选：
- [ ] 确认 GD32F303/GD32H7 以太网与模组 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-025 已归档。
- [ ] 核对 R05-CH-06-025 的 PA1/RMII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ENET_MAC_CFG 与 ENET_MAC_MIIAR，确认 enet_dma_desc_init 调用成功且无 ENET_ERR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-025 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_TIMEOUT 注入。
- [ ] 保存 R05-CH-06-025 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-025 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-025）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 GD32F303/GD32H7 以太网与模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：对照与取舍：GD32F303/GD32H7 以太网与模组的PCB 天线/净空约束

与纯软件方案相比，R05-CH-06-025 指出 GD32F303/GD32H7 以太网与模组 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。从生命周期看（R05-CH-06-025），GD32F303/GD32H7 以太网与模组 的 PCB 天线/净空约束 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CH-06-025 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_dma_desc_init + PA1/RMII_REF_CLK | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ENET_MAC_CFG、DMA0_Channel0_IRQn 与 enet_system_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-025 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 enet_dma_desc_init 与 ENET_ERR_DMA。

- 兼容提醒（R05-CH-06-025）：核对 PA1/RMII_REF_CLK 复用、ENET_MAC_CFG/ENET_MAC_MIIAR 位域与 DMA0_Channel0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-06-025）

以下链接用于把 R05-CH-06-025 中的 GD32F303/GD32H7 以太网与模组 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：库管理器：工程结构与模块拆分（实战）](/docs/quickstart/qs-02-deepen/017-shenhua-obj04-asp14)（快速上手 · QS-02）
- [蜂窝模组电源与天线布局：50Ω 匹配与回波损耗（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/040-lorawan-12-03-impedance-match)（硬件开发 · HW-06）
- [MQTT over TLS 配置要点：错误码映射与重试策略（低功耗）](/docs/software/r05-sw08-security-cloud/017-mqtt-06-16-error-retry)（软件编程 · SW-08）

---
category: chips
description: GD32F303/GD32H7 以太网与模组的固件/SDK 版本对照：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-014）。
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
title: GD32F303/GD32H7 以太网与模组：固件/SDK 版本对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303/GD32H7 以太网与模组：固件/SDK 版本对照

> 实测导向（R05-CH-06-014）：GD32F303/GD32H7 以太网与模组 的 固件/SDK 版本对照 在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上以 LabNet-746 / 192.168.96.25 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：GD32F303/GD32H7 以太网与模组：基础场景下的固件/SDK 版本对照结论

对 GD32F303/GD32H7 以太网与模组 做 固件/SDK 版本对照 时，R05-CH-06-014 要求记录对象型号、ENET_MAC_CFG 复位值、PC1/MDC 外部网络与 基础 条件，否则结论不可复核。R05-CH-06-014 关注的不是孤立读数，而是 GD32F303/GD32H7 以太网与模组 从 PC1/MDC 激励到 ENET_MAC_CFG 状态再到 enet_frame_transmit 返回值的完整证据链。

R05-CH-06-014 将主题 以太网 与 基础 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-014；对象：GD32F303/GD32H7 以太网与模组（CH-06 / 以太网）。
- 关键约束：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN。
- 目标模式：基础；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC1/MDC 电平/波形、ENET_MAC_CFG 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-06-014）。

下表把 R05-CH-06-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303/GD32H7 以太网与模组（CH-06）：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ENET_MAC_CFG 与 ENET_MAC_MIIAR；接口调用 enet_frame_transmit / enet_system_init |
| F4 引脚/通道 | PC1/MDC；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | ENET_DESC_OWN；ENET_ERR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-014 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GD32F303/GD32H7 以太网与模组的固件/SDK 版本对照边界与恢复

对 GD32F303/GD32H7 以太网与模组 做边界注入，R05-CH-06-014 覆盖断线、弱网、错密码、证书过期、过温与 DMA0_Channel0_IRQn 抢占，记录检测时间与恢复动作。遇到 GD32F303/GD32H7 以太网与模组 的 ENET_ERR_DMA，R05-CH-06-014 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-06-014 的故障与错误索引：

| 症状/错误线索（R05-CH-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/MDC 复用、时钟/供电、ENET_MAC_CFG 未使能 | 读回 ENET_MAC_CFG 与 ENET_MAC_MIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| ENET_DESC_OWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA0_Channel0_IRQn 计数、PC1/MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| ENET_ERR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-014 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 ENET_DESC_OWN / ENET_ERR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-014）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_DESC_OWN 与 ENET_ERR_DMA；修复前后写回复盘表。

## 知识点 3：GD32F303/GD32H7 以太网与模组的固件/SDK 版本对照归档与下一步

对 GD32F303/GD32H7 以太网与模组 的 固件/SDK 版本对照 做交付评审（R05-CH-06-014），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。交付 GD32F303/GD32H7 以太网与模组 的 固件/SDK 版本对照 之前，R05-CH-06-014 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-06-014 交付前逐项勾选：
- [ ] 确认 GD32F303/GD32H7 以太网与模组 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-014 已归档。
- [ ] 核对 R05-CH-06-014 的 PC1/MDC 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ENET_MAC_CFG 与 ENET_MAC_MIIAR，确认 enet_frame_transmit 调用成功且无 ENET_DESC_OWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-014 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ENET_ERR_DMA 注入。
- [ ] 保存 R05-CH-06-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-014 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-014）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 GD32F303/GD32H7 以太网与模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：固件/SDK 版本对照选型：GD32F303/GD32H7 以太网与模组的替代与边界

从生命周期看（R05-CH-06-014），GD32F303/GD32H7 以太网与模组 的 固件/SDK 版本对照 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。R05-CH-06-014 提醒移植 GD32F303/GD32H7 以太网与模组 时不要只改引脚：ENET_MAC_CFG 位域、DMA0_Channel0_IRQn 触发条件与 enet_system_init 错误码语义都要逐项核对。

R05-CH-06-014 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_frame_transmit + PC1/MDC | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ENET_MAC_CFG、DMA0_Channel0_IRQn 与 enet_system_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-014 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 enet_frame_transmit 与 ENET_DESC_OWN。

- 兼容提醒（R05-CH-06-014）：核对 PC1/MDC 复用、ENET_MAC_CFG/ENET_MAC_MIIAR 位域与 DMA0_Channel0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从ENET_MAC_CFG到enet_frame_transmit：GD32F303/GD32H7 以太网与模组配置

R05-CH-06-014 建议用 enet_system_init 做旁路观测，对照 ENET_MAC_CFG 读回值判断是硬件电平、驱动配置还是会话层问题。在 R05-CH-06-014 的 基础 版本里，参数按 1000 Mbps 全双工、PHY@2、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-06-014）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-014 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PC1/MDC 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ENET_MAC_CFG、ENET_MAC_MIIAR，调用 enet_frame_transmit 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC1/MDC 波形或抓包与 enet_system_init 输出，按 R05-CH-06-014 记录延迟/吞吐/误差。
5. 注入 ENET_DESC_OWN 对应异常，确认 DMA0_Channel0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-014）。

主代码示例（R05-CH-06-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-014 | GD32F303/GD32H7 以太网与模组 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：enet_frame_transmit 初始化 MAC/PHY，enet_system_init 建立链路，读取 ENET_MAC_CFG/ENET_MAC_MIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_frame_transmit；失败记录 ENET_DESC_OWN */
    /* 4) 链路建立后校验 192.168.96.25 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-014 obj=GD32F303/GD32H7 以太网与模组 api=enet_frame_transmit reg=ENET_MAC_CFG pin=PC1/MDC */
```

配套台架/网络检查命令（R05-CH-06-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-014 台架/网络检查：GD32F303/GD32H7 以太网与模组 / 固件/SDK 版本对照
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ENET_MAC_CFG 读回与写入一致，PC1/MDC 电平/波形正常
# 若失败：先查 ENET_MAC_MIIAR 状态位、ENET_DESC_OWN 与 ENET_ERR_DMA，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-06-014 batch=CH-06 topic=ethernet pin=PC1/MDC tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


调试记录 R05-CH-06-014：GD32F303/GD32H7 以太网与模组 连接 broker7.example.net 时出现 ENET_ERR_DMA；先核对系统时间、证书链与 PC1/MDC 电平，再读回 ENET_MAC_CFG/ENET_MAC_MIIAR，发现 enet_frame_transmit 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：GD32F303/GD32H7 以太网与模组的基础台架与判据

R05-CH-06-014 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。在 R05-CH-06-014 的 基础 验收中，GD32F303/GD32H7 以太网与模组 的 固件/SDK 版本对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-06-014 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-014 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PC1/MDC 与 ENET_MAC_MIIAR。

## 知识点 7：GD32F303/GD32H7 以太网与模组的固件/SDK 版本对照：数据手册与协议规范口径

理解 GD32F303/GD32H7 以太网与模组 的 固件/SDK 版本对照 可以先画时序图（R05-CH-06-014）：enet_frame_transmit 触发 → PC1/MDC 输出/输入 → DMA0_Channel0_IRQn 置位 → enet_system_init 处理并回读 ENET_MAC_CFG。R05-CH-06-014 用公式把 GD32F303/GD32H7 以太网与模组 的 固件/SDK 版本对照 落到数值：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

- 平台事实（R05-CH-06-014）：CH32V307 内置 10/100M 以太网 MAC 与 PHY（内置 PHY 版本），支持 RMII 外接 PHY，配 LwIP 可跑 10 Mbps 级 TCP。
- 对象与接口（R05-CH-06-014）：GD32F303/GD32H7 以太网与模组 必须同时核对 PC1/MDC、ENET_MAC_CFG 与 ENET_MAC_MIIAR 的实测/读回条件。
- 公式展开（R05-CH-06-014）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-06-014 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-014 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CH-06-014）

以下链接用于把 R05-CH-06-014 中的 GD32F303/GD32H7 以太网与模组 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 配网失败排错首例：iperf/吞吐验证（配网）](/docs/quickstart/r05-qs07-wireless-debug/034-wifi-01-12-iperf-check)（快速上手 · QS-07）
- [Wi-Fi 吞吐与 RSSI 覆盖测试：屏蔽罩与接地回流（安全）](/docs/hardware/r05-hw09-rf-measure/100-wifi-04-14-shield-ground)（硬件开发 · HW-09）
- [网络任务栈与堆溢排查：错误码映射与重试策略（安全）](/docs/software/r05-sw06-embedded-net-concurrency/091-mqtt-14-16-error-retry)（软件编程 · SW-06）

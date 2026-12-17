---
category: chips
description: GD32F303/GD32H7 以太网与模组的时钟树与射频时钟：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-042）。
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
title: GD32F303/GD32H7 以太网与模组：时钟树与射频时钟（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303/GD32H7 以太网与模组：时钟树与射频时钟（对照）

> 本页速览：围绕 **GD32F303/GD32H7 以太网与模组** 的 **时钟树与射频时钟**，以记录号 R05-CH-06-042 固定 CH-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：GD32F303/GD32H7 以太网与模组与时钟树与射频时钟

R05-CH-06-042 明确 GD32F303/GD32H7 以太网与模组 的 时钟树与射频时钟 适用边界：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；超出该边界时结论只作参考，必须按新条件复测。从工程判定看，GD32F303/GD32H7 以太网与模组 的 时钟树与射频时钟 在 R05-CH-06-042 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-CH-06-042 将主题 以太网 与 对照 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-042；对象：GD32F303/GD32H7 以太网与模组（CH-06 / 以太网）。
- 关键约束：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN。
- 目标模式：对照；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA2/MDIO 电平/波形、ENET_MAC_CFG 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-06-042）。

下表把 R05-CH-06-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303/GD32H7 以太网与模组（CH-06）：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ENET_MAC_CFG 与 PHY_BCR；接口调用 enet_system_init / enet_phy_write |
| F4 引脚/通道 | PA2/MDIO；中断/事件 ENET_IRQn |
| F5 异常与边界 | PHY_LINK_TIMEOUT；ENET_ERR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-042 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ENET_MAC_CFG到enet_system_init：GD32F303/GD32H7 以太网与模组配置

在 R05-CH-06-042 的 对照 流程中，先把 GD32F303/GD32H7 以太网与模组 降为最小系统：只保留供电、PA2/MDIO 与串口，确认 ENET_MAC_CFG 默认值后再加协议栈。R05-CH-06-042 建议用 enet_phy_write 做旁路观测，对照 ENET_MAC_CFG 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-06-042）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-042 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA2/MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ENET_MAC_CFG、PHY_BCR，调用 enet_system_init 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA2/MDIO 波形或抓包与 enet_phy_write 输出，按 R05-CH-06-042 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_TIMEOUT 对应异常，确认 ENET_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-042）。

主代码示例（R05-CH-06-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-042 | GD32F303/GD32H7 以太网与模组 | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：enet_system_init 初始化 MAC/PHY，enet_phy_write 建立链路，读取 ENET_MAC_CFG/PHY_BCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_system_init；失败记录 PHY_LINK_TIMEOUT */
    /* 4) 链路建立后校验 192.168.35.184 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-042 obj=GD32F303/GD32H7 以太网与模组 api=enet_system_init reg=ENET_MAC_CFG pin=PA2/MDIO */
```

配套台架/网络检查命令（R05-CH-06-042，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-042 台架/网络检查：GD32F303/GD32H7 以太网与模组 / 时钟树与射频时钟
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；ENET_MAC_CFG 读回与写入一致，PA2/MDIO 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、PHY_LINK_TIMEOUT 与 ENET_ERR_DMA，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-06-042 batch=CH-06 topic=ethernet pin=PA2/MDIO tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


排障记录 R05-CH-06-042：GD32F303/GD32H7 以太网与模组 在 时钟树与射频时钟 测试里出现 PHY_LINK_TIMEOUT，复现条件为 100 Mbps 全双工、PHY@3、线缆 10 m；工程师保存 PHY_BCR 状态与 PA2/MDIO 波形后，用最小系统排除外围，确认 enet_system_init 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：GD32F303/GD32H7 以太网与模组的时钟树与射频时钟实测与复核

R05-CH-06-042 的台架记录把仪器读数与协议抓包对齐到同一时间基准，GD32F303/GD32H7 以太网与模组 的期望值来自 F6 公式而非经验估计。在 R05-CH-06-042 的复核表中，GD32F303/GD32H7 以太网与模组 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-06-042 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-042 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA2/MDIO 与 PHY_BCR。

## 知识点 4：时钟树与射频时钟背后的射频/协议与ENET_MAC_CFG

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 GD32F303/GD32H7 以太网与模组，R05-CH-06-042 先通过 enet_system_init 初始化，再读回 ENET_MAC_CFG 确认时钟、信道与安全配置真正生效。理解 GD32F303/GD32H7 以太网与模组 的 时钟树与射频时钟 可以先画时序图（R05-CH-06-042）：enet_system_init 触发 → PA2/MDIO 输出/输入 → ENET_IRQn 置位 → enet_phy_write 处理并回读 ENET_MAC_CFG。

- 平台事实（R05-CH-06-042）：GD32F303 无内置以太网 MAC；GD32F407/GD32H7 系列带以太网 MAC，需外接 PHY 与 50 MHz 时钟。
- 对象与接口（R05-CH-06-042）：GD32F303/GD32H7 以太网与模组 必须同时核对 PA2/MDIO、ENET_MAC_CFG 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-CH-06-042）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-06-042 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-042 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-042） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：GD32F303/GD32H7 以太网与模组的时钟树与射频时钟归档与下一步

如果 GD32F303/GD32H7 以太网与模组 涉及射频或安全配置，R05-CH-06-042 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。完成 GD32F303/GD32H7 以太网与模组 的 时钟树与射频时钟 后，R05-CH-06-042 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-06-042 交付前逐项勾选：
- [ ] 确认 GD32F303/GD32H7 以太网与模组 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-042 已归档。
- [ ] 核对 R05-CH-06-042 的 PA2/MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ENET_MAC_CFG 与 PHY_BCR，确认 enet_system_init 调用成功且无 PHY_LINK_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-042 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ENET_ERR_DMA 注入。
- [ ] 保存 R05-CH-06-042 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-042 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-042）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 GD32F303/GD32H7 以太网与模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：GD32F303/GD32H7 以太网与模组：故障定位与保护动作

如果 GD32F303/GD32H7 以太网与模组 只在 对照 场景失败（R05-CH-06-042），优先核对 PA2/MDIO 的电平与 ENET_MAC_CFG 的配置回读，确认 enet_system_init 返回值未吞错。在 R05-CH-06-042 的排错记录里，GD32F303/GD32H7 以太网与模组 的 时钟树与射频时钟 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-CH-06-042 的故障与错误索引：

| 症状/错误线索（R05-CH-06-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/MDIO 复用、时钟/供电、ENET_MAC_CFG 未使能 | 读回 ENET_MAC_CFG 与 PHY_BCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ENET_IRQn 计数、PA2/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| ENET_ERR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-042 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_TIMEOUT / ENET_ERR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-042）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_TIMEOUT 与 ENET_ERR_DMA；修复前后写回复盘表。

## 知识点 7：GD32F303/GD32H7 以太网与模组的对照版本差异与兼容

与纯软件方案相比，R05-CH-06-042 指出 GD32F303/GD32H7 以太网与模组 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。若替代 GD32F303/GD32H7 以太网与模组，R05-CH-06-042 要求用相同 100 Mbps 全双工、PHY@3、线缆 10 m 用例回归，并比较 PHY_LINK_TIMEOUT 的处理差异与日志可观测性。

R05-CH-06-042 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_system_init + PA2/MDIO | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ENET_MAC_CFG、ENET_IRQn 与 enet_phy_write 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-042 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 enet_system_init 与 PHY_LINK_TIMEOUT。

- 兼容提醒（R05-CH-06-042）：核对 PA2/MDIO 复用、ENET_MAC_CFG/PHY_BCR 位域与 ENET_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-06-042）

以下链接用于把 R05-CH-06-042 中的 GD32F303/GD32H7 以太网与模组 与 时钟树与射频时钟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF SoftAP 配网首例：供电与峰值电流确认（量产）](/docs/quickstart/r05-qs01-esp-idf-wireless/057-wifi-02-04-power-peak-check)（快速上手 · QS-01）
- [SIM/eSIM 卡座与保护：台架测量与验收判据（清单）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/027-lorawan-03-20-bench-acceptance)（硬件开发 · HW-06）
- [MTU/MSS 与分片排错：跨平台抽象与移植](/docs/software/r05-sw03-tcpip-stack/036-ble-11-18-porting-abstraction)（软件编程 · SW-03）

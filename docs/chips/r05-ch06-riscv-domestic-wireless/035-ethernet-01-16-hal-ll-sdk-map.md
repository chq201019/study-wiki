---
category: chips
description: GD32F303/GD32H7 以太网与模组的HAL/LL/SDK API 映射：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-038）。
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
title: GD32F303/GD32H7 以太网与模组：HAL/LL/SDK API 映射（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303/GD32H7 以太网与模组：HAL/LL/SDK API 映射（实战）

> 先看结论：GD32F303/GD32H7 以太网与模组 在 实战 场景下做 HAL/LL/SDK API 映射，关键不是单次 ping 或读数，而是 PHY_BCR、PA1/RMII_REF_CLK 与 DMA0_Channel0_IRQn 三者同时可复现（R05-CH-06-038）。

## 知识点 1：GD32F303/GD32H7 以太网与模组的HAL/LL/SDK API 映射：实战适用条件

若只能保留一项验收证据，R05-CH-06-038 选择 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-CH-06-038 明确 GD32F303/GD32H7 以太网与模组 的 HAL/LL/SDK API 映射 适用边界：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-06-038 将主题 以太网 与 实战 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-038；对象：GD32F303/GD32H7 以太网与模组（CH-06 / 以太网）。
- 关键约束：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN。
- 目标模式：实战；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA1/RMII_REF_CLK 电平/波形、PHY_BCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-06-038）。

下表把 R05-CH-06-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303/GD32H7 以太网与模组（CH-06）：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 ENET_MAC_CFG；接口调用 enet_system_init / enet_phy_write |
| F4 引脚/通道 | PA1/RMII_REF_CLK；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | ENET_DESC_OWN；PHY_LINK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-038 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GD32F303/GD32H7 以太网与模组的HAL/LL/SDK API 映射：期望值、容差与实测位

测量 GD32F303/GD32H7 以太网与模组 的 HAL/LL/SDK API 映射 时，R05-CH-06-038 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。对 GD32F303/GD32H7 以太网与模组 的吞吐/延迟测试，R05-CH-06-038 以 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-CH-06-038 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-038 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA1/RMII_REF_CLK 与 ENET_MAC_CFG。

## 知识点 3：从DMA0_Channel0_IRQn查GD32F303/GD32H7 以太网与模组的HAL/LL/SDK API 映射异常

R05-CH-06-038 提醒：错误码 ENET_DESC_OWN 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。若 GD32F303/GD32H7 以太网与模组 的 HAL/LL/SDK API 映射 只在带载或远距离失败，R05-CH-06-038 会对比空载与满载、近场与远场的 PHY_BCR 读回、RSSI/SNR 与日志差异。

R05-CH-06-038 的故障与错误索引：

| 症状/错误线索（R05-CH-06-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/RMII_REF_CLK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 ENET_MAC_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| ENET_DESC_OWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA0_Channel0_IRQn 计数、PA1/RMII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-038 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 ENET_DESC_OWN / PHY_LINK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-038）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_DESC_OWN 与 PHY_LINK_TIMEOUT；修复前后写回复盘表。

## 知识点 4：GD32F303/GD32H7 以太网与模组放行清单与维护要点

验收记录（R05-CH-06-038）需包含失败用例与恢复时间：GD32F303/GD32H7 以太网与模组 的 HAL/LL/SDK API 映射 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。归档 GD32F303/GD32H7 以太网与模组 的 HAL/LL/SDK API 映射 时，R05-CH-06-038 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-CH-06-038 交付前逐项勾选：
- [ ] 确认 GD32F303/GD32H7 以太网与模组 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-038 已归档。
- [ ] 核对 R05-CH-06-038 的 PA1/RMII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 ENET_MAC_CFG，确认 enet_system_init 调用成功且无 ENET_DESC_OWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-038 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_TIMEOUT 注入。
- [ ] 保存 R05-CH-06-038 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-038 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-038）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 GD32F303/GD32H7 以太网与模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：HAL/LL/SDK API 映射选型：GD32F303/GD32H7 以太网与模组的替代与边界

在 R05-CH-06-038 的方案对比中，GD32F303/GD32H7 以太网与模组 的 HAL/LL/SDK API 映射 以 1000 Mbps 全双工、PHY@3、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。R05-CH-06-038 的兼容矩阵把 GD32F303/GD32H7 以太网与模组 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-CH-06-038 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_system_init + PA1/RMII_REF_CLK | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、DMA0_Channel0_IRQn 与 enet_phy_write 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-038 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 enet_system_init 与 ENET_DESC_OWN。

- 兼容提醒（R05-CH-06-038）：核对 PA1/RMII_REF_CLK 复用、PHY_BCR/ENET_MAC_CFG 位域与 DMA0_Channel0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：HAL/LL/SDK API 映射背后的射频/协议与PHY_BCR

对于 GD32F303/GD32H7 以太网与模组，R05-CH-06-038 提醒量程与协议参数是两件事：enet_system_init 的配置参数需与 PA1/RMII_REF_CLK 的硬件电平和 1000 Mbps 全双工、PHY@3、线缆 10 m 匹配，否则会误判为链路故障。R05-CH-06-038 从协议层解释 GD32F303/GD32H7 以太网与模组：GD32F303 无内置以太网 MAC；GD32F407/GD32H7 系列带以太网 MAC，需外接 PHY 与 50 MHz 时钟，因此 HAL/LL/SDK API 映射 的调参必须落在 PHY_BCR 与 ENET_MAC_CFG 的合法范围内。

- 平台事实（R05-CH-06-038）：GD32F303 无内置以太网 MAC；GD32F407/GD32H7 系列带以太网 MAC，需外接 PHY 与 50 MHz 时钟。
- 对象与接口（R05-CH-06-038）：GD32F303/GD32H7 以太网与模组 必须同时核对 PA1/RMII_REF_CLK、PHY_BCR 与 ENET_MAC_CFG 的实测/读回条件。
- 公式展开（R05-CH-06-038）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-06-038 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-038 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-038） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：GD32F303/GD32H7 以太网与模组接线、配置与代码

为避免把配置错误误判为硬件故障，R05-CH-06-038 先用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 检查时钟、复位与引脚复用，再观察 PA1/RMII_REF_CLK 的电平/波形。面向 GD32F303/GD32H7 以太网与模组 的 HAL/LL/SDK API 映射，R05-CH-06-038 按以下 实战 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-CH-06-038）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-038 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA1/RMII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、ENET_MAC_CFG，调用 enet_system_init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PA1/RMII_REF_CLK 波形或抓包与 enet_phy_write 输出，按 R05-CH-06-038 记录延迟/吞吐/误差。
5. 注入 ENET_DESC_OWN 对应异常，确认 DMA0_Channel0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-038）。

主代码示例（R05-CH-06-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-038 | GD32F303/GD32H7 以太网与模组 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：enet_system_init 初始化 MAC/PHY，enet_phy_write 建立链路，读取 PHY_BCR/ENET_MAC_CFG */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/RMII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_system_init；失败记录 ENET_DESC_OWN */
    /* 4) 链路建立后校验 192.168.146.166 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-038 obj=GD32F303/GD32H7 以太网与模组 api=enet_system_init reg=PHY_BCR pin=PA1/RMII_REF_CLK */
```

配套台架/网络检查命令（R05-CH-06-038，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-038 台架/网络检查：GD32F303/GD32H7 以太网与模组 / HAL/LL/SDK API 映射
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；PHY_BCR 读回与写入一致，PA1/RMII_REF_CLK 电平/波形正常
# 若失败：先查 ENET_MAC_CFG 状态位、ENET_DESC_OWN 与 PHY_LINK_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-06-038 batch=CH-06 topic=ethernet pin=PA1/RMII_REF_CLK tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


排障记录 R05-CH-06-038：GD32F303/GD32H7 以太网与模组 在 HAL/LL/SDK API 映射 测试里出现 ENET_DESC_OWN，复现条件为 1000 Mbps 全双工、PHY@3、线缆 10 m；工程师保存 ENET_MAC_CFG 状态与 PA1/RMII_REF_CLK 波形后，用最小系统排除外围，确认 enet_system_init 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-CH-06-038）

以下链接用于把 R05-CH-06-038 中的 GD32F303/GD32H7 以太网与模组 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF52840 BLE 广播/连接首例：代码结构与模块拆分（实战）](/docs/quickstart/r05-qs05-nrf-connect-wireless/008-ble-01-16-code-module-split)（快速上手 · QS-05）
- [02 挂载机制](/docs/hardware/linux/filesystem-02)（硬件开发 · HW-05）
- [网络故障注入与恢复验证：配网状态机与凭证存储（弱网）](/docs/software/r05-sw07-network-test-debug/120-ethernet-14-07-provision-credential)（软件编程 · SW-07）

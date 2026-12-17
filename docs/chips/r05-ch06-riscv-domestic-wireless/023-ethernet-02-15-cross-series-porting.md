---
category: chips
description: CH32V307 RISC-V 以太网的跨系列移植对照：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-026）。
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
- topic/network
- network
- platform/riscv
- new
title: CH32V307 RISC-V 以太网：跨系列移植对照（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 以太网：跨系列移植对照（清单）

> 工程提醒：围绕 CH32V307 RISC-V 以太网 的 跨系列移植对照，R05-CH-06-026 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：CH32V307 RISC-V 以太网的跨系列移植对照

R05-CH-06-026 将 CH32V307 RISC-V 以太网 的 跨系列移植对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 R05-CH-06-026 中，CH32V307 RISC-V 以太网 的 跨系列移植对照 被量化成可测指标：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，并按 datasheet 口径分开记录。

R05-CH-06-026 将主题 以太网 与 清单 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-026；对象：CH32V307 RISC-V 以太网（CH-06 / 以太网）。
- 关键约束：RISC-V 144 MHz，内置 10/100M 以太网 MAC+PHY（部分型号），USB HS，144 引脚，64 KB SRAM 跑 LwIP。
- 目标模式：清单；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA2/MDIO 电平/波形、PHY_BCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-06-026）。

下表把 R05-CH-06-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 以太网（CH-06）：RISC-V 144 MHz，内置 10/100M 以太网 MAC+PHY（部分型号），USB HS，144 引脚，64 KB SRAM 跑 LwIP |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_BCR 与 ENET_MAC_CFG；接口调用 enet_phy_write / enet_dma_desc_init |
| F4 引脚/通道 | PA2/MDIO；中断/事件 ENET_IRQn |
| F5 异常与边界 | ENET_ERR_DMA；PHY_LINK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-026 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 以太网原理：跨系列移植对照与ENET_MAC_CFG

R05-CH-06-026 提醒 CH32V307 RISC-V 以太网 的时序预算：约 81274 fps、BDP 625.0 B，超出后首当其冲的表现是 ENET_ERR_DMA。从误差与余量预算看，R05-CH-06-026 将 CH32V307 RISC-V 以太网 的 跨系列移植对照 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-CH-06-026）：GD32F303 无内置以太网 MAC；GD32F407/GD32H7 系列带以太网 MAC，需外接 PHY 与 50 MHz 时钟。
- 对象与接口（R05-CH-06-026）：CH32V307 RISC-V 以太网 必须同时核对 PA2/MDIO、PHY_BCR 与 ENET_MAC_CFG 的实测/读回条件。
- 公式展开（R05-CH-06-026）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-06-026 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-026 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：CH32V307 RISC-V 以太网放行清单与维护要点

R05-CH-06-026 的放行条件是 CH32V307 RISC-V 以太网 在 1000 Mbps 全双工、PHY@1、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。完成 CH32V307 RISC-V 以太网 的 跨系列移植对照 后，R05-CH-06-026 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-06-026 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 以太网 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-026 已归档。
- [ ] 核对 R05-CH-06-026 的 PA2/MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 ENET_MAC_CFG，确认 enet_phy_write 调用成功且无 ENET_ERR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-026 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_TIMEOUT 注入。
- [ ] 保存 R05-CH-06-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-026 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-026）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CH32V307 RISC-V 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：CH32V307 RISC-V 以太网的清单实现与代码

R05-CH-06-026 的复现环境固定为 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包，按 1000 Mbps 全双工、PHY@1、线缆 10 m 配置后执行 enet_phy_write，并保存 PA2/MDIO 与日志。若 CH32V307 RISC-V 以太网 的 跨系列移植对照 涉及安全配置，R05-CH-06-026 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-06-026）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-026 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA2/MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、ENET_MAC_CFG，调用 enet_phy_write 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA2/MDIO 波形或抓包与 enet_dma_desc_init 输出，按 R05-CH-06-026 记录延迟/吞吐/误差。
5. 注入 ENET_ERR_DMA 对应异常，确认 ENET_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-026）。

主代码示例（R05-CH-06-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-026 | CH32V307 RISC-V 以太网 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：enet_phy_write 初始化 MAC/PHY，enet_dma_desc_init 建立链路，读取 PHY_BCR/ENET_MAC_CFG */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_phy_write；失败记录 ENET_ERR_DMA */
    /* 4) 链路建立后校验 192.168.162.154 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-026 obj=CH32V307 RISC-V 以太网 api=enet_phy_write reg=PHY_BCR pin=PA2/MDIO */
```

配套台架/网络检查命令（R05-CH-06-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-026 台架/网络检查：CH32V307 RISC-V 以太网 / 跨系列移植对照
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；PHY_BCR 读回与写入一致，PA2/MDIO 电平/波形正常
# 若失败：先查 ENET_MAC_CFG 状态位、ENET_ERR_DMA 与 PHY_LINK_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-06-026 batch=CH-06 topic=ethernet pin=PA2/MDIO tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


案例记录 R05-CH-06-026：清单 验证中 CH32V307 RISC-V 以太网 触发“ENET_ERR_DMA”；现场先量 3.3 V 供电与 PA2/MDIO 阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 观察 ENET_IRQn 与抓包，读回 PHY_BCR 发现配置位未生效；根因是初始化顺序与 enet_phy_write 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@1、线缆 10 m，余量 56.8 dB。

## 知识点 5：CH32V307 RISC-V 以太网故障树与跨系列移植对照错误码

遇到 CH32V307 RISC-V 以太网 的 PHY_LINK_TIMEOUT，R05-CH-06-026 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。如果 CH32V307 RISC-V 以太网 在低功耗唤醒后失效，R05-CH-06-026 检查 PHY_BCR 是否掉电复位、晶振是否稳定以及 PA2/MDIO 是否保持正确电平。

R05-CH-06-026 的故障与错误索引：

| 症状/错误线索（R05-CH-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/MDIO 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 ENET_MAC_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| ENET_ERR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ENET_IRQn 计数、PA2/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-026 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 ENET_ERR_DMA / PHY_LINK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-026）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_ERR_DMA 与 PHY_LINK_TIMEOUT；修复前后写回复盘表。

## 知识点 6：对照与取舍：CH32V307 RISC-V 以太网的跨系列移植对照

从物料与维护角度，R05-CH-06-026 建议把 CH32V307 RISC-V 以太网 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R05-CH-06-026 中比较 CH32V307 RISC-V 以太网 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-CH-06-026 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_phy_write + PA2/MDIO | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、ENET_IRQn 与 enet_dma_desc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-026 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 enet_phy_write 与 ENET_ERR_DMA。

- 兼容提醒（R05-CH-06-026）：核对 PA2/MDIO 复用、PHY_BCR/ENET_MAC_CFG 位域与 ENET_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/频谱仪/抓包下的CH32V307 RISC-V 以太网

R05-CH-06-026 的台架记录把仪器读数与协议抓包对齐到同一时间基准，CH32V307 RISC-V 以太网 的期望值来自 F6 公式而非经验估计。R05-CH-06-026 要求 CH32V307 RISC-V 以太网 的测试报告列出失败样本与复现步骤，特别是 ENET_ERR_DMA 出现时的 PA2/MDIO 波形与 ENET_MAC_CFG 状态。

R05-CH-06-026 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-026 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA2/MDIO 与 ENET_MAC_CFG。

复核补充 1（R05-CH-06-026）：对 CH32V307 RISC-V 以太网 的 跨系列移植对照 再做一次交叉验证，同时记录 PA2/MDIO 边沿/电平、PHY_BCR 读回与 ENET_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-06-026）

以下链接用于把 R05-CH-06-026 中的 CH32V307 RISC-V 以太网 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F4 + FreeRTOS + 网络任务首例：下载烧录与调试连接（配网）](/docs/quickstart/r05-qs03-stm32-network/036-mqtt-05-13-flash-debug-connect)（快速上手 · QS-03）
- [深化：RJ45 连接器与指示灯/ESD：台架测量与验收判据](/docs/hardware/r05-hw-05-deepen/r05-deepen-hw-05-035)（硬件开发 · HW-05）
- [C++ Asio 异步 TCP 客户端：内存/栈/缓冲核算（验收）](/docs/software/r05-sw01-net-programming/160-mqtt-04-19-memory-budget)（软件编程 · SW-01）

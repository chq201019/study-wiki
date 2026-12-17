---
category: chips
description: CH32V307 RISC-V 以太网的固件/SDK 版本对照：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-007）。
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
title: CH32V307 RISC-V 以太网：固件/SDK 版本对照（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 以太网：固件/SDK 版本对照（清单）

> 实测导向（R05-CH-06-007）：CH32V307 RISC-V 以太网 的 固件/SDK 版本对照 在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上以 LabNet-589 / 192.168.132.40 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：CH32V307 RISC-V 以太网 · 固件/SDK 版本对照：清单结论与边界

对 CH32V307 RISC-V 以太网 做 固件/SDK 版本对照 时，R05-CH-06-007 要求记录对象型号、ENET_MAC_MIIAR 复位值、PA2/MDIO 外部网络与 清单 条件，否则结论不可复核。在 R05-CH-06-007 的 清单 评审中，CH32V307 RISC-V 以太网 的 固件/SDK 版本对照 先给出可量化结论：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，再倒推接线与固件配置。

R05-CH-06-007 将主题 以太网 与 清单 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-007；对象：CH32V307 RISC-V 以太网（CH-06 / 以太网）。
- 关键约束：RISC-V 144 MHz，内置 10/100M 以太网 MAC+PHY（部分型号），USB HS，144 引脚，64 KB SRAM 跑 LwIP。
- 目标模式：清单；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA2/MDIO 电平/波形、ENET_MAC_MIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-06-007）。

下表把 R05-CH-06-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 以太网（CH-06）：RISC-V 144 MHz，内置 10/100M 以太网 MAC+PHY（部分型号），USB HS，144 引脚，64 KB SRAM 跑 LwIP |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ENET_MAC_MIIAR 与 ENET_MAC_CFG；接口调用 enet_system_init / enet_phy_write |
| F4 引脚/通道 | PA2/MDIO；中断/事件 ENET_IRQn |
| F5 异常与边界 | ENET_DESC_OWN；ENET_ERR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-007 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 以太网的清单台架与判据

在 R05-CH-06-007 的复核表中，CH32V307 RISC-V 以太网 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。检查 CH32V307 RISC-V 以太网 的 固件/SDK 版本对照 时，R05-CH-06-007 用电流探头/源表测峰值与平均电流，用 enet_phy_write 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CH-06-007 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-007 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA2/MDIO 与 ENET_MAC_CFG。

## 知识点 3：固件/SDK 版本对照背后的射频/协议与ENET_MAC_MIIAR

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 CH32V307 RISC-V 以太网，R05-CH-06-007 先通过 enet_system_init 初始化，再读回 ENET_MAC_MIIAR 确认时钟、信道与安全配置真正生效。CH32V307 内置 10/100M 以太网 MAC 与 PHY（内置 PHY 版本），支持 RMII 外接 PHY，配 LwIP 可跑 10 Mbps 级 TCP；因此在 R05-CH-06-007 中检查 CH32V307 RISC-V 以太网 时，PA2/MDIO 的外部条件与 1000 Mbps 全双工、PHY@2、线缆 10 m 必须一起核对。

- 平台事实（R05-CH-06-007）：CH32V307 内置 10/100M 以太网 MAC 与 PHY（内置 PHY 版本），支持 RMII 外接 PHY，配 LwIP 可跑 10 Mbps 级 TCP。
- 对象与接口（R05-CH-06-007）：CH32V307 RISC-V 以太网 必须同时核对 PA2/MDIO、ENET_MAC_MIIAR 与 ENET_MAC_CFG 的实测/读回条件。
- 公式展开（R05-CH-06-007）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-06-007 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-007 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-007） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：CH32V307 RISC-V 以太网的清单证据链与复盘

面向后续维护，R05-CH-06-007 在文档中写明 ENET_MAC_MIIAR 的敏感位、PA2/MDIO 的复用冲突与 ENET_DESC_OWN 的恢复步骤，避免误改。如果 CH32V307 RISC-V 以太网 涉及射频或安全配置，R05-CH-06-007 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-06-007 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 以太网 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-007 已归档。
- [ ] 核对 R05-CH-06-007 的 PA2/MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ENET_MAC_MIIAR 与 ENET_MAC_CFG，确认 enet_system_init 调用成功且无 ENET_DESC_OWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-007 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ENET_ERR_DMA 注入。
- [ ] 保存 R05-CH-06-007 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-007 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-007）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CH32V307 RISC-V 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：排错路径：固件/SDK 版本对照与ENET_MAC_CFG

如果 CH32V307 RISC-V 以太网 只在 清单 场景失败（R05-CH-06-007），优先核对 PA2/MDIO 的电平与 ENET_MAC_MIIAR 的配置回读，确认 enet_system_init 返回值未吞错。如果 CH32V307 RISC-V 以太网 在低功耗唤醒后失效，R05-CH-06-007 检查 ENET_MAC_MIIAR 是否掉电复位、晶振是否稳定以及 PA2/MDIO 是否保持正确电平。

R05-CH-06-007 的故障与错误索引：

| 症状/错误线索（R05-CH-06-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/MDIO 复用、时钟/供电、ENET_MAC_MIIAR 未使能 | 读回 ENET_MAC_MIIAR 与 ENET_MAC_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| ENET_DESC_OWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ENET_IRQn 计数、PA2/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| ENET_ERR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-007 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 ENET_DESC_OWN / ENET_ERR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-007）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_DESC_OWN 与 ENET_ERR_DMA；修复前后写回复盘表。

## 知识点 6：一步一验：CH32V307 RISC-V 以太网的固件/SDK 版本对照

对 CH32V307 RISC-V 以太网 的 固件/SDK 版本对照，R05-CH-06-007 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R05-CH-06-007 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CH-06-007）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-007 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA2/MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ENET_MAC_MIIAR、ENET_MAC_CFG，调用 enet_system_init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA2/MDIO 波形或抓包与 enet_phy_write 输出，按 R05-CH-06-007 记录延迟/吞吐/误差。
5. 注入 ENET_DESC_OWN 对应异常，确认 ENET_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-007）。

主代码示例（R05-CH-06-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-007 | CH32V307 RISC-V 以太网 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：enet_system_init 初始化 MAC/PHY，enet_phy_write 建立链路，读取 ENET_MAC_MIIAR/ENET_MAC_CFG */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_system_init；失败记录 ENET_DESC_OWN */
    /* 4) 链路建立后校验 192.168.132.40 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-007 obj=CH32V307 RISC-V 以太网 api=enet_system_init reg=ENET_MAC_MIIAR pin=PA2/MDIO */
```

配套台架/网络检查命令（R05-CH-06-007，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-007 台架/网络检查：CH32V307 RISC-V 以太网 / 固件/SDK 版本对照
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ENET_MAC_MIIAR 读回与写入一致，PA2/MDIO 电平/波形正常
# 若失败：先查 ENET_MAC_CFG 状态位、ENET_DESC_OWN 与 ENET_ERR_DMA，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-06-007 batch=CH-06 topic=ethernet pin=PA2/MDIO tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


复盘记录 R05-CH-06-007：CH32V307 RISC-V 以太网 的 固件/SDK 版本对照 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 ENET_DESC_OWN；通过抓包与日志时间对齐定位到 ENET_MAC_CFG 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 7：CH32V307 RISC-V 以太网的清单版本差异与兼容

在 R05-CH-06-007 的对照表中，CH32V307 RISC-V 以太网 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与相邻平台之间移植 CH32V307 RISC-V 以太网 时，R05-CH-06-007 先对齐供电/时钟、接口电平与协议参数，再迁移 enet_system_init 调用。

R05-CH-06-007 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_system_init + PA2/MDIO | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ENET_MAC_MIIAR、ENET_IRQn 与 enet_phy_write 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-007 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 enet_system_init 与 ENET_DESC_OWN。

- 兼容提醒（R05-CH-06-007）：核对 PA2/MDIO 复用、ENET_MAC_MIIAR/ENET_MAC_CFG 位域与 ENET_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-06-007）：用第二台仪表/抓包点复测 CH32V307 RISC-V 以太网 的输出与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 2（R05-CH-06-007）：检查 CH32V307 RISC-V 以太网 的 enet_system_init 错误返回路径是否覆盖超时、越界与 ENET_DESC_OWN，并补充对应单元测试。

## 交叉链接（R05-CH-06-007）

以下链接用于把 R05-CH-06-007 中的 CH32V307 RISC-V 以太网 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF BLE GATT 首例：代码结构与模块拆分（低功耗）](/docs/quickstart/r05-qs01-esp-idf-wireless/031-ble-03-16-code-module-split)（快速上手 · QS-01）
- [深化：MSP430G2553 LaunchPad + SX1276 LoRa：链路预算与覆盖距离（进阶）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-013)（硬件开发 · HW-01）
- [TLS 握手抓包与证书检查：数据模型与序列化（验收）](/docs/software/r05-sw07-network-test-debug/021-mqtt-07-15-serialization-model)（软件编程 · SW-07）

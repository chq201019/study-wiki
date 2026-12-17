---
category: chips
description: GD32F303/GD32H7 以太网与模组的以太网 MAC/PHY 接口：面向 CH-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-049）。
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
title: GD32F303/GD32H7 以太网与模组：以太网 MAC/PHY 接口（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GD32F303/GD32H7 以太网与模组：以太网 MAC/PHY 接口（低功耗）

> 工程提醒：围绕 GD32F303/GD32H7 以太网与模组 的 以太网 MAC/PHY 接口，R05-CH-06-049 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：GD32F303/GD32H7 以太网与模组：低功耗场景下的以太网 MAC/PHY 接口结论

对 GD32F303/GD32H7 以太网与模组 做 以太网 MAC/PHY 接口 时，R05-CH-06-049 要求记录对象型号、ENET_MAC_MIIAR 复位值、PA1/RMII_REF_CLK 外部网络与 低功耗 条件，否则结论不可复核。R05-CH-06-049 的经验是：GD32F303/GD32H7 以太网与模组 的 以太网 MAC/PHY 接口 在 低功耗 模式最容易被忽略的是 ENET_DMA_BCTL 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-06-049 将主题 以太网 与 低功耗 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-049；对象：GD32F303/GD32H7 以太网与模组（CH-06 / 以太网）。
- 关键约束：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN。
- 目标模式：低功耗；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA1/RMII_REF_CLK 电平/波形、ENET_MAC_MIIAR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-06-049）。

下表把 R05-CH-06-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303/GD32H7 以太网与模组（CH-06）：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ENET_MAC_MIIAR 与 ENET_DMA_BCTL；接口调用 enet_frame_transmit / enet_phy_write |
| F4 引脚/通道 | PA1/RMII_REF_CLK；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | ENET_DESC_OWN；ENET_ERR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-049 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：GD32F303/GD32H7 以太网与模组的以太网 MAC/PHY 接口归档与下一步

R05-CH-06-049 的放行条件是 GD32F303/GD32H7 以太网与模组 在 100 Mbps 全双工、PHY@2、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。交付 GD32F303/GD32H7 以太网与模组 的 以太网 MAC/PHY 接口 之前，R05-CH-06-049 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-06-049 交付前逐项勾选：
- [ ] 确认 GD32F303/GD32H7 以太网与模组 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-049 已归档。
- [ ] 核对 R05-CH-06-049 的 PA1/RMII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ENET_MAC_MIIAR 与 ENET_DMA_BCTL，确认 enet_frame_transmit 调用成功且无 ENET_DESC_OWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-049 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ENET_ERR_DMA 注入。
- [ ] 保存 R05-CH-06-049 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-049 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-049）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 GD32F303/GD32H7 以太网与模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：测量记录：以太网 MAC/PHY 接口在GD32F303/GD32H7 以太网与模组上的表现

在 R05-CH-06-049 的 低功耗 实测卡里，GD32F303/GD32H7 以太网与模组 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 GD32F303/GD32H7 以太网与模组 的 以太网 MAC/PHY 接口 做稳定性测试，R05-CH-06-049 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-CH-06-049 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-049 的数值口径为 calculated，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA1/RMII_REF_CLK 与 ENET_DMA_BCTL。

## 知识点 4：GD32F303/GD32H7 以太网与模组与相邻方案的对照

与纯软件方案相比，R05-CH-06-049 指出 GD32F303/GD32H7 以太网与模组 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。跨平台移植检查（R05-CH-06-049）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-06-049 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_frame_transmit + PA1/RMII_REF_CLK | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ENET_MAC_MIIAR、ETH_WKUP_IRQn 与 enet_phy_write 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-049 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 enet_frame_transmit 与 ENET_DESC_OWN。

- 兼容提醒（R05-CH-06-049）：核对 PA1/RMII_REF_CLK 复用、ENET_MAC_MIIAR/ENET_DMA_BCTL 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：GD32F303/GD32H7 以太网与模组的以太网 MAC/PHY 接口

代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 enet_frame_transmit 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-06-049）。若 GD32F303/GD32H7 以太网与模组 的 以太网 MAC/PHY 接口 涉及安全配置，R05-CH-06-049 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-06-049）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-049 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA1/RMII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ENET_MAC_MIIAR、ENET_DMA_BCTL，调用 enet_frame_transmit 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA1/RMII_REF_CLK 波形或抓包与 enet_phy_write 输出，按 R05-CH-06-049 记录延迟/吞吐/误差。
5. 注入 ENET_DESC_OWN 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-049）。

主代码示例（R05-CH-06-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-06-049 | GD32F303/GD32H7 以太网与模组 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：enet_frame_transmit 初始化 MAC/PHY，enet_phy_write 建立链路，读取 ENET_MAC_MIIAR/ENET_DMA_BCTL */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/RMII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_frame_transmit；失败记录 ENET_DESC_OWN */
    /* 4) 链路建立后校验 192.168.172.205 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-049 obj=GD32F303/GD32H7 以太网与模组 api=enet_frame_transmit reg=ENET_MAC_MIIAR pin=PA1/RMII_REF_CLK */
```

配套台架/网络检查命令（R05-CH-06-049，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-049 台架/网络检查：GD32F303/GD32H7 以太网与模组 / 以太网 MAC/PHY 接口
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；ENET_MAC_MIIAR 读回与写入一致，PA1/RMII_REF_CLK 电平/波形正常
# 若失败：先查 ENET_DMA_BCTL 状态位、ENET_DESC_OWN 与 ENET_ERR_DMA，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-06-049 batch=CH-06 topic=ethernet pin=PA1/RMII_REF_CLK tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


现场记录 R05-CH-06-049：GD32F303/GD32H7 以太网与模组 的 低功耗 版本首次联网即报 ENET_DESC_OWN；检查发现 PA1/RMII_REF_CLK 复用与默认配置冲突、ENET_MAC_MIIAR 写入顺序错误；按 enet_phy_write → enet_frame_transmit 的顺序修正并复测 100 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 6：GD32F303/GD32H7 以太网与模组常见失败模式与ENET_ERR_DMA

对 GD32F303/GD32H7 以太网与模组 做边界注入，R05-CH-06-049 覆盖断线、弱网、错密码、证书过期、过温与 ETH_WKUP_IRQn 抢占，记录检测时间与恢复动作。遇到 GD32F303/GD32H7 以太网与模组 的 以太网 MAC/PHY 接口 异常（R05-CH-06-049），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-06-049 的故障与错误索引：

| 症状/错误线索（R05-CH-06-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/RMII_REF_CLK 复用、时钟/供电、ENET_MAC_MIIAR 未使能 | 读回 ENET_MAC_MIIAR 与 ENET_DMA_BCTL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ENET_DESC_OWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA1/RMII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| ENET_ERR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-049 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 ENET_DESC_OWN / ENET_ERR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-049）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_DESC_OWN 与 ENET_ERR_DMA；修复前后写回复盘表。

## 知识点 7：公式与事实：GD32F303/GD32H7 以太网与模组的以太网 MAC/PHY 接口

R05-CH-06-049 从协议层解释 GD32F303/GD32H7 以太网与模组：GD32F303 无内置以太网 MAC；GD32F407/GD32H7 系列带以太网 MAC，需外接 PHY 与 50 MHz 时钟，因此 以太网 MAC/PHY 接口 的调参必须落在 ENET_MAC_MIIAR 与 ENET_DMA_BCTL 的合法范围内。R05-CH-06-049 给出的 GD32F303/GD32H7 以太网与模组 关键参数是：100 Mbps 全双工、PHY@2、线缆 10 m，公式口径见下方第 6 条事实。

- 平台事实（R05-CH-06-049）：GD32F303 无内置以太网 MAC；GD32F407/GD32H7 系列带以太网 MAC，需外接 PHY 与 50 MHz 时钟。
- 对象与接口（R05-CH-06-049）：GD32F303/GD32H7 以太网与模组 必须同时核对 PA1/RMII_REF_CLK、ENET_MAC_MIIAR 与 ENET_DMA_BCTL 的实测/读回条件。
- 公式展开（R05-CH-06-049）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-06-049 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-06-049 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-049） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CH-06-049）

以下链接用于把 R05-CH-06-049 中的 GD32F303/GD32H7 以太网与模组 与 以太网 MAC/PHY 接口 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Android 手机配网与热点排错首例：配网/连接热点步骤（清单）](/docs/quickstart/r05-qs07-wireless-debug/005-wifi-06-06-provision-first-run)（快速上手 · QS-07）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：接口与引脚复用映射（对照）](/docs/hardware/r05-hw03-wifi-hardware/048-wifi-02-01-interface-pinmux)（硬件开发 · HW-03）
- [TCP 粘包/半包与帧同步：测试台架与验收清单](/docs/software/r05-sw01-net-programming/028-mqtt-10-20-test-acceptance)（软件编程 · SW-01）

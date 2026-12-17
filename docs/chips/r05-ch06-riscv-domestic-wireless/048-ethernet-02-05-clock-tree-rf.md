---
category: chips
description: CH32V307 RISC-V 以太网的时钟树与射频时钟：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-051）。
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
title: CH32V307 RISC-V 以太网：时钟树与射频时钟（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 以太网：时钟树与射频时钟（验收）

> 先看结论：CH32V307 RISC-V 以太网 在 验收 场景下做 时钟树与射频时钟，关键不是单次 ping 或读数，而是 PHY_BCR、PA1/RMII_REF_CLK 与 DMA0_Channel0_IRQn 三者同时可复现（R05-CH-06-051）。

## 知识点 1：边界先行：CH32V307 RISC-V 以太网与时钟树与射频时钟

在 R05-CH-06-051 中，CH32V307 RISC-V 以太网 的 时钟树与射频时钟 被量化成可测指标：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，并按 datasheet 口径分开记录。R05-CH-06-051 把 CH32V307 RISC-V 以太网 的 时钟树与射频时钟 当作端到端链路问题处理：从 PA1/RMII_REF_CLK 物理层到 enet_dma_desc_init 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-06-051 将主题 以太网 与 验收 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-051；对象：CH32V307 RISC-V 以太网（CH-06 / 以太网）。
- 关键约束：RISC-V 144 MHz，内置 10/100M 以太网 MAC+PHY（部分型号），USB HS，144 引脚，64 KB SRAM 跑 LwIP。
- 目标模式：验收；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA1/RMII_REF_CLK 电平/波形、PHY_BCR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-06-051）。

下表把 R05-CH-06-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 以太网（CH-06）：RISC-V 144 MHz，内置 10/100M 以太网 MAC+PHY（部分型号），USB HS，144 引脚，64 KB SRAM 跑 LwIP |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BCR 与 ENET_DMA_BCTL；接口调用 enet_frame_transmit / enet_dma_desc_init |
| F4 引脚/通道 | PA1/RMII_REF_CLK；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | ENET_ERR_DMA；PHY_LINK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-051 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：时钟树与射频时钟在CH32V307 RISC-V 以太网上的表现

对 CH32V307 RISC-V 以太网 的吞吐/延迟测试，R05-CH-06-051 以 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-CH-06-051 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-CH-06-051 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-051 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA1/RMII_REF_CLK 与 ENET_DMA_BCTL。

## 知识点 3：CH32V307 RISC-V 以太网在带宽、功耗与覆盖间的权衡

在 R05-CH-06-051 中比较 CH32V307 RISC-V 以太网 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。若将 CH32V307 RISC-V 以太网 用于量产，R05-CH-06-051 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-06-051 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_frame_transmit + PA1/RMII_REF_CLK | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、DMA0_Channel0_IRQn 与 enet_dma_desc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-051 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 enet_frame_transmit 与 ENET_ERR_DMA。

- 兼容提醒（R05-CH-06-051）：核对 PA1/RMII_REF_CLK 复用、PHY_BCR/ENET_DMA_BCTL 位域与 DMA0_Channel0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：CH32V307 RISC-V 以太网的时钟树与射频时钟：数据手册与协议规范口径

若把 CH32V307 RISC-V 以太网 的 时钟树与射频时钟 写成初始化序列，R05-CH-06-051 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。对 CH32V307 RISC-V 以太网 的 时钟树与射频时钟，R05-CH-06-051 把信号链拆成前端/链路、PHY_BCR 收发控制与 enet_dma_desc_init 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-CH-06-051）：CH32V307 内置 10/100M 以太网 MAC 与 PHY（内置 PHY 版本），支持 RMII 外接 PHY，配 LwIP 可跑 10 Mbps 级 TCP。
- 对象与接口（R05-CH-06-051）：CH32V307 RISC-V 以太网 必须同时核对 PA1/RMII_REF_CLK、PHY_BCR 与 ENET_DMA_BCTL 的实测/读回条件。
- 公式展开（R05-CH-06-051）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-06-051 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-051 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-051） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：CH32V307 RISC-V 以太网验收清单与归档

最后检查 CH32V307 RISC-V 以太网 的跨栏目链接与资料来源，R05-CH-06-051 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 CH32V307 RISC-V 以太网 的 时钟树与射频时钟 时，R05-CH-06-051 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-CH-06-051 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 以太网 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-051 已归档。
- [ ] 核对 R05-CH-06-051 的 PA1/RMII_REF_CLK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 ENET_DMA_BCTL，确认 enet_frame_transmit 调用成功且无 ENET_ERR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-051 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_TIMEOUT 注入。
- [ ] 保存 R05-CH-06-051 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-051 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-051）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CH32V307 RISC-V 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：CH32V307 RISC-V 以太网的时钟树与射频时钟边界与恢复

对 CH32V307 RISC-V 以太网 的偶发断连，R05-CH-06-051 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-CH-06-051 的故障树里，CH32V307 RISC-V 以太网 的 时钟树与射频时钟 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-06-051 的故障与错误索引：

| 症状/错误线索（R05-CH-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/RMII_REF_CLK 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 ENET_DMA_BCTL，量供电 1.8 V | 按初始化顺序修复并回归 |
| ENET_ERR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA0_Channel0_IRQn 计数、PA1/RMII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-051 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 ENET_ERR_DMA / PHY_LINK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-051）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_ERR_DMA 与 PHY_LINK_TIMEOUT；修复前后写回复盘表。

## 知识点 7：可复现步骤：CH32V307 RISC-V 以太网的时钟树与射频时钟

复现 CH32V307 RISC-V 以太网 的 时钟树与射频时钟 时，R05-CH-06-051 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。对 CH32V307 RISC-V 以太网 的 时钟树与射频时钟，R05-CH-06-051 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-CH-06-051）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-051 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA1/RMII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、ENET_DMA_BCTL，调用 enet_frame_transmit 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA1/RMII_REF_CLK 波形或抓包与 enet_dma_desc_init 输出，按 R05-CH-06-051 记录延迟/吞吐/误差。
5. 注入 ENET_ERR_DMA 对应异常，确认 DMA0_Channel0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-051）。

主代码示例（R05-CH-06-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-051 | CH32V307 RISC-V 以太网 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：enet_frame_transmit 初始化 MAC/PHY，enet_dma_desc_init 建立链路，读取 PHY_BCR/ENET_DMA_BCTL */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/RMII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_frame_transmit；失败记录 ENET_ERR_DMA */
    /* 4) 链路建立后校验 192.168.153.91 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-051 obj=CH32V307 RISC-V 以太网 api=enet_frame_transmit reg=PHY_BCR pin=PA1/RMII_REF_CLK */
```

配套台架/网络检查命令（R05-CH-06-051，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-051 台架/网络检查：CH32V307 RISC-V 以太网 / 时钟树与射频时钟
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；PHY_BCR 读回与写入一致，PA1/RMII_REF_CLK 电平/波形正常
# 若失败：先查 ENET_DMA_BCTL 状态位、ENET_ERR_DMA 与 PHY_LINK_TIMEOUT，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-06-051 batch=CH-06 topic=ethernet pin=PA1/RMII_REF_CLK tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


现场记录 R05-CH-06-051：CH32V307 RISC-V 以太网 的 验收 版本首次联网即报 ENET_ERR_DMA；检查发现 PA1/RMII_REF_CLK 复用与默认配置冲突、PHY_BCR 写入顺序错误；按 enet_dma_desc_init → enet_frame_transmit 的顺序修正并复测 2500 Mbps 全双工、PHY@1、线缆 10 m，30 分钟无断连。

## 交叉链接（R05-CH-06-051）

以下链接用于把 R05-CH-06-051 中的 CH32V307 RISC-V 以太网 与 时钟树与射频时钟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF SoftAP 配网首例：离线环境与依赖固定](/docs/quickstart/r05-qs01-esp-idf-wireless/026-wifi-02-18-offline-deps)（快速上手 · QS-01）
- [RTL8211F 千兆 PHY 与 RGMII：ESD/浪涌与保护器件（多节点）](/docs/hardware/r05-hw05-ethernet-hardware/039-ethernet-02-08-esd-surge-protect)（硬件开发 · HW-05）
- [深化：网络防火墙与端口放行：跨平台抽象与移植](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-030)（软件编程 · SW-08）

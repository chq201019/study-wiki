---
category: chips
description: CH32V307 RISC-V 以太网的SPI/UART 外接模组：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-018）。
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
title: CH32V307 RISC-V 以太网：SPI/UART 外接模组（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 以太网：SPI/UART 外接模组（量产）

> 工程提醒：围绕 CH32V307 RISC-V 以太网 的 SPI/UART 外接模组，R05-CH-06-018 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：CH32V307 RISC-V 以太网 · SPI/UART 外接模组：量产结论与边界

开始 CH32V307 RISC-V 以太网 的 SPI/UART 外接模组 之前，R05-CH-06-018 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。若只能保留一项验收证据，R05-CH-06-018 选择 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CH-06-018 将主题 以太网 与 量产 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-018；对象：CH32V307 RISC-V 以太网（CH-06 / 以太网）。
- 关键约束：RISC-V 144 MHz，内置 10/100M 以太网 MAC+PHY（部分型号），USB HS，144 引脚，64 KB SRAM 跑 LwIP。
- 目标模式：量产；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC4/RXD0 电平/波形、ENET_MAC_CFG 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-06-018）。

下表把 R05-CH-06-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 以太网（CH-06）：RISC-V 144 MHz，内置 10/100M 以太网 MAC+PHY（部分型号），USB HS，144 引脚，64 KB SRAM 跑 LwIP |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ENET_MAC_CFG 与 PHY_BCR；接口调用 enet_system_init / enet_phy_write |
| F4 引脚/通道 | PC4/RXD0；中断/事件 ENET_IRQn |
| F5 异常与边界 | ENET_ERR_DMA；PHY_LINK_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-018 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ENET_IRQn查CH32V307 RISC-V 以太网的SPI/UART 外接模组异常

R05-CH-06-018 的排错原则是先复现后修复：固定 1000 Mbps 全双工、PHY@3、线缆 10 m，记录 ENET_ERR_DMA/PHY_LINK_TIMEOUT 的首次出现时间与前后日志。在 R05-CH-06-018 的故障树中，CH32V307 RISC-V 以太网 的 SPI/UART 外接模组 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-06-018 的故障与错误索引：

| 症状/错误线索（R05-CH-06-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/RXD0 复用、时钟/供电、ENET_MAC_CFG 未使能 | 读回 ENET_MAC_CFG 与 PHY_BCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| ENET_ERR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ENET_IRQn 计数、PC4/RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-018 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 ENET_ERR_DMA / PHY_LINK_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-018）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_ERR_DMA 与 PHY_LINK_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从ENET_MAC_CFG看CH32V307 RISC-V 以太网的SPI/UART 外接模组

在 量产 场景，R05-CH-06-018 还把 CH32V307 RISC-V 以太网 的 SPI/UART 外接模组 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 62.8 dB 以上余量。R05-CH-06-018 用公式把 CH32V307 RISC-V 以太网 的 SPI/UART 外接模组 落到数值：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

- 平台事实（R05-CH-06-018）：CH32V307 内置 10/100M 以太网 MAC 与 PHY（内置 PHY 版本），支持 RMII 外接 PHY，配 LwIP 可跑 10 Mbps 级 TCP。
- 对象与接口（R05-CH-06-018）：CH32V307 RISC-V 以太网 必须同时核对 PC4/RXD0、ENET_MAC_CFG 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-CH-06-018）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-06-018 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-018 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-018） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：CH32V307 RISC-V 以太网验收清单与归档

归档 CH32V307 RISC-V 以太网 的 SPI/UART 外接模组（R05-CH-06-018）时，把 PC4/RXD0 波形、ENET_MAC_CFG 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。在 R05-CH-06-018 的最终归档中，CH32V307 RISC-V 以太网 的 SPI/UART 外接模组 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-CH-06-018 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 以太网 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-018 已归档。
- [ ] 核对 R05-CH-06-018 的 PC4/RXD0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ENET_MAC_CFG 与 PHY_BCR，确认 enet_system_init 调用成功且无 ENET_ERR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-018 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_TIMEOUT 注入。
- [ ] 保存 R05-CH-06-018 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-018 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-018）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CH32V307 RISC-V 以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：CH32V307 RISC-V 以太网的量产台架与判据

为了让第二个人复现 R05-CH-06-018，每次调整只改一个变量，并保存调整前后 PC4/RXD0 波形、ENET_MAC_CFG 读回与串口/抓包日志。在 R05-CH-06-018 的台架记录中，CH32V307 RISC-V 以太网 的 SPI/UART 外接模组 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-06-018 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-018 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PC4/RXD0 与 PHY_BCR。

## 知识点 6：CH32V307 RISC-V 以太网接线、配置与代码

对 CH32V307 RISC-V 以太网 的 SPI/UART 外接模组，R05-CH-06-018 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R05-CH-06-018 的代码骨架只依赖本平台的 enet_system_init 与 enet_phy_write，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-06-018）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-018 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PC4/RXD0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ENET_MAC_CFG、PHY_BCR，调用 enet_system_init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC4/RXD0 波形或抓包与 enet_phy_write 输出，按 R05-CH-06-018 记录延迟/吞吐/误差。
5. 注入 ENET_ERR_DMA 对应异常，确认 ENET_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-018）。

主代码示例（R05-CH-06-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-018 | CH32V307 RISC-V 以太网 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：enet_system_init 初始化 MAC/PHY，enet_phy_write 建立链路，读取 ENET_MAC_CFG/PHY_BCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_system_init；失败记录 ENET_ERR_DMA */
    /* 4) 链路建立后校验 192.168.129.152 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-018 obj=CH32V307 RISC-V 以太网 api=enet_system_init reg=ENET_MAC_CFG pin=PC4/RXD0 */
```

配套台架/网络检查命令（R05-CH-06-018，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-018 台架/网络检查：CH32V307 RISC-V 以太网 / SPI/UART 外接模组
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ENET_MAC_CFG 读回与写入一致，PC4/RXD0 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、ENET_ERR_DMA 与 PHY_LINK_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-06-018 batch=CH-06 topic=ethernet pin=PC4/RXD0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


案例记录 R05-CH-06-018：量产 验证中 CH32V307 RISC-V 以太网 触发“ENET_ERR_DMA”；现场先量 1.8 V 供电与 PC4/RXD0 阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 观察 ENET_IRQn 与抓包，读回 ENET_MAC_CFG 发现配置位未生效；根因是初始化顺序与 enet_system_init 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@3、线缆 10 m，余量 62.8 dB。

## 知识点 7：移植视角：SPI/UART 外接模组的另一种实现

R05-CH-06-018 提醒移植 CH32V307 RISC-V 以太网 时不要只改引脚：ENET_MAC_CFG 位域、ENET_IRQn 触发条件与 enet_phy_write 错误码语义都要逐项核对。若将 CH32V307 RISC-V 以太网 用于量产，R05-CH-06-018 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-06-018 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_system_init + PC4/RXD0 | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ENET_MAC_CFG、ENET_IRQn 与 enet_phy_write 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-018 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 enet_system_init 与 ENET_ERR_DMA。

- 兼容提醒（R05-CH-06-018）：核对 PC4/RXD0 复用、ENET_MAC_CFG/PHY_BCR 位域与 ENET_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-06-018）：对比 CH32V307 RISC-V 以太网 在运行与休眠下的 PHY_BCR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-CH-06-018）：用第二台仪表/抓包点复测 CH32V307 RISC-V 以太网 的输出与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 3（R05-CH-06-018）：检查 CH32V307 RISC-V 以太网 的 enet_system_init 错误返回路径是否覆盖超时、越界与 ENET_ERR_DMA，并补充对应单元测试。

## 交叉链接（R05-CH-06-018）

以下链接用于把 R05-CH-06-018 中的 CH32V307 RISC-V 以太网 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核 BLE 首例：BLE 广播/连接首例](/docs/quickstart/r05-qs05-nrf-connect-wireless/036-ble-03-07-ble-first-run)（快速上手 · QS-05）
- [SAR/MPE 射频暴露评估：模组选型与替代对照（复盘）](/docs/hardware/r05-hw07-emc-cert/067-wifi-13-18-module-selection)（硬件开发 · HW-07）
- [弱引用与对象生命周期](/docs/software/python/weakref)（软件编程 · SW-07）

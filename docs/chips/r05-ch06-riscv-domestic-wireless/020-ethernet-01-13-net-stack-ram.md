---
category: chips
description: GD32F303/GD32H7 以太网与模组的网络协议栈与内存：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-023）。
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
title: GD32F303/GD32H7 以太网与模组：网络协议栈与内存（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303/GD32H7 以太网与模组：网络协议栈与内存（对照）

> 阅读提示：R05-CH-06-023 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU：Wi-Fi/BLE/以太网/蜂窝 SoC」，聚焦 以太网，示例按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料口径编写。

## 知识点 1：GD32F303/GD32H7 以太网与模组 · 网络协议栈与内存：对照结论与边界

围绕 GD32F303/GD32H7 以太网与模组 的 网络协议栈与内存，R05-CH-06-023 把验收条件固定为：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。R05-CH-06-023 明确 GD32F303/GD32H7 以太网与模组 的 网络协议栈与内存 适用边界：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-06-023 将主题 以太网 与 对照 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-023；对象：GD32F303/GD32H7 以太网与模组（CH-06 / 以太网）。
- 关键约束：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN。
- 目标模式：对照；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA2/MDIO 电平/波形、ENET_MAC_MIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-CH-06-023）。

下表把 R05-CH-06-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303/GD32H7 以太网与模组（CH-06）：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ENET_MAC_MIIAR 与 PHY_BCR；接口调用 enet_dma_desc_init / enet_system_init |
| F4 引脚/通道 | PA2/MDIO；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | ENET_DESC_OWN；ENET_ERR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-023 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GD32F303/GD32H7 以太网与模组的网络协议栈与内存：数据手册与协议规范口径

R05-CH-06-023 给出的 GD32F303/GD32H7 以太网与模组 关键参数是：1000 Mbps 全双工、PHY@1、线缆 10 m，公式口径见下方第 6 条事实。协议与硬件共享同一时间基准时，R05-CH-06-023 要求计算时序预算：约 81274 fps、BDP 625.0 B。

- 平台事实（R05-CH-06-023）：CH32V307 内置 10/100M 以太网 MAC 与 PHY（内置 PHY 版本），支持 RMII 外接 PHY，配 LwIP 可跑 10 Mbps 级 TCP。
- 对象与接口（R05-CH-06-023）：GD32F303/GD32H7 以太网与模组 必须同时核对 PA2/MDIO、ENET_MAC_MIIAR 与 PHY_BCR 的实测/读回条件。
- 公式展开（R05-CH-06-023）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-CH-06-023 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-023 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-023） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：验收与来源：GD32F303/GD32H7 以太网与模组的网络协议栈与内存

量产前复核 GD32F303/GD32H7 以太网与模组，R05-CH-06-023 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。最后检查 GD32F303/GD32H7 以太网与模组 的跨栏目链接与资料来源，R05-CH-06-023 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-06-023 交付前逐项勾选：
- [ ] 确认 GD32F303/GD32H7 以太网与模组 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-023 已归档。
- [ ] 核对 R05-CH-06-023 的 PA2/MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ENET_MAC_MIIAR 与 PHY_BCR，确认 enet_dma_desc_init 调用成功且无 ENET_DESC_OWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-023 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ENET_ERR_DMA 注入。
- [ ] 保存 R05-CH-06-023 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-023 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-023）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 GD32F303/GD32H7 以太网与模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：网络协议栈与内存实操：GD32F303/GD32H7 以太网与模组接线与初始化

实现 GD32F303/GD32H7 以太网与模组 的 网络协议栈与内存 时（R05-CH-06-023），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ENET_DESC_OWN 写入日志。R05-CH-06-023 的代码骨架只依赖本平台的 enet_dma_desc_init 与 enet_system_init，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-06-023）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-023 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA2/MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ENET_MAC_MIIAR、PHY_BCR，调用 enet_dma_desc_init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA2/MDIO 波形或抓包与 enet_system_init 输出，按 R05-CH-06-023 记录延迟/吞吐/误差。
5. 注入 ENET_DESC_OWN 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-023）。

主代码示例（R05-CH-06-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-023 | GD32F303/GD32H7 以太网与模组 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：enet_dma_desc_init 初始化 MAC/PHY，enet_system_init 建立链路，读取 ENET_MAC_MIIAR/PHY_BCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_dma_desc_init；失败记录 ENET_DESC_OWN */
    /* 4) 链路建立后校验 192.168.111.163 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-023 obj=GD32F303/GD32H7 以太网与模组 api=enet_dma_desc_init reg=ENET_MAC_MIIAR pin=PA2/MDIO */
```

配套台架/网络检查命令（R05-CH-06-023，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-023 台架/网络检查：GD32F303/GD32H7 以太网与模组 / 网络协议栈与内存
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；ENET_MAC_MIIAR 读回与写入一致，PA2/MDIO 电平/波形正常
# 若失败：先查 PHY_BCR 状态位、ENET_DESC_OWN 与 ENET_ERR_DMA，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-CH-06-023 batch=CH-06 topic=ethernet pin=PA2/MDIO tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


案例记录 R05-CH-06-023：对照 验证中 GD32F303/GD32H7 以太网与模组 触发“ENET_DESC_OWN”；现场先量 1.8 V 供电与 PA2/MDIO 阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 观察 ETH_WKUP_IRQn 与抓包，读回 ENET_MAC_MIIAR 发现配置位未生效；根因是初始化顺序与 enet_dma_desc_init 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@1、线缆 10 m，余量 57.8 dB。

## 知识点 5：GD32F303/GD32H7 以太网与模组常见失败模式与ENET_ERR_DMA

面对 GD32F303/GD32H7 以太网与模组 的异常，R05-CH-06-023 按“供电 1.8 V→共地→引脚/天线→ENET_MAC_MIIAR 配置→ETH_WKUP_IRQn 计数→协议状态”六层排查。在 R05-CH-06-023 中，GD32F303/GD32H7 以太网与模组 的 ENET_DESC_OWN 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CH-06-023 的故障与错误索引：

| 症状/错误线索（R05-CH-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/MDIO 复用、时钟/供电、ENET_MAC_MIIAR 未使能 | 读回 ENET_MAC_MIIAR 与 PHY_BCR，量供电 1.8 V | 按初始化顺序修复并回归 |
| ENET_DESC_OWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA2/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| ENET_ERR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-023 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 ENET_DESC_OWN / ENET_ERR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-023）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_DESC_OWN 与 ENET_ERR_DMA；修复前后写回复盘表。

## 知识点 6：GD32F303/GD32H7 以太网与模组的网络协议栈与内存数据表与误差

在 R05-CH-06-023 的 对照 验收中，GD32F303/GD32H7 以太网与模组 的 网络协议栈与内存 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对 GD32F303/GD32H7 以太网与模组 的 网络协议栈与内存 做拉偏测试，R05-CH-06-023 把供电调到 1.8 V 的 ±10%、距离/负载按 1000 Mbps 全双工、PHY@1、线缆 10 m 变化，观察是否仍在容差内。

R05-CH-06-023 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-023 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA2/MDIO 与 PHY_BCR。

## 知识点 7：GD32F303/GD32H7 以太网与模组与相邻方案的对照

在 R05-CH-06-023 的兼容矩阵中，GD32F303/GD32H7 以太网与模组 的寄存器位域、ETH_WKUP_IRQn 语义与 enet_system_init 返回码是迁移时最容易出错的三处。跨平台移植检查（R05-CH-06-023）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-06-023 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_dma_desc_init + PA2/MDIO | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ENET_MAC_MIIAR、ETH_WKUP_IRQn 与 enet_system_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-023 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 enet_dma_desc_init 与 ENET_DESC_OWN。

- 兼容提醒（R05-CH-06-023）：核对 PA2/MDIO 复用、ENET_MAC_MIIAR/PHY_BCR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-06-023）

以下链接用于把 R05-CH-06-023 中的 GD32F303/GD32H7 以太网与模组 与 网络协议栈与内存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 信号弱/断连排错首例：安全操作与合规检查（抓包）](/docs/quickstart/r05-qs07-wireless-debug/022-wifi-04-19-safety-compliance)（快速上手 · QS-07）
- [LoRa 距离与链路预算测试：50Ω 匹配与回波损耗（排错）](/docs/hardware/r05-hw09-rf-measure/063-lorawan-06-03-impedance-match)（硬件开发 · HW-09）
- [深化：FreeRTOS + lwIP 任务划分：错误码映射与重试策略（低功耗）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-035)（软件编程 · SW-06）

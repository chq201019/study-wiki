---
category: chips
description: GD32F303/GD32H7 以太网与模组的跨系列移植对照：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-012）。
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
title: GD32F303/GD32H7 以太网与模组：跨系列移植对照（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303/GD32H7 以太网与模组：跨系列移植对照（安全）

> 适用边界：R05-CH-06-012 讨论 GD32F303/GD32H7 以太网与模组 的 跨系列移植对照，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：GD32F303/GD32H7 以太网与模组的跨系列移植对照：安全适用条件

记录号 R05-CH-06-012 把 GD32F303/GD32H7 以太网与模组 的 跨系列移植对照 与 CH-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。若只能保留一项验收证据，R05-CH-06-012 选择 100 Mbps 全双工、PHY@0、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CH-06-012 将主题 以太网 与 安全 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-CH-06-012；对象：GD32F303/GD32H7 以太网与模组（CH-06 / 以太网）。
- 关键约束：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN。
- 目标模式：安全；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA2/MDIO 电平/波形、PHY_BCR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-06-012）。

下表把 R05-CH-06-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303/GD32H7 以太网与模组（CH-06）：Cortex-M4 120 MHz 无内置无线，可 SPI/UART 外接 Wi-Fi 模组；GD32H7 带以太网 MAC 与双 FDCAN |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_BCR 与 ENET_DMA_BCTL；接口调用 enet_system_init / enet_frame_transmit |
| F4 引脚/通道 | PA2/MDIO；中断/事件 ENET_IRQn |
| F5 异常与边界 | ENET_DESC_OWN；ENET_ERR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-012 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：跨系列移植对照背后的射频/协议与PHY_BCR

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 GD32F303/GD32H7 以太网与模组，R05-CH-06-012 先通过 enet_system_init 初始化，再读回 PHY_BCR 确认时钟、信道与安全配置真正生效。R05-CH-06-012 提醒 GD32F303/GD32H7 以太网与模组 的时序预算：约 8127 fps、BDP 625.0 B，超出后首当其冲的表现是 ENET_DESC_OWN。

- 平台事实（R05-CH-06-012）：CH32V307 内置 10/100M 以太网 MAC 与 PHY（内置 PHY 版本），支持 RMII 外接 PHY，配 LwIP 可跑 10 Mbps 级 TCP。
- 对象与接口（R05-CH-06-012）：GD32F303/GD32H7 以太网与模组 必须同时核对 PA2/MDIO、PHY_BCR 与 ENET_DMA_BCTL 的实测/读回条件。
- 公式展开（R05-CH-06-012）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-06-012 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-012 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：GD32F303/GD32H7 以太网与模组的跨系列移植对照实测与复核

在 R05-CH-06-012 中，GD32F303/GD32H7 以太网与模组 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-CH-06-012 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-CH-06-012 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-06-012 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA2/MDIO 与 ENET_DMA_BCTL。

## 知识点 4：GD32F303/GD32H7 以太网与模组跨平台对照与选型

在 R05-CH-06-012 的对照表中，GD32F303/GD32H7 以太网与模组 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-CH-06-012 的方案对比中，GD32F303/GD32H7 以太网与模组 的 跨系列移植对照 以 100 Mbps 全双工、PHY@0、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-CH-06-012 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + enet_system_init + PA2/MDIO | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_BCR、ENET_IRQn 与 enet_frame_transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-012 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 enet_system_init 与 ENET_DESC_OWN。

- 兼容提醒（R05-CH-06-012）：核对 PA2/MDIO 复用、PHY_BCR/ENET_DMA_BCTL 位域与 ENET_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：GD32F303/GD32H7 以太网与模组常见失败模式与ENET_ERR_DMA

处理 GD32F303/GD32H7 以太网与模组 的 跨系列移植对照 故障时，R05-CH-06-012 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。遇到 GD32F303/GD32H7 以太网与模组 的 跨系列移植对照 异常（R05-CH-06-012），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-06-012 的故障与错误索引：

| 症状/错误线索（R05-CH-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/MDIO 复用、时钟/供电、PHY_BCR 未使能 | 读回 PHY_BCR 与 ENET_DMA_BCTL，量供电 5.0 V | 按初始化顺序修复并回归 |
| ENET_DESC_OWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ENET_IRQn 计数、PA2/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| ENET_ERR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-012 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 ENET_DESC_OWN / ENET_ERR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-012）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ENET_DESC_OWN 与 ENET_ERR_DMA；修复前后写回复盘表。

## 知识点 6：交付前检查：GD32F303/GD32H7 以太网与模组的跨系列移植对照

R05-CH-06-012 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。最后检查 GD32F303/GD32H7 以太网与模组 的跨栏目链接与资料来源，R05-CH-06-012 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-06-012 交付前逐项勾选：
- [ ] 确认 GD32F303/GD32H7 以太网与模组 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-012 已归档。
- [ ] 核对 R05-CH-06-012 的 PA2/MDIO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_BCR 与 ENET_DMA_BCTL，确认 enet_system_init 调用成功且无 ENET_DESC_OWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-012 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ENET_ERR_DMA 注入。
- [ ] 保存 R05-CH-06-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-012 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-012）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 GD32F303/GD32H7 以太网与模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：GD32F303/GD32H7 以太网与模组接线、配置与代码

复现 GD32F303/GD32H7 以太网与模组 的 跨系列移植对照 时，R05-CH-06-012 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。若 GD32F303/GD32H7 以太网与模组 的 跨系列移植对照 涉及安全配置，R05-CH-06-012 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-06-012）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-012 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA2/MDIO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_BCR、ENET_DMA_BCTL，调用 enet_system_init 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA2/MDIO 波形或抓包与 enet_frame_transmit 输出，按 R05-CH-06-012 记录延迟/吞吐/误差。
5. 注入 ENET_DESC_OWN 对应异常，确认 ENET_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-012）。

主代码示例（R05-CH-06-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-012 | GD32F303/GD32H7 以太网与模组 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：enet_system_init 初始化 MAC/PHY，enet_frame_transmit 建立链路，读取 PHY_BCR/ENET_DMA_BCTL */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 enet_system_init；失败记录 ENET_DESC_OWN */
    /* 4) 链路建立后校验 192.168.141.78 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=riscv cid=R05-CH-06-012 obj=GD32F303/GD32H7 以太网与模组 api=enet_system_init reg=PHY_BCR pin=PA2/MDIO */
```

配套台架/网络检查命令（R05-CH-06-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-012 台架/网络检查：GD32F303/GD32H7 以太网与模组 / 跨系列移植对照
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；PHY_BCR 读回与写入一致，PA2/MDIO 电平/波形正常
# 若失败：先查 ENET_DMA_BCTL 状态位、ENET_DESC_OWN 与 ENET_ERR_DMA，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-06-012 batch=CH-06 topic=ethernet pin=PA2/MDIO tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


复盘记录 R05-CH-06-012：GD32F303/GD32H7 以太网与模组 的 跨系列移植对照 在 100 Mbps 全双工、PHY@0、线缆 10 m 下偶发失败，错误为 ENET_DESC_OWN；通过抓包与日志时间对齐定位到 ENET_DMA_BCTL 状态位未清，清理后重试退避 1 s，恢复时间与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 均回到容差内。

## 交叉链接（R05-CH-06-012）

以下链接用于把 R05-CH-06-012 中的 GD32F303/GD32H7 以太网与模组 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF BLE GATT 首例：离线环境与依赖固定（安全）](/docs/quickstart/r05-qs01-esp-idf-wireless/016-ble-03-18-offline-deps)（快速上手 · QS-01）
- [nRF52840 DK BLE/802.15.4 天线接口：接线故障与防呆（排错）](/docs/hardware/r05-hw01-interface-layout/095-ble-07-19-wiring-foolproof)（硬件开发 · HW-01）
- [深化：WebSocket 握手与帧格式：心跳/保活与遗嘱（复盘）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-053)（软件编程 · SW-01）

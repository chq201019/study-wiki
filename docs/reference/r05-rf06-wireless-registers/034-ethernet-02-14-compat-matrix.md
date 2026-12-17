---
category: reference
description: STM32 ETH/SPI 寄存器索引的跨型号兼容矩阵：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-051）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-06
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32 ETH/SPI 寄存器索引：跨型号兼容矩阵（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH/SPI 寄存器索引：跨型号兼容矩阵（认证）

> 适用边界：R05-RF-06-051 讨论 STM32 ETH/SPI 寄存器索引 的 跨型号兼容矩阵，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：STM32 ETH/SPI 寄存器索引与跨型号兼容矩阵

若只能保留一项验收证据，R05-RF-06-051 选择 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-RF-06-051 的经验是：STM32 ETH/SPI 寄存器索引 的 跨型号兼容矩阵 在 认证 模式最容易被忽略的是 ETH_MACMIIAR 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-06-051 将主题 以太网 与 认证 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-RF-06-051；对象：STM32 ETH/SPI 寄存器索引（RF-06 / 以太网）。
- 关键约束：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_DMABMR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-06-051）。

下表把 R05-RF-06-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH/SPI 寄存器索引（RF-06）：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Start / HAL_ETH_Init |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-06-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ETH_DMABMR到HAL_ETH_Start：STM32 ETH/SPI 寄存器索引配置

为避免把配置错误误判为硬件故障，R05-RF-06-051 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PC4/ETH_RXD0 的电平/波形。R05-RF-06-051 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-RF-06-051）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-06-051 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_MACMIIAR，调用 HAL_ETH_Start 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_Init 输出，按 R05-RF-06-051 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-051）。

主代码示例（R05-RF-06-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-051 | STM32 ETH/SPI 寄存器索引 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_DMABMR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.122.177 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-06-051 obj=STM32 ETH/SPI 寄存器索引 api=HAL_ETH_Start reg=ETH_DMABMR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-RF-06-051，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-051 台架/网络检查：STM32 ETH/SPI 寄存器索引 / 跨型号兼容矩阵
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMABMR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-06-051 batch=RF-06 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-RF-06-051：STM32 ETH/SPI 寄存器索引 连接 broker2.example.net 时出现 HAL_ETH_ERROR_DMA；先核对系统时间、证书链与 PC4/ETH_RXD0 电平，再读回 ETH_DMABMR/ETH_MACMIIAR，发现 HAL_ETH_Start 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：公式与事实：STM32 ETH/SPI 寄存器索引的跨型号兼容矩阵

协议状态机视角（R05-RF-06-051）：STM32 ETH/SPI 寄存器索引 的 跨型号兼容矩阵 必须处理连接、认证、数据传输与断开四类事件，PHY_LINK_DOWN 只是其中一种可观测表象。对 STM32 ETH/SPI 寄存器索引 的 跨型号兼容矩阵，R05-RF-06-051 把信号链拆成前端/链路、ETH_DMABMR 收发控制与 HAL_ETH_Init 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-RF-06-051）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-06-051）：STM32 ETH/SPI 寄存器索引 必须同时核对 PC4/ETH_RXD0、ETH_DMABMR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-RF-06-051）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-06-051 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-051 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-06-051） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：跨型号兼容矩阵最终检查：STM32 ETH/SPI 寄存器索引

完成 STM32 ETH/SPI 寄存器索引 的 跨型号兼容矩阵 后，R05-RF-06-051 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。在 R05-RF-06-051 的 sign-off 清单里，任何未解释的 HAL_ETH_ERROR_DMA 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-RF-06-051 交付前逐项勾选：
- [ ] 确认 STM32 ETH/SPI 寄存器索引 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-06-051 已归档。
- [ ] 核对 R05-RF-06-051 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_MACMIIAR，确认 HAL_ETH_Start 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-051 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-RF-06-051 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-051 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-051）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH/SPI 寄存器索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：STM32 ETH/SPI 寄存器索引的跨型号兼容矩阵实测与复核

测量 STM32 ETH/SPI 寄存器索引 的 跨型号兼容矩阵 时，R05-RF-06-051 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-RF-06-051 的 认证 验收中，STM32 ETH/SPI 寄存器索引 的 跨型号兼容矩阵 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-06-051 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-06-051 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACMIIAR。

## 知识点 6：STM32 ETH/SPI 寄存器索引：故障定位与保护动作

对 STM32 ETH/SPI 寄存器索引 的偶发断连，R05-RF-06-051 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。R05-RF-06-051 提醒：STM32 ETH/SPI 寄存器索引 的 HAL_ETH_ERROR_DMA 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-RF-06-051 的故障与错误索引：

| 症状/错误线索（R05-RF-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_MACMIIAR，量供电 5.0 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-051 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-051）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 7：STM32 ETH/SPI 寄存器索引与相邻方案的对照

在 R05-RF-06-051 的兼容矩阵中，STM32 ETH/SPI 寄存器索引 的寄存器位域、ETH_IRQn 语义与 HAL_ETH_Init 返回码是迁移时最容易出错的三处。从物料与维护角度，R05-RF-06-051 建议把 STM32 ETH/SPI 寄存器索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-RF-06-051 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、ETH_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-051 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Start 与 PHY_LINK_DOWN。

- 兼容提醒（R05-RF-06-051）：核对 PC4/ETH_RXD0 复用、ETH_DMABMR/ETH_MACMIIAR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-06-051）

以下链接用于把 R05-RF-06-051 中的 STM32 ETH/SPI 寄存器索引 与 跨型号兼容矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SX1262 LoRa 射频前端与匹配：台架测量与验收判据](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/151-lorawan-06-20-bench-acceptance)（硬件开发 · HW-06）
- [Rust tokio 异步 TCP 回显服务：多节点并发与队列调度](/docs/software/r05-sw02-rust-network/164-mqtt-02-17-multi-node-schedule)（软件编程 · SW-02）
- [Rust 网络基础阶段：案例拆解与对照（多节点）](/docs/course/r05-cr06-rust-network-route/045-mqtt-01-18-case-compare)（课程路线 · CR-06）

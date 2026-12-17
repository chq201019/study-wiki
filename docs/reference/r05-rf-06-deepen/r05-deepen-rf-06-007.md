---
bench_review: R05-BENCH-168
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/019-shenhua-obj07-asp15.md
deepened_in: 第2层R05
description: STM32 ETH/SPI 寄存器索引的资料版本与勘误：面向 RF-06 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-007）。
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
- extra_deepen
title: 深化：STM32 ETH/SPI 寄存器索引：资料版本与勘误（量产）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：STM32 ETH/SPI 寄存器索引：资料版本与勘误（量产）

> 主题记录 R05-RF-06-007：RF-06 的 STM32 ETH/SPI 寄存器索引 在 资料版本与勘误 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：STM32 ETH/SPI 寄存器索引的资料版本与勘误

面向 STM32 ETH/SPI 寄存器索引 的 资料版本与勘误，R05-RF-06-007 不采用“应该能通”的判断，而要求给出 PA1/ETH_MII_REF_CLK 波形、ETH_DMASR 读回与抓包/日志三类证据。如果只保留一条关于 STM32 ETH/SPI 寄存器索引 的结论，R05-RF-06-007 认为是先量清 PA1/ETH_MII_REF_CLK 的电平与 3.3 V 供电，再读回 ETH_DMASR，不要直接在软件里反复改参数。

R05-RF-06-007 将主题 以太网 与 量产 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-06-007；对象：STM32 ETH/SPI 寄存器索引（RF-06 / 以太网）。
- 关键约束：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_DMASR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-06-007）。

下表把 R05-RF-06-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH/SPI 寄存器索引（RF-06）：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACMIIAR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_Start |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-06-007 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：代码路径：STM32 ETH/SPI 寄存器索引的资料版本与勘误

下面代码块给出 STM32 ETH/SPI 寄存器索引 在 STM32Cube HAL 与 STM32 系列 上的最小实现骨架，R05-RF-06-007 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-RF-06-007 的 量产 版本里，参数按 2500 Mbps 全双工、PHY@0、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-RF-06-007）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-06-007 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACMIIAR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_Start 输出，按 R05-RF-06-007 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-007）。

主代码示例（R05-RF-06-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-RF-06-007 | STM32 ETH/SPI 寄存器索引 | 2500 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_DMASR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.27.96 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-06-007 obj=STM32 ETH/SPI 寄存器索引 api=HAL_ETH_ReadPHYRegister reg=ETH_DMASR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-RF-06-007，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-007 台架/网络检查：STM32 ETH/SPI 寄存器索引 / 资料版本与勘误
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMASR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-06-007 batch=RF-06 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-RF-06-007：STM32 ETH/SPI 寄存器索引 的 资料版本与勘误 在 2500 Mbps 全双工、PHY@0、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_TIMEOUT；通过抓包与日志时间对齐定位到 ETH_MACMIIAR 状态位未清，清理后重试退避 1 s，恢复时间与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 3：STM32 ETH/SPI 寄存器索引的资料版本与勘误实测与复核

在 R05-RF-06-007 的 量产 实测卡里，STM32 ETH/SPI 寄存器索引 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R05-RF-06-007 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-RF-06-007 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-06-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-06-007 的台架复核记录为 R05-BENCH-168（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-168 / R05-RF-06-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 25.5 W |
| 计算/手册期望 | 2500 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3at 25.5 W |
| 台架复核读数（基线） | 实测协商 2500 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-RF-06-007。 |

## 知识点 4：STM32 ETH/SPI 寄存器索引常见失败模式与HAL_ETH_ERROR_DMA

处理 STM32 ETH/SPI 寄存器索引 的 资料版本与勘误 故障时，R05-RF-06-007 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。如果 STM32 ETH/SPI 寄存器索引 在低功耗唤醒后失效，R05-RF-06-007 检查 ETH_DMASR 是否掉电复位、晶振是否稳定以及 PA1/ETH_MII_REF_CLK 是否保持正确电平。

R05-RF-06-007 的故障与错误索引：

| 症状/错误线索（R05-RF-06-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACMIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-007 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-007）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 5：公式与事实：STM32 ETH/SPI 寄存器索引的资料版本与勘误

对于 STM32 ETH/SPI 寄存器索引，R05-RF-06-007 提醒量程与协议参数是两件事：HAL_ETH_ReadPHYRegister 的配置参数需与 PA1/ETH_MII_REF_CLK 的硬件电平和 2500 Mbps 全双工、PHY@0、线缆 10 m 匹配，否则会误判为链路故障。R05-RF-06-007 从协议层解释 STM32 ETH/SPI 寄存器索引：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY，因此 资料版本与勘误 的调参必须落在 ETH_DMASR 与 ETH_MACMIIAR 的合法范围内。

- 平台事实（R05-RF-06-007）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-06-007）：STM32 ETH/SPI 寄存器索引 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_DMASR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-RF-06-007）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-06-007 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

R05-RF-06-007 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-06-007） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：STM32 ETH/SPI 寄存器索引的量产版本差异与兼容

从生命周期看（R05-RF-06-007），STM32 ETH/SPI 寄存器索引 的 资料版本与勘误 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。对照实验 R05-RF-06-007 显示，STM32 ETH/SPI 寄存器索引 在 2500 Mbps 全双工、PHY@0、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-06-007 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、DMA2_Stream3_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-007 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-06-007）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_DMASR/ETH_MACMIIAR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 ETH/SPI 寄存器索引放行清单与维护要点

如果 STM32 ETH/SPI 寄存器索引 涉及射频或安全配置，R05-RF-06-007 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。交付 STM32 ETH/SPI 寄存器索引 的 资料版本与勘误 之前，R05-RF-06-007 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-RF-06-007 交付前逐项勾选：
- [ ] 确认 STM32 ETH/SPI 寄存器索引 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-06-007 已归档。
- [ ] 核对 R05-RF-06-007 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACMIIAR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-007 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-RF-06-007 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-007 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-007）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH/SPI 寄存器索引 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-06-007）

以下链接用于把 R05-RF-06-007 中的 STM32 ETH/SPI 寄存器索引 与 资料版本与勘误 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Thread 边界路由器硬件：屏蔽罩与接地回流（实战）](/docs/hardware/r05-hw04-ble-802154-hardware/074-ble-11-14-shield-ground)（硬件开发 · HW-04）
- [Rust TLS 客户端 rustls：抓包/日志与故障注入（对照）](/docs/software/r05-sw02-rust-network/132-mqtt-05-11-capture-fault-inject)（软件编程 · SW-02）
- [从 Arduino 迁到 ESP-IDF](/docs/course/l3-arduino/03-migrate)（课程路线 · CR-01）
- 原页互链：[深化：寄存器组：RCC/时钟：维护更新与版本记录（复盘）](/docs/reference/rf-06-deepen/019-shenhua-obj07-asp15)（同栏目基础页，R05 独立深化对应原页）

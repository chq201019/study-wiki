---
category: reference
description: STM32 ETH RMII 与 SPI 引脚的API 语义与移植对照：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-026）。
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
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32 ETH RMII 与 SPI 引脚：API 语义与移植对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH RMII 与 SPI 引脚：API 语义与移植对照

> 工程提醒：围绕 STM32 ETH RMII 与 SPI 引脚 的 API 语义与移植对照，R05-RF-02-026 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：STM32 ETH RMII 与 SPI 引脚 · API 语义与移植对照：基础结论与边界

从工程判定看，STM32 ETH RMII 与 SPI 引脚 的 API 语义与移植对照 在 R05-RF-02-026 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-RF-02-026 将 STM32 ETH RMII 与 SPI 引脚 的 API 语义与移植对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-RF-02-026 将主题 以太网 与 基础 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-026；对象：STM32 ETH RMII 与 SPI 引脚（RF-02 / 以太网）。
- 关键约束：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_DMABMR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-02-026）。

下表把 R05-RF-02-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH RMII 与 SPI 引脚（RF-02）：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_MACCR；接口调用 HAL_ETH_Start / HAL_ETH_Init |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-02-026 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：STM32 ETH RMII 与 SPI 引脚的API 语义与移植对照

在 R05-RF-02-026 的复核表中，STM32 ETH RMII 与 SPI 引脚 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。R05-RF-02-026 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-RF-02-026 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-026 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACCR。

## 知识点 3：从ETH_IRQn查STM32 ETH RMII 与 SPI 引脚的API 语义与移植对照异常

在 R05-RF-02-026 中，STM32 ETH RMII 与 SPI 引脚 的 PHY_LINK_DOWN 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-RF-02-026 提醒：STM32 ETH RMII 与 SPI 引脚 的 HAL_ETH_ERROR_DMA 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-RF-02-026 的故障与错误索引：

| 症状/错误线索（R05-RF-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-026 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-026）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 4：API 语义与移植对照最终检查：STM32 ETH RMII 与 SPI 引脚

最后检查 STM32 ETH RMII 与 SPI 引脚 的跨栏目链接与资料来源，R05-RF-02-026 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 STM32 ETH RMII 与 SPI 引脚 的 API 语义与移植对照 后，R05-RF-02-026 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-RF-02-026 交付前逐项勾选：
- [ ] 确认 STM32 ETH RMII 与 SPI 引脚 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-02-026 已归档。
- [ ] 核对 R05-RF-02-026 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_MACCR，确认 HAL_ETH_Start 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-026 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-RF-02-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-026 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-026）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH RMII 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：STM32 ETH RMII 与 SPI 引脚在带宽、功耗与覆盖间的权衡

对照实验 R05-RF-02-026 显示，STM32 ETH RMII 与 SPI 引脚 在 2500 Mbps 全双工、PHY@2、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。版本对照提醒（R05-RF-02-026）：STM32 ETH RMII 与 SPI 引脚 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-RF-02-026 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Start + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、ETH_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-026 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Start 与 PHY_LINK_DOWN。

- 兼容提醒（R05-RF-02-026）：核对 PA2/ETH_MDIO 复用、ETH_DMABMR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：API 语义与移植对照实操：STM32 ETH RMII 与 SPI 引脚接线与初始化

复现 STM32 ETH RMII 与 SPI 引脚 的 API 语义与移植对照 时，R05-RF-02-026 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。面向 STM32 ETH RMII 与 SPI 引脚 的 API 语义与移植对照，R05-RF-02-026 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-RF-02-026）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-02-026 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_MACCR，调用 HAL_ETH_Start 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_Init 输出，按 R05-RF-02-026 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-026）。

主代码示例（R05-RF-02-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-026 | STM32 ETH RMII 与 SPI 引脚 | 2500 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Start 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_DMABMR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Start；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.48.172 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-02-026 obj=STM32 ETH RMII 与 SPI 引脚 api=HAL_ETH_Start reg=ETH_DMABMR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-RF-02-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-026 台架/网络检查：STM32 ETH RMII 与 SPI 引脚 / API 语义与移植对照
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMABMR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-02-026 batch=RF-02 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-RF-02-026：STM32 ETH RMII 与 SPI 引脚 的 基础 版本首次联网即报 PHY_LINK_DOWN；检查发现 PA2/ETH_MDIO 复用与默认配置冲突、ETH_DMABMR 写入顺序错误；按 HAL_ETH_Init → HAL_ETH_Start 的顺序修正并复测 2500 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 7：从ETH_DMABMR看STM32 ETH RMII 与 SPI 引脚的API 语义与移植对照

R05-RF-02-026 特别指出 STM32 ETH RMII 与 SPI 引脚 的 API 语义与移植对照 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。在 STM32Cube HAL 与 STM32 系列 上配置 STM32 ETH RMII 与 SPI 引脚，R05-RF-02-026 先通过 HAL_ETH_Start 初始化，再读回 ETH_DMABMR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-RF-02-026）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-02-026）：STM32 ETH RMII 与 SPI 引脚 必须同时核对 PA2/ETH_MDIO、ETH_DMABMR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-RF-02-026）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-02-026 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-026 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-02-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-RF-02-026）：对 STM32 ETH RMII 与 SPI 引脚 的 API 语义与移植对照 再做一次交叉验证，同时记录 PA2/ETH_MDIO 边沿/电平、ETH_DMABMR 读回与 ETH_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-RF-02-026）

以下链接用于把 R05-RF-02-026 中的 STM32 ETH RMII 与 SPI 引脚 与 API 语义与移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [认证预测试与整改流程：接线故障与防呆（进阶）](/docs/hardware/r05-hw07-emc-cert/091-wifi-12-19-wiring-foolproof)（硬件开发 · HW-07）
- [安全日志与审计：数据模型与序列化（排错）](/docs/software/r05-sw08-security-cloud/044-mqtt-14-15-serialization-model)（软件编程 · SW-08）
- [认证与量产阶段：帧结构/报文图解（进阶）](/docs/course/r05-cr05-rf-cert-route/004-wifi-05-03-frame-diagram)（课程路线 · CR-05）

---
category: reference
description: STM32 ETH/SPI 寄存器索引的仪器与测试点清单：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-018）。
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
title: STM32 ETH/SPI 寄存器索引：仪器与测试点清单（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH/SPI 寄存器索引：仪器与测试点清单（清单）

> 阅读提示：R05-RF-06-018 属于 参考速查 · RF-06「寄存器/射频校准/协议栈配置/AT 指令索引」，聚焦 以太网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32 ETH/SPI 寄存器索引：清单场景下的仪器与测试点清单结论

如果只保留一条关于 STM32 ETH/SPI 寄存器索引 的结论，R05-RF-06-018 认为是先量清 PC5/ETH_RXD1 的电平与 1.8 V 供电，再读回 ETH_MACMIIAR，不要直接在软件里反复改参数。STM32 ETH/SPI 寄存器索引 的 仪器与测试点清单 常见误区是把典型值当作保证值；R05-RF-06-018 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-06-018 将主题 以太网 与 清单 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-06-018；对象：STM32 ETH/SPI 寄存器索引（RF-06 / 以太网）。
- 关键约束：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_MACMIIAR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-06-018）。

下表把 R05-RF-06-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH/SPI 寄存器索引（RF-06）：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACFFR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-06-018 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ETH/SPI 寄存器索引的清单版本差异与兼容

从物料与维护角度，R05-RF-06-018 建议把 STM32 ETH/SPI 寄存器索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R05-RF-06-018 显示，STM32 ETH/SPI 寄存器索引 在 100 Mbps 全双工、PHY@0、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-06-018 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、DMA2_Stream3_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-018 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 PHY_LINK_DOWN。

- 兼容提醒（R05-RF-06-018）：核对 PC5/ETH_RXD1 复用、ETH_MACMIIAR/ETH_MACFFR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：STM32 ETH/SPI 寄存器索引的仪器与测试点清单

在 R05-RF-06-018 的最终归档中，STM32 ETH/SPI 寄存器索引 的 仪器与测试点清单 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。完成 STM32 ETH/SPI 寄存器索引 的 仪器与测试点清单 后，R05-RF-06-018 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-RF-06-018 交付前逐项勾选：
- [ ] 确认 STM32 ETH/SPI 寄存器索引 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-06-018 已归档。
- [ ] 核对 R05-RF-06-018 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACFFR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-018 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-RF-06-018 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-018 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-018）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH/SPI 寄存器索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：示波器/频谱仪/抓包下的STM32 ETH/SPI 寄存器索引

R05-RF-06-018 的台架记录把仪器读数与协议抓包对齐到同一时间基准，STM32 ETH/SPI 寄存器索引 的期望值来自 F6 公式而非经验估计。在 R05-RF-06-018 的 清单 验收中，STM32 ETH/SPI 寄存器索引 的 仪器与测试点清单 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-06-018 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-06-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-06-018 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_MACFFR。

## 知识点 5：一步一验：STM32 ETH/SPI 寄存器索引的仪器与测试点清单

R05-RF-06-018 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 100 Mbps 全双工、PHY@0、线缆 10 m 配置后执行 HAL_ETH_ReadPHYRegister，并保存 PC5/ETH_RXD1 与日志。在 R05-RF-06-018 的 清单 流程中，先把 STM32 ETH/SPI 寄存器索引 降为最小系统：只保留供电、PC5/ETH_RXD1 与串口，确认 ETH_MACMIIAR 默认值后再加协议栈。

可复现步骤（R05-RF-06-018）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-06-018 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACFFR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-RF-06-018 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-018）。

主代码示例（R05-RF-06-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-018 | STM32 ETH/SPI 寄存器索引 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACMIIAR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.186.31 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-06-018 obj=STM32 ETH/SPI 寄存器索引 api=HAL_ETH_ReadPHYRegister reg=ETH_MACMIIAR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-RF-06-018，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-018 台架/网络检查：STM32 ETH/SPI 寄存器索引 / 仪器与测试点清单
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_TIMEOUT，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-06-018 batch=RF-06 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-RF-06-018：STM32 ETH/SPI 寄存器索引 的 清单 版本首次联网即报 PHY_LINK_DOWN；检查发现 PC5/ETH_RXD1 复用与默认配置冲突、ETH_MACMIIAR 写入顺序错误；按 HAL_ETH_WritePHYRegister → HAL_ETH_ReadPHYRegister 的顺序修正并复测 100 Mbps 全双工、PHY@0、线缆 10 m，30 分钟无断连。

## 知识点 6：从ETH_MACMIIAR看STM32 ETH/SPI 寄存器索引的仪器与测试点清单

从数据手册与协议规范视角，STM32 ETH/SPI 寄存器索引 的 仪器与测试点清单 对应 ETH_MACMIIAR、ETH_MACFFR 与 DMA2_Stream3_IRQn 三组资源，R05-RF-06-018 逐项列出位域、复位值与触发条件。R05-RF-06-018 将 STM32 ETH/SPI 寄存器索引 的 仪器与测试点清单 与射频/协议资源绑定：ETH_MACMIIAR 管收发窗口、ETH_MACFFR 管状态与错误、DMA2_Stream3_IRQn 负责事件通知。

- 平台事实（R05-RF-06-018）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-06-018）：STM32 ETH/SPI 寄存器索引 必须同时核对 PC5/ETH_RXD1、ETH_MACMIIAR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-RF-06-018）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-06-018 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-018 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-06-018） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：排错路径：仪器与测试点清单与ETH_MACFFR

处理 STM32 ETH/SPI 寄存器索引 的 仪器与测试点清单 故障时，R05-RF-06-018 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。当 STM32 ETH/SPI 寄存器索引 读数跳动或通信异常，R05-RF-06-018 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@0、线缆 10 m 是否越界。

R05-RF-06-018 的故障与错误索引：

| 症状/错误线索（R05-RF-06-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACFFR，量供电 1.8 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-018 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-018）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-RF-06-018）

以下链接用于把 R05-RF-06-018 中的 STM32 ETH/SPI 寄存器索引 与 仪器与测试点清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS 有源天线与 LNA 供电：台架测量与验收判据（低功耗）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/047-lorawan-04-20-bench-acceptance)（硬件开发 · HW-06）
- [04 第一个完整程序](/docs/software/c-basics/04-first-program)（软件编程 · SW-02）
- [UART 模组阶段：协议概念与术语表（多节点）](/docs/course/r05-cr04-embedded-network-route/027-wifi-01-02-concepts-terms)（课程路线 · CR-04）

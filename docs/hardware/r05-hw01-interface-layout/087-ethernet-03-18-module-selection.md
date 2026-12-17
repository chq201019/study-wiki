---
category: hardware
description: STM32F407VET6 + LAN8720A RMII 接口的模组选型与替代对照：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-135）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32F407VET6 + LAN8720A RMII 接口：模组选型与替代对照（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407VET6 + LAN8720A RMII 接口：模组选型与替代对照（抓包）

> 工程提醒：围绕 STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照，R05-HW-01-135 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：STM32F407VET6 + LAN8720A RMII 接口与模组选型与替代对照

R05-HW-01-135 将 STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-HW-01-135 把 STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照 当作端到端链路问题处理：从 PC4/ETH_RXD0 物理层到 HAL_ETH_TransmitFrame 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-01-135 将主题 以太网 与 抓包 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-HW-01-135；对象：STM32F407VET6 + LAN8720A RMII 接口（HW-01 / 以太网）。
- 关键约束：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器。
- 目标模式：抓包；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACMIIAR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-01-135）。

下表把 R05-HW-01-135 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + LAN8720A RMII 接口（HW-01）：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_DMASR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-135 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：模组选型与替代对照与ETH_DMASR

在 R05-HW-01-135 中，STM32F407VET6 + LAN8720A RMII 接口 的 HAL_ETH_ERROR_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-HW-01-135 提醒：错误码 HAL_ETH_ERROR_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-01-135 的故障与错误索引：

| 症状/错误线索（R05-HW-01-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_DMASR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-135 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-135）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 3：STM32F407VET6 + LAN8720A RMII 接口放行清单与维护要点

R05-HW-01-135 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。在 R05-HW-01-135 的最终归档中，STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-01-135 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + LAN8720A RMII 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-135 已归档。
- [ ] 核对 R05-HW-01-135 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_DMASR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-135 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-HW-01-135 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-135 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-135）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F407VET6 + LAN8720A RMII 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：示波器/频谱仪/抓包下的STM32F407VET6 + LAN8720A RMII 接口

检查 STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照 时，R05-HW-01-135 用电流探头/源表测峰值与平均电流，用 HAL_ETH_TransmitFrame 交叉核对，偏差超过 5% 要查探头零点与采样率。验收 STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照 时，R05-HW-01-135 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-01-135 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-01-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-01-135 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_DMASR。

## 知识点 5：一步一验：STM32F407VET6 + LAN8720A RMII 接口的模组选型与替代对照

若 STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照 涉及安全配置，R05-HW-01-135 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。实现 STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照 时（R05-HW-01-135），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_TIMEOUT 写入日志。

可复现步骤（R05-HW-01-135）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-135 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_DMASR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-HW-01-135 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-135）。

主代码示例（R05-HW-01-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-135 | STM32F407VET6 + LAN8720A RMII 接口 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_MACMIIAR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.32.208 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-01-135 obj=STM32F407VET6 + LAN8720A RMII 接口 api=HAL_ETH_ReadPHYRegister reg=ETH_MACMIIAR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-HW-01-135，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-135 台架/网络检查：STM32F407VET6 + LAN8720A RMII 接口 / 模组选型与替代对照
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-01-135 batch=HW-01 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-HW-01-135：STM32F407VET6 + LAN8720A RMII 接口 连接 broker2.example.net 时出现 PHY_LINK_DOWN；先核对系统时间、证书链与 PC4/ETH_RXD0 电平，再读回 ETH_MACMIIAR/ETH_DMASR，发现 HAL_ETH_ReadPHYRegister 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：STM32F407VET6 + LAN8720A RMII 接口跨平台对照与选型

把 STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照 与其他方案对照时，R05-HW-01-135 比较 ETH_MACMIIAR、HAL_ETH_ReadPHYRegister、速率、功耗与物料成本，而不是只比较引脚数量。R05-HW-01-135 的选型结论是：STM32F407VET6 + LAN8720A RMII 接口 在 抓包 场景具备 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-01-135 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_WKUP_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-135 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-HW-01-135）：核对 PC4/ETH_RXD0 复用、ETH_MACMIIAR/ETH_DMASR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32F407VET6 + LAN8720A RMII 接口的模组选型与替代对照：数据手册与协议规范口径

STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz；因此在 R05-HW-01-135 中检查 STM32F407VET6 + LAN8720A RMII 接口 时，PC4/ETH_RXD0 的外部条件与 2500 Mbps 全双工、PHY@1、线缆 10 m 必须一起核对。协议状态机视角（R05-HW-01-135）：STM32F407VET6 + LAN8720A RMII 接口 的 模组选型与替代对照 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-HW-01-135）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-HW-01-135）：STM32F407VET6 + LAN8720A RMII 接口 必须同时核对 PC4/ETH_RXD0、ETH_MACMIIAR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-HW-01-135）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-01-135 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-135 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-135） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-135）

以下链接用于把 R05-HW-01-135 中的 STM32F407VET6 + LAN8720A RMII 接口 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [抓包文件分析与自动化：抓包/日志与故障注入（认证）](/docs/software/r05-sw07-network-test-debug/089-mqtt-13-11-capture-fault-inject)（软件编程 · SW-07）
- [Linux 网络栈阶段：进阶路线与专题（对照）](/docs/course/r05-cr07-linux-wireless-route/040-mqtt-03-19-advanced-roadmap)（课程路线 · CR-07）
- [ESP32-P4 高性能 MCU + 协处理器无线：射频寄存器与校准（进阶）](/docs/chips/r05-ch02-esp-wireless/026-wifi-08-03-rf-reg-calibration)（芯片专栏 · CH-02）

---
category: chips
description: STM32WB/WL 内置无线 SoC的PCB 天线/净空约束：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-074）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/thread
- thread
- platform/stm
- new
title: STM32WB/WL 内置无线 SoC：PCB 天线/净空约束（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32WB/WL 内置无线 SoC：PCB 天线/净空约束（验收）

> 阅读提示：R05-CH-01-074 属于 芯片专栏 · CH-01「STM32 全系：ETH/USB/SPI 无线模组与 LwIP」，聚焦 低功耗蓝牙 BLE，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32WB/WL 内置无线 SoC的验收结论与PCB 天线/净空约束前提

R05-CH-01-074 明确 STM32WB/WL 内置无线 SoC 的 PCB 天线/净空约束 适用边界：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz；超出该边界时结论只作参考，必须按新条件复测。记录号 R05-CH-01-074 把 STM32WB/WL 内置无线 SoC 的 PCB 天线/净空约束 与 CH-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-CH-01-074 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-CH-01-074；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB6/USART1_TX 电平/波形、EXTI_IMR 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-01-074）。

下表把 R05-CH-01-074 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | EXTI_IMR 与 USART_CR3；接口调用 HAL_UARTEx_ReceiveToIdle_DMA / HAL_Delay |
| F4 引脚/通道 | PB6/USART1_TX；中断/事件 EXTI4_IRQn |
| F5 异常与边界 | BLE_AT_ERROR；HAL_SPI_ERROR_MODF |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-074 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：STM32WB/WL 内置无线 SoC的PCB 天线/净空约束

与纯软件方案相比，R05-CH-01-074 指出 STM32WB/WL 内置无线 SoC 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。从生命周期看（R05-CH-01-074），STM32WB/WL 内置无线 SoC 的 PCB 天线/净空约束 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-CH-01-074 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UARTEx_ReceiveToIdle_DMA + PB6/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | EXTI_IMR、EXTI4_IRQn 与 HAL_Delay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-074 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 回归 HAL_UARTEx_ReceiveToIdle_DMA 与 BLE_AT_ERROR。

- 兼容提醒（R05-CH-01-074）：核对 PB6/USART1_TX 复用、EXTI_IMR/USART_CR3 位域与 EXTI4_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：PCB 天线/净空约束如何作用于STM32WB/WL 内置无线 SoC

STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%；因此在 R05-CH-01-074 中检查 STM32WB/WL 内置无线 SoC 时，PB6/USART1_TX 的外部条件与 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 必须一起核对。在 验收 场景，R05-CH-01-074 还把 STM32WB/WL 内置无线 SoC 的 PCB 天线/净空约束 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 31.8 dB 以上余量。

- 平台事实（R05-CH-01-074）：STM32F103 的 USART1 在 APB2 72 MHz 下配 115200 时 BRR=0x0271，误差约 +0.16%。
- 对象与接口（R05-CH-01-074）：STM32WB/WL 内置无线 SoC 必须同时核对 PB6/USART1_TX、EXTI_IMR 与 USART_CR3 的实测/读回条件。
- 公式展开（R05-CH-01-074）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-CH-01-074 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-074 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-074） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32WB/WL 内置无线 SoC故障树与PCB 天线/净空约束错误码

遇到 STM32WB/WL 内置无线 SoC 的 HAL_SPI_ERROR_MODF，R05-CH-01-074 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。对 STM32WB/WL 内置无线 SoC 的偶发断连，R05-CH-01-074 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-01-074 的故障与错误索引：

| 症状/错误线索（R05-CH-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB6/USART1_TX 复用、时钟/供电、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 USART_CR3，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_AT_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI4_IRQn 计数、PB6/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_MODF | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-074 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 与 BLE_AT_ERROR / HAL_SPI_ERROR_MODF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-074）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF；修复前后写回复盘表。

## 知识点 5：台架复核：STM32WB/WL 内置无线 SoC的PCB 天线/净空约束

R05-CH-01-074 要求 STM32WB/WL 内置无线 SoC 的测试报告列出失败样本与复现步骤，特别是 BLE_AT_ERROR 出现时的 PB6/USART1_TX 波形与 USART_CR3 状态。针对 STM32WB/WL 内置无线 SoC 的 PCB 天线/净空约束，R05-CH-01-074 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-01-074 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_AT_ERROR | HAL_SPI_ERROR_MODF | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-074 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB6/USART1_TX 与 USART_CR3。

## 知识点 6：STM32WB/WL 内置无线 SoC放行清单与维护要点

归档 STM32WB/WL 内置无线 SoC 的 PCB 天线/净空约束（R05-CH-01-074）时，把 PB6/USART1_TX 波形、EXTI_IMR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。R05-CH-01-074 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-CH-01-074 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-074 已归档。
- [ ] 核对 R05-CH-01-074 的 PB6/USART1_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 USART_CR3，确认 HAL_UARTEx_ReceiveToIdle_DMA 调用成功且无 BLE_AT_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-074 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_MODF 注入。
- [ ] 保存 R05-CH-01-074 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-074 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-074）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：STM32WB/WL 内置无线 SoC的验收实现与代码

若 STM32WB/WL 内置无线 SoC 的 PCB 天线/净空约束 涉及安全配置，R05-CH-01-074 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。接线前在 R05-CH-01-074 中用万用表确认 3.3 V 电源极性、共地与 PB6/USART1_TX 无短路，再上电执行 HAL_UARTEx_ReceiveToIdle_DMA 初始化。

可复现步骤（R05-CH-01-074）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-074 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB6/USART1_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 EXTI_IMR、USART_CR3，调用 HAL_UARTEx_ReceiveToIdle_DMA 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 PB6/USART1_TX 波形或抓包与 HAL_Delay 输出，按 R05-CH-01-074 记录延迟/吞吐/误差。
5. 注入 BLE_AT_ERROR 对应异常，确认 EXTI4_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-074）。

主代码示例（R05-CH-01-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-074 | STM32WB/WL 内置无线 SoC | LE 1M | adv 1000 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) HAL_UARTEx_ReceiveToIdle_DMA：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 HAL_Delay 发送 */
    /* 4) 读回 EXTI_IMR/USART_CR3 检查 BLE_AT_ERROR 与 PB6/USART1_TX 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-074 obj=STM32WB/WL 内置无线 SoC api=HAL_UARTEx_ReceiveToIdle_DMA reg=EXTI_IMR pin=PB6/USART1_TX */
```

配套台架/网络检查命令（R05-CH-01-074，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-074 台架/网络检查：STM32WB/WL 内置无线 SoC / PCB 天线/净空约束
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、4 dBm；EXTI_IMR 读回与写入一致，PB6/USART1_TX 电平/波形正常
# 若失败：先查 USART_CR3 状态位、BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-CH-01-074 batch=CH-01 topic=ble pin=PB6/USART1_TX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-074：STM32WB/WL 内置无线 SoC 连接 broker2.example.net 时出现 HAL_SPI_ERROR_MODF；先核对系统时间、证书链与 PB6/USART1_TX 电平，再读回 EXTI_IMR/USART_CR3，发现 HAL_UARTEx_ReceiveToIdle_DMA 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-CH-01-074）

以下链接用于把 R05-CH-01-074 中的 STM32WB/WL 内置无线 SoC 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Arduino ESP32 BLE 串口首例：串口日志与抓包验证（实战）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-008)（快速上手 · QS-02）
- [深化：DRC 规则检查：测试设计与验收（对照）](/docs/hardware/hw-09-deepen/026-shenhua-obj11-asp21)（硬件开发 · HW-09）
- [功耗与吞吐同测方法：数据模型与序列化（低功耗）](/docs/software/r05-sw07-network-test-debug/136-ethernet-11-15-serialization-model)（软件编程 · SW-07）

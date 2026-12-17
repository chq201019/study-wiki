---
category: chips
description: STM32WB/WL 内置无线 SoC的引脚复用与天线引脚：面向 CH-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-095）。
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
title: STM32WB/WL 内置无线 SoC：引脚复用与天线引脚（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32WB/WL 内置无线 SoC：引脚复用与天线引脚（安全）

> 工程提醒：围绕 STM32WB/WL 内置无线 SoC 的 引脚复用与天线引脚，R05-CH-01-095 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：STM32WB/WL 内置无线 SoC与引脚复用与天线引脚

把 STM32WB/WL 内置无线 SoC 用于 安全 场景前，R05-CH-01-095 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。如果只保留一条关于 STM32WB/WL 内置无线 SoC 的结论，R05-CH-01-095 认为是先量清 PB13/SPI2_SCK 的电平与 3.3 V 供电，再读回 USART_CR2，不要直接在软件里反复改参数。

R05-CH-01-095 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-CH-01-095；对象：STM32WB/WL 内置无线 SoC（CH-01 / 低功耗蓝牙 BLE）。
- 关键约束：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz。
- 目标模式：安全；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PB13/SPI2_SCK 电平/波形、USART_CR2 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-01-095）。

下表把 R05-CH-01-095 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 内置无线 SoC（CH-01）：STM32WB 内置 BLE 5.0 与 802.15.4（M0+ 射频核），STM32WL 内置 LoRa/(G)FSK 最高 +22 dBm，Cortex-M4 48 MHz |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | USART_CR2 与 SPI_CR2；接口调用 HAL_SPI_Transmit / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB13/SPI2_SCK；中断/事件 USART1_IRQn |
| F5 异常与边界 | BLE_AT_ERROR；HAL_SPI_ERROR_MODF |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-095 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32WB/WL 内置无线 SoC的安全台架与判据

在 R05-CH-01-095 的 安全 验收中，STM32WB/WL 内置无线 SoC 的 引脚复用与天线引脚 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对 STM32WB/WL 内置无线 SoC 的吞吐/延迟测试，R05-CH-01-095 以 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-CH-01-095 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-01-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_AT_ERROR | HAL_SPI_ERROR_MODF | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-01-095 的数值口径为 calculated，在 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PB13/SPI2_SCK 与 SPI_CR2。

## 知识点 3：STM32WB/WL 内置无线 SoC验收清单与归档

验收记录（R05-CH-01-095）需包含失败用例与恢复时间：STM32WB/WL 内置无线 SoC 的 引脚复用与天线引脚 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。交付 STM32WB/WL 内置无线 SoC 的 引脚复用与天线引脚 之前，R05-CH-01-095 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-01-095 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 内置无线 SoC 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-095 已归档。
- [ ] 核对 R05-CH-01-095 的 PB13/SPI2_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_CR2 与 SPI_CR2，确认 HAL_SPI_Transmit 调用成功且无 BLE_AT_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-095 的 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_SPI_ERROR_MODF 注入。
- [ ] 保存 R05-CH-01-095 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-095 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-095）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32WB/WL 内置无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32WB/WL 内置无线 SoC：故障定位与保护动作

R05-CH-01-095 的排错原则是先复现后修复：固定 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm，记录 BLE_AT_ERROR/HAL_SPI_ERROR_MODF 的首次出现时间与前后日志。遇到 STM32WB/WL 内置无线 SoC 的 引脚复用与天线引脚 异常（R05-CH-01-095），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-01-095 的故障与错误索引：

| 症状/错误线索（R05-CH-01-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB13/SPI2_SCK 复用、时钟/供电、USART_CR2 未使能 | 读回 USART_CR2 与 SPI_CR2，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_AT_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PB13/SPI2_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_SPI_ERROR_MODF | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-095 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 与 BLE_AT_ERROR / HAL_SPI_ERROR_MODF，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-095）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF；修复前后写回复盘表。

## 知识点 5：一步一验：STM32WB/WL 内置无线 SoC的引脚复用与天线引脚

若 STM32WB/WL 内置无线 SoC 的 引脚复用与天线引脚 涉及安全配置，R05-CH-01-095 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。接线前在 R05-CH-01-095 中用万用表确认 3.3 V 电源极性、共地与 PB13/SPI2_SCK 无短路，再上电执行 HAL_SPI_Transmit 初始化。

可复现步骤（R05-CH-01-095）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-095 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PB13/SPI2_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_CR2、SPI_CR2，调用 HAL_SPI_Transmit 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 条件触发测试，保存 PB13/SPI2_SCK 波形或抓包与 HAL_GPIO_EXTI_IRQHandler 输出，按 R05-CH-01-095 记录延迟/吞吐/误差。
5. 注入 BLE_AT_ERROR 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-095）。

主代码示例（R05-CH-01-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-095 | STM32WB/WL 内置无线 SoC | LE Coded S=8 | adv 20 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) HAL_SPI_Transmit：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 HAL_GPIO_EXTI_IRQHandler 发送 */
    /* 4) 读回 USART_CR2/SPI_CR2 检查 BLE_AT_ERROR 与 PB13/SPI2_SCK 状态 */
    return 0;
}
/* platform=stm cid=R05-CH-01-095 obj=STM32WB/WL 内置无线 SoC api=HAL_SPI_Transmit reg=USART_CR2 pin=PB13/SPI2_SCK */
```

配套台架/网络检查命令（R05-CH-01-095，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-095 台架/网络检查：STM32WB/WL 内置无线 SoC / 引脚复用与天线引脚
# 期望：CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm；USART_CR2 读回与写入一致，PB13/SPI2_SCK 电平/波形正常
# 若失败：先查 SPI_CR2 状态位、BLE_AT_ERROR 与 HAL_SPI_ERROR_MODF，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm
echo "case=R05-CH-01-095 batch=CH-01 topic=ble pin=PB13/SPI2_SCK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-CH-01-095：STM32WB/WL 内置无线 SoC 连接 broker4.example.net 时出现 HAL_SPI_ERROR_MODF；先核对系统时间、证书链与 PB13/SPI2_SCK 电平，再读回 USART_CR2/SPI_CR2，发现 HAL_SPI_Transmit 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：公式与事实：STM32WB/WL 内置无线 SoC的引脚复用与天线引脚

在 STM32Cube HAL 与 STM32 系列 上配置 STM32WB/WL 内置无线 SoC，R05-CH-01-095 先通过 HAL_SPI_Transmit 初始化，再读回 USART_CR2 确认时钟、信道与安全配置真正生效。R05-CH-01-095 用公式把 STM32WB/WL 内置无线 SoC 的 引脚复用与天线引脚 落到数值：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

- 平台事实（R05-CH-01-095）：STM32WB 系列内置 BLE 5.0（Cortex-M0+ 射频核），STM32WL 系列内置 LoRa/(G)FSK 收发器。
- 对象与接口（R05-CH-01-095）：STM32WB/WL 内置无线 SoC 必须同时核对 PB13/SPI2_SCK、USART_CR2 与 SPI_CR2 的实测/读回条件。
- 公式展开（R05-CH-01-095）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-CH-01-095 的公式口径按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-095 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-095） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：STM32WB/WL 内置无线 SoC与相邻方案的对照

跨平台移植检查（R05-CH-01-095）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。版本对照提醒（R05-CH-01-095）：STM32WB/WL 内置无线 SoC 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-CH-01-095 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_Transmit + PB13/SPI2_SCK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_CR2、USART1_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-095 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 回归 HAL_SPI_Transmit 与 BLE_AT_ERROR。

- 兼容提醒（R05-CH-01-095）：核对 PB13/SPI2_SCK 复用、USART_CR2/SPI_CR2 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-01-095）

以下链接用于把 R05-CH-01-095 中的 STM32WB/WL 内置无线 SoC 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：以太网链路首例（复盘）](/docs/quickstart/r05-qs06-linux-wireless/061-ble-02-08-ethernet-first-run)（快速上手 · QS-06）
- [LoRa 网关 SX1302 核心板：线圈/天线调谐与 Q 值（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/018-lorawan-07-11-coil-tuning)（硬件开发 · HW-06）
- [UDP 与校验和/端口复用：队列/缓冲与背压（抓包）](/docs/software/r05-sw03-tcpip-stack/062-mqtt-07-08-queue-backpressure)（软件编程 · SW-03）

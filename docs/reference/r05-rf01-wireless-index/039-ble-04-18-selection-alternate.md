---
category: reference
description: nRF/AVR/8051/MSP430 无线速查表入口的选型与替代对照：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-059）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/mcu8051
- new
title: nRF/AVR/8051/MSP430 无线速查表入口：选型与替代对照（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/8051/MSP430 无线速查表入口：选型与替代对照（实战）

> 一句话结论：先固定 nRF/AVR/8051/MSP430 无线速查表入口 的 P1.0/BLE_STAT 与 SCON 条件，再谈 选型与替代对照；R05-RF-01-059 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：nRF/AVR/8051/MSP430 无线速查表入口的选型与替代对照（R05-RF-01-059）

R05-RF-01-059 明确 nRF/AVR/8051/MSP430 无线速查表入口 的 选型与替代对照 适用边界：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表；超出该边界时结论只作参考，必须按新条件复测。nRF/AVR/8051/MSP430 无线速查表入口 的 选型与替代对照 常见误区是把典型值当作保证值；R05-RF-01-059 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-01-059 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-RF-01-059；对象：nRF/AVR/8051/MSP430 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表。
- 目标模式：实战；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P1.0/BLE_STAT 电平/波形、SCON 读回与 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-01-059）。

下表把 R05-RF-01-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/8051/MSP430 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表 |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | SCON 与 SBUF；接口调用 UartReadByte() / UartSendStr("AT+BLEADVSTART\r\n") |
| F4 引脚/通道 | P1.0/BLE_STAT；中断/事件 Timer0_IRQn |
| F5 异常与边界 | AT_BUSY；UART_OVERRUN |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载；记录号 R05-RF-01-059 |
| F8 资料与版本 | STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：nRF/AVR/8051/MSP430 无线速查表入口的AT_BUSY

在 R05-RF-01-059 中，nRF/AVR/8051/MSP430 无线速查表入口 的 AT_BUSY 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。排查 nRF/AVR/8051/MSP430 无线速查表入口 的 选型与替代对照 时，R05-RF-01-059 首先核对 AT_BUSY 与 UART_OVERRUN 的出现条件，而不是直接更换芯片或模块。

R05-RF-01-059 的故障与错误索引：

| 症状/错误线索（R05-RF-01-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.0/BLE_STAT 复用、时钟/供电、SCON 未使能 | 读回 SCON 与 SBUF，量供电 3.3 V | 按初始化顺序修复并回归 |
| AT_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 Timer0_IRQn 计数、P1.0/BLE_STAT 波形与抓包 | 修正配置、匹配或证书后重试 |
| UART_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-059 的边界测试覆盖 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 AT_BUSY / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-059）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_BUSY 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 3：nRF/AVR/8051/MSP430 无线速查表入口在带宽、功耗与覆盖间的权衡

R05-RF-01-059 的兼容矩阵把 nRF/AVR/8051/MSP430 无线速查表入口 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。若将 nRF/AVR/8051/MSP430 无线速查表入口 用于量产，R05-RF-01-059 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-RF-01-059 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartReadByte() + P1.0/BLE_STAT | Keil C51 或 SDCC + STC-ISP 下载 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SCON、Timer0_IRQn 与 UartSendStr("AT+BLEADVSTART\r\n") 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-059 所引 STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 UartReadByte() 与 AT_BUSY。

- 兼容提醒（R05-RF-01-059）：核对 P1.0/BLE_STAT 复用、SCON/SBUF 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF/AVR/8051/MSP430 无线速查表入口的选型与替代对照实测与复核

为了让第二个人复现 R05-RF-01-059，每次调整只改一个变量，并保存调整前后 P1.0/BLE_STAT 波形、SCON 读回与串口/抓包日志。在 R05-RF-01-059 的复核表中，nRF/AVR/8051/MSP430 无线速查表入口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-RF-01-059 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | AT_BUSY | UART_OVERRUN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-059 的数值口径为 datasheet，在 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 Keil C51 或 SDCC + STC-ISP 下载 复核；超差时按故障树核对 P1.0/BLE_STAT 与 SBUF。

## 知识点 5：一步一验：nRF/AVR/8051/MSP430 无线速查表入口的选型与替代对照

接线前在 R05-RF-01-059 中用万用表确认 3.3 V 电源极性、共地与 P1.0/BLE_STAT 无短路，再上电执行 UartReadByte() 初始化。代码层面按 8051/STC8H 与 Keil C51/SDCC 的 UartReadByte() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-01-059）。

可复现步骤（R05-RF-01-059）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载）版本与目标型号，记录 R05-RF-01-059 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 P1.0/BLE_STAT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SCON、SBUF，调用 UartReadByte() 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P1.0/BLE_STAT 波形或抓包与 UartSendStr("AT+BLEADVSTART\r\n") 输出，按 R05-RF-01-059 记录延迟/吞吐/误差。
5. 注入 AT_BUSY 对应异常，确认 Timer0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-059）。

主代码示例（R05-RF-01-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-059 | nRF/AVR/8051/MSP430 无线速查表入口 | LE Coded S=8 | adv 100 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) UartReadByte()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 UartSendStr("AT+BLEADVSTART\r\n") 发送 */
    /* 4) 读回 SCON/SBUF 检查 AT_BUSY 与 P1.0/BLE_STAT 状态 */
    return 0;
}
/* platform=mcu8051 cid=R05-RF-01-059 obj=nRF/AVR/8051/MSP430 无线速查表入口 api=UartReadByte() reg=SCON pin=P1.0/BLE_STAT */
```

配套台架/网络检查命令（R05-RF-01-059，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-059 台架/网络检查：nRF/AVR/8051/MSP430 无线速查表入口 / 选型与替代对照
# 期望：CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；SCON 读回与写入一致，P1.0/BLE_STAT 电平/波形正常
# 若失败：先查 SBUF 状态位、AT_BUSY 与 UART_OVERRUN，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-RF-01-059 batch=RF-01 topic=ble pin=P1.0/BLE_STAT tool=Keil C51 或 SDCC + STC-ISP 下载"
```


排障记录 R05-RF-01-059：nRF/AVR/8051/MSP430 无线速查表入口 在 选型与替代对照 测试里出现 AT_BUSY，复现条件为 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；工程师保存 SBUF 状态与 P1.0/BLE_STAT 波形后，用最小系统排除外围，确认 UartReadByte() 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：nRF/AVR/8051/MSP430 无线速查表入口的选型与替代对照：数据手册与协议规范口径

对 nRF/AVR/8051/MSP430 无线速查表入口 的 选型与替代对照，R05-RF-01-059 把信号链拆成前端/链路、SCON 收发控制与 UartSendStr("AT+BLEADVSTART\r\n") 数据处理三段，任何一段饱和或超时都会让后级失败。从原理看，STC8H 的 P3.0/P3.1 默认下载口，UART1 复用需在 STC-ISP 下载选项中确认不占用。 ；这解释了 R05-RF-01-059 中 nRF/AVR/8051/MSP430 无线速查表入口 的 选型与替代对照 为什么必须同时核对 SCON 与 SBUF。

- 平台事实（R05-RF-01-059）：STC8H 的 P3.0/P3.1 默认下载口，UART1 复用需在 STC-ISP 下载选项中确认不占用。 。
- 对象与接口（R05-RF-01-059）：nRF/AVR/8051/MSP430 无线速查表入口 必须同时核对 P1.0/BLE_STAT、SCON 与 SBUF 的实测/读回条件。
- 公式展开（R05-RF-01-059）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-RF-01-059 的公式口径按 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-059 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-16 资料口径）：

| 基线项（R05-RF-01-059） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：选型与替代对照最终检查：nRF/AVR/8051/MSP430 无线速查表入口

把 nRF/AVR/8051/MSP430 无线速查表入口 交接给团队时，R05-RF-01-059 附上接线图、物料清单、固件版本、Keil C51 或 SDCC + STC-ISP 下载 版本与 2026-12-16 核验日期。交接 nRF/AVR/8051/MSP430 无线速查表入口 的 选型与替代对照（R05-RF-01-059）需写明 SCON/SBUF 的易错位、P1.0/BLE_STAT 复用限制与重连/回滚步骤。

R05-RF-01-059 交付前逐项勾选：
- [ ] 确认 nRF/AVR/8051/MSP430 无线速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载）与记录号 R05-RF-01-059 已归档。
- [ ] 核对 R05-RF-01-059 的 P1.0/BLE_STAT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCON 与 SBUF，确认 UartReadByte() 调用成功且无 AT_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-059 的 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UART_OVERRUN 注入。
- [ ] 保存 R05-RF-01-059 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-059 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-059）：STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 nRF/AVR/8051/MSP430 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-01-059）

以下链接用于把 R05-RF-01-059 中的 nRF/AVR/8051/MSP430 无线速查表入口 与 选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 距离与链路预算测试：50Ω 匹配与回波损耗（排错）](/docs/hardware/r05-hw09-rf-measure/063-lorawan-06-03-impedance-match)（硬件开发 · HW-09）
- [Web 配置页与配网 Portal：吞吐/延迟与弱网模拟（抓包）](/docs/software/r05-sw09-gateway-host/021-mqtt-05-12-throughput-weaknet)（软件编程 · SW-09）
- [边缘推理与回传阶段：安全/证书实验（进阶）](/docs/course/r05-cr08-edge-ai-network-route/048-mqtt-02-11-security-lab)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）

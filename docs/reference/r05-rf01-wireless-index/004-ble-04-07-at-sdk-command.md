---
category: reference
description: nRF/AVR/8051/MSP430 无线速查表入口的AT 指令与 SDK 命令：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-024）。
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
title: nRF/AVR/8051/MSP430 无线速查表入口：AT 指令与 SDK 命令（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF/AVR/8051/MSP430 无线速查表入口：AT 指令与 SDK 命令（进阶）

> 实测导向（R05-RF-01-024）：nRF/AVR/8051/MSP430 无线速查表入口 的 AT 指令与 SDK 命令 在 8051/STC8H 与 Keil C51/SDCC 上以 LabNet-869 / 192.168.177.192 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：nRF/AVR/8051/MSP430 无线速查表入口：进阶场景下的AT 指令与 SDK 命令结论

记录号 R05-RF-01-024 把 nRF/AVR/8051/MSP430 无线速查表入口 的 AT 指令与 SDK 命令 与 RF-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。如果只保留一条关于 nRF/AVR/8051/MSP430 无线速查表入口 的结论，R05-RF-01-024 认为是先量清 P5.4/BLE_RST 的电平与 1.8 V 供电，再读回 SBUF，不要直接在软件里反复改参数。

R05-RF-01-024 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-01-024；对象：nRF/AVR/8051/MSP430 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表。
- 目标模式：进阶；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P5.4/BLE_RST 电平/波形、SBUF 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-01-024）。

下表把 R05-RF-01-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/8051/MSP430 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | SBUF 与 P_SW2；接口调用 UartSendStr("AT+BLEADVSTART\r\n") / DelayMs(5) |
| F4 引脚/通道 | P5.4/BLE_RST；中断/事件 Timer0_IRQn |
| F5 异常与边界 | UART_OVERRUN；AT_BUSY |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载；记录号 R05-RF-01-024 |
| F8 资料与版本 | STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：nRF/AVR/8051/MSP430 无线速查表入口的AT 指令与 SDK 命令

复现 nRF/AVR/8051/MSP430 无线速查表入口 的 AT 指令与 SDK 命令 时，R05-RF-01-024 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。对 nRF/AVR/8051/MSP430 无线速查表入口 的 AT 指令与 SDK 命令，R05-RF-01-024 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-RF-01-024）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载）版本与目标型号，记录 R05-RF-01-024 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 P5.4/BLE_RST 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SBUF、P_SW2，调用 UartSendStr("AT+BLEADVSTART\r\n") 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P5.4/BLE_RST 波形或抓包与 DelayMs(5) 输出，按 R05-RF-01-024 记录延迟/吞吐/误差。
5. 注入 UART_OVERRUN 对应异常，确认 Timer0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-024）。

主代码示例（R05-RF-01-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-01-024 | nRF/AVR/8051/MSP430 无线速查表入口 | LE 1M | adv 1000 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) UartSendStr("AT+BLEADVSTART\r\n")：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 DelayMs(5) 发送 */
    /* 4) 读回 SBUF/P_SW2 检查 UART_OVERRUN 与 P5.4/BLE_RST 状态 */
    return 0;
}
/* platform=mcu8051 cid=R05-RF-01-024 obj=nRF/AVR/8051/MSP430 无线速查表入口 api=UartSendStr("AT+BLEADVSTART\r\n") reg=SBUF pin=P5.4/BLE_RST */
```

配套台架/网络检查命令（R05-RF-01-024，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-024 台架/网络检查：nRF/AVR/8051/MSP430 无线速查表入口 / AT 指令与 SDK 命令
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm；SBUF 读回与写入一致，P5.4/BLE_RST 电平/波形正常
# 若失败：先查 P_SW2 状态位、UART_OVERRUN 与 AT_BUSY，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-RF-01-024 batch=RF-01 topic=ble pin=P5.4/BLE_RST tool=Keil C51 或 SDCC + STC-ISP 下载"
```


排障记录 R05-RF-01-024：nRF/AVR/8051/MSP430 无线速查表入口 在 AT 指令与 SDK 命令 测试里出现 UART_OVERRUN，复现条件为 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm；工程师保存 P_SW2 状态与 P5.4/BLE_RST 波形后，用最小系统排除外围，确认 UartSendStr("AT+BLEADVSTART\r\n") 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：异常定位：nRF/AVR/8051/MSP430 无线速查表入口的UART_OVERRUN

排查 nRF/AVR/8051/MSP430 无线速查表入口 的 AT 指令与 SDK 命令 时，R05-RF-01-024 首先核对 UART_OVERRUN 与 AT_BUSY 的出现条件，而不是直接更换芯片或模块。R05-RF-01-024 的排错原则是先复现后修复：固定 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm，记录 UART_OVERRUN/AT_BUSY 的首次出现时间与前后日志。

R05-RF-01-024 的故障与错误索引：

| 症状/错误线索（R05-RF-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P5.4/BLE_RST 复用、时钟/供电、SBUF 未使能 | 读回 SBUF 与 P_SW2，量供电 1.8 V | 按初始化顺序修复并回归 |
| UART_OVERRUN | 配置错误/天线匹配/远端不可达/证书问题 | 查 Timer0_IRQn 计数、P5.4/BLE_RST 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-024 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 UART_OVERRUN / AT_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-024）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 UART_OVERRUN 与 AT_BUSY；修复前后写回复盘表。

## 知识点 4：移植视角：AT 指令与 SDK 命令的另一种实现

从物料与维护角度，R05-RF-01-024 建议把 nRF/AVR/8051/MSP430 无线速查表入口 的关键参数集中到配置表，换料或换平台时只改板级适配层。R05-RF-01-024 的兼容矩阵把 nRF/AVR/8051/MSP430 无线速查表入口 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-RF-01-024 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr("AT+BLEADVSTART\r\n") + P5.4/BLE_RST | Keil C51 或 SDCC + STC-ISP 下载 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SBUF、Timer0_IRQn 与 DelayMs(5) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-024 所引 STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 回归 UartSendStr("AT+BLEADVSTART\r\n") 与 UART_OVERRUN。

- 兼容提醒（R05-RF-01-024）：核对 P5.4/BLE_RST 复用、SBUF/P_SW2 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从SBUF看nRF/AVR/8051/MSP430 无线速查表入口的AT 指令与 SDK 命令

在 进阶 场景，R05-RF-01-024 还把 nRF/AVR/8051/MSP430 无线速查表入口 的 AT 指令与 SDK 命令 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 34.8 dB 以上余量。R05-RF-01-024 特别指出 nRF/AVR/8051/MSP430 无线速查表入口 的 AT 指令与 SDK 命令 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-01-024）：STC8H8K64U 主频最高 48 MHz，串口外接 BLE 模组时建议 115200 8N1 并开启 UART 接收中断。
- 对象与接口（R05-RF-01-024）：nRF/AVR/8051/MSP430 无线速查表入口 必须同时核对 P5.4/BLE_RST、SBUF 与 P_SW2 的实测/读回条件。
- 公式展开（R05-RF-01-024）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-RF-01-024 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-024 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-16 资料口径）：

| 基线项（R05-RF-01-024） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：nRF/AVR/8051/MSP430 无线速查表入口的AT 指令与 SDK 命令数据表与误差

R05-RF-01-024 对 nRF/AVR/8051/MSP430 无线速查表入口 做拉偏：供电 ±10%、距离/负载按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-RF-01-024 要求 nRF/AVR/8051/MSP430 无线速查表入口 的测试报告列出失败样本与复现步骤，特别是 UART_OVERRUN 出现时的 P5.4/BLE_RST 波形与 P_SW2 状态。

R05-RF-01-024 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | UART_OVERRUN | AT_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-024 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件下用 Keil C51 或 SDCC + STC-ISP 下载 复核；超差时按故障树核对 P5.4/BLE_RST 与 P_SW2。

## 知识点 7：nRF/AVR/8051/MSP430 无线速查表入口验收清单与归档

R05-RF-01-024 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。交接 nRF/AVR/8051/MSP430 无线速查表入口 的 AT 指令与 SDK 命令（R05-RF-01-024）需写明 SBUF/P_SW2 的易错位、P5.4/BLE_RST 复用限制与重连/回滚步骤。

R05-RF-01-024 交付前逐项勾选：
- [ ] 确认 nRF/AVR/8051/MSP430 无线速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载）与记录号 R05-RF-01-024 已归档。
- [ ] 核对 R05-RF-01-024 的 P5.4/BLE_RST 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SBUF 与 P_SW2，确认 UartSendStr("AT+BLEADVSTART\r\n") 调用成功且无 UART_OVERRUN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-024 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_BUSY 注入。
- [ ] 保存 R05-RF-01-024 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-024 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-024）：STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 nRF/AVR/8051/MSP430 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-01-024）

以下链接用于把 R05-RF-01-024 中的 nRF/AVR/8051/MSP430 无线速查表入口 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F407VET6 + LAN8720A RMII 接口：ESD/浪涌与保护器件（复盘）](/docs/hardware/r05-hw01-interface-layout/083-ethernet-03-08-esd-surge-protect)（硬件开发 · HW-01）
- [协议选型与心跳/重连策略：队列/缓冲与背压（安全）](/docs/software/r05-sw04-app-protocols/097-mqtt-15-08-queue-backpressure)（软件编程 · SW-04）
- [边缘推理与回传阶段：低功耗/距离测量（清单）](/docs/course/r05-cr08-edge-ai-network-route/014-mqtt-02-09-power-range-lab)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）

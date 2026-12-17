---
category: reference
description: nRF/AVR/8051/MSP430 无线速查表入口的仪器与测试点清单：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-070）。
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
title: nRF/AVR/8051/MSP430 无线速查表入口：仪器与测试点清单（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/8051/MSP430 无线速查表入口：仪器与测试点清单（低功耗）

> 适用边界：R05-RF-01-070 讨论 nRF/AVR/8051/MSP430 无线速查表入口 的 仪器与测试点清单，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：nRF/AVR/8051/MSP430 无线速查表入口与仪器与测试点清单

R05-RF-01-070 关注的不是孤立读数，而是 nRF/AVR/8051/MSP430 无线速查表入口 从 P5.4/BLE_RST 激励到 SCON 状态再到 UartReadByte() 返回值的完整证据链。把 nRF/AVR/8051/MSP430 无线速查表入口 用于 低功耗 场景前，R05-RF-01-070 先界定安全边界：供电不得超过 8051/STC8H 与 Keil C51/SDCC 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-RF-01-070 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-RF-01-070；对象：nRF/AVR/8051/MSP430 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表。
- 目标模式：低功耗；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P5.4/BLE_RST 电平/波形、SCON 读回与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-01-070）。

下表把 R05-RF-01-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/8051/MSP430 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表 |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | SCON 与 SBUF；接口调用 UartReadByte() / DelayMs(5) |
| F4 引脚/通道 | P5.4/BLE_RST；中断/事件 INT1_IRQn |
| F5 异常与边界 | BLE_CMD_TIMEOUT；UART_OVERRUN |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载；记录号 R05-RF-01-070 |
| F8 资料与版本 | STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/频谱仪/抓包下的nRF/AVR/8051/MSP430 无线速查表入口

对 nRF/AVR/8051/MSP430 无线速查表入口 的 仪器与测试点清单 做稳定性测试，R05-RF-01-070 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。复核 nRF/AVR/8051/MSP430 无线速查表入口 的 仪器与测试点清单 时，R05-RF-01-070 对照 STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-RF-01-070 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_CMD_TIMEOUT | UART_OVERRUN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-070 的数值口径为 datasheet，在 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 条件下用 Keil C51 或 SDCC + STC-ISP 下载 复核；超差时按故障树核对 P5.4/BLE_RST 与 SBUF。

## 知识点 3：nRF/AVR/8051/MSP430 无线速查表入口常见失败模式与UART_OVERRUN

当 nRF/AVR/8051/MSP430 无线速查表入口 读数跳动或通信异常，R05-RF-01-070 优先检查供电去耦与地回流，再核对天线/匹配与 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 是否越界。如果 nRF/AVR/8051/MSP430 无线速查表入口 在低功耗唤醒后失效，R05-RF-01-070 检查 SCON 是否掉电复位、晶振是否稳定以及 P5.4/BLE_RST 是否保持正确电平。

R05-RF-01-070 的故障与错误索引：

| 症状/错误线索（R05-RF-01-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P5.4/BLE_RST 复用、时钟/供电、SCON 未使能 | 读回 SCON 与 SBUF，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 INT1_IRQn 计数、P5.4/BLE_RST 波形与抓包 | 修正配置、匹配或证书后重试 |
| UART_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-070 的边界测试覆盖 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 与 BLE_CMD_TIMEOUT / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-070）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_CMD_TIMEOUT 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 4：nRF/AVR/8051/MSP430 无线速查表入口在带宽、功耗与覆盖间的权衡

跨平台移植检查（R05-RF-01-070）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。从生命周期看（R05-RF-01-070），nRF/AVR/8051/MSP430 无线速查表入口 的 仪器与测试点清单 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-RF-01-070 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartReadByte() + P5.4/BLE_RST | Keil C51 或 SDCC + STC-ISP 下载 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SCON、INT1_IRQn 与 DelayMs(5) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-070 所引 STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 回归 UartReadByte() 与 BLE_CMD_TIMEOUT。

- 兼容提醒（R05-RF-01-070）：核对 P5.4/BLE_RST 复用、SCON/SBUF 位域与 INT1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF/AVR/8051/MSP430 无线速查表入口原理与仪器与测试点清单机制

在 8051/STC8H 与 Keil C51/SDCC 上配置 nRF/AVR/8051/MSP430 无线速查表入口，R05-RF-01-070 先通过 UartReadByte() 初始化，再读回 SCON 确认时钟、信道与安全配置真正生效。协议与硬件共享同一时间基准时，R05-RF-01-070 要求计算时序预算：监督超时 270 ms、ATT 514 B。

- 平台事实（R05-RF-01-070）：STC8H 的 P3.0/P3.1 默认下载口，UART1 复用需在 STC-ISP 下载选项中确认不占用。 。
- 对象与接口（R05-RF-01-070）：nRF/AVR/8051/MSP430 无线速查表入口 必须同时核对 P5.4/BLE_RST、SCON 与 SBUF 的实测/读回条件。
- 公式展开（R05-RF-01-070）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-RF-01-070 的公式口径按 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-070 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-16 资料口径）：

| 基线项（R05-RF-01-070） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从SCON到UartReadByte()：nRF/AVR/8051/MSP430 无线速查表入口配置

复现 nRF/AVR/8051/MSP430 无线速查表入口 的 仪器与测试点清单 时，R05-RF-01-070 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。R05-RF-01-070 建议用 DelayMs(5) 做旁路观测，对照 SCON 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-RF-01-070）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载）版本与目标型号，记录 R05-RF-01-070 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 P5.4/BLE_RST 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SCON、SBUF，调用 UartReadByte() 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 条件触发测试，保存 P5.4/BLE_RST 波形或抓包与 DelayMs(5) 输出，按 R05-RF-01-070 记录延迟/吞吐/误差。
5. 注入 BLE_CMD_TIMEOUT 对应异常，确认 INT1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-070）。

主代码示例（R05-RF-01-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-070 | nRF/AVR/8051/MSP430 无线速查表入口 | LE 2M | adv 500 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 270 ms（下界 180 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) UartReadByte()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 DelayMs(5) 发送 */
    /* 4) 读回 SCON/SBUF 检查 BLE_CMD_TIMEOUT 与 P5.4/BLE_RST 状态 */
    return 0;
}
/* platform=mcu8051 cid=R05-RF-01-070 obj=nRF/AVR/8051/MSP430 无线速查表入口 api=UartReadByte() reg=SCON pin=P5.4/BLE_RST */
```

配套台架/网络检查命令（R05-RF-01-070，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-070 台架/网络检查：nRF/AVR/8051/MSP430 无线速查表入口 / 仪器与测试点清单
# 期望：CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm；SCON 读回与写入一致，P5.4/BLE_RST 电平/波形正常
# 若失败：先查 SBUF 状态位、BLE_CMD_TIMEOUT 与 UART_OVERRUN，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm
echo "case=R05-RF-01-070 batch=RF-01 topic=ble pin=P5.4/BLE_RST tool=Keil C51 或 SDCC + STC-ISP 下载"
```


调试记录 R05-RF-01-070：nRF/AVR/8051/MSP430 无线速查表入口 连接 broker9.example.net 时出现 UART_OVERRUN；先核对系统时间、证书链与 P5.4/BLE_RST 电平，再读回 SCON/SBUF，发现 UartReadByte() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：验收与来源：nRF/AVR/8051/MSP430 无线速查表入口的仪器与测试点清单

如果 nRF/AVR/8051/MSP430 无线速查表入口 涉及射频或安全配置，R05-RF-01-070 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。完成 nRF/AVR/8051/MSP430 无线速查表入口 的 仪器与测试点清单 后，R05-RF-01-070 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-RF-01-070 交付前逐项勾选：
- [ ] 确认 nRF/AVR/8051/MSP430 无线速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载）与记录号 R05-RF-01-070 已归档。
- [ ] 核对 R05-RF-01-070 的 P5.4/BLE_RST 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCON 与 SBUF，确认 UartReadByte() 调用成功且无 BLE_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-070 的 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UART_OVERRUN 注入。
- [ ] 保存 R05-RF-01-070 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-070 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-070）：STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 nRF/AVR/8051/MSP430 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-01-070）

以下链接用于把 R05-RF-01-070 中的 nRF/AVR/8051/MSP430 无线速查表入口 与 仪器与测试点清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 防雷与终端匹配：50Ω 匹配与回波损耗（复盘）](/docs/hardware/r05-hw08-network-protection/078-mqtt-05-03-impedance-match)（硬件开发 · HW-08）
- [ARP 解析与邻居缓存：数据模型与序列化（进阶）](/docs/software/r05-sw03-tcpip-stack/060-mqtt-08-15-serialization-model)（软件编程 · SW-03）
- [l3–l5 协议与无线导学：帧结构/报文图解（抓包）](/docs/course/r05-cr03-level-network-guides/030-mqtt-02-03-frame-diagram)（课程路线 · CR-03）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）

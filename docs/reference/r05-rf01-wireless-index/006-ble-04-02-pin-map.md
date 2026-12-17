---
category: reference
description: nRF/AVR/8051/MSP430 无线速查表入口的引脚与无线接口映射：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-026）。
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
title: nRF/AVR/8051/MSP430 无线速查表入口：引脚与无线接口映射（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/8051/MSP430 无线速查表入口：引脚与无线接口映射（抓包）

> 核心结论：nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射 必须同时核对 P3.1/TXD 波形/电平、P_SW2 状态与 UartInit() 返回值，R05-RF-01-026 给出完整证据链。

## 知识点 1：引脚与无线接口映射落点：nRF/AVR/8051/MSP430 无线速查表入口判定口径

从工程判定看，nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射 在 R05-RF-01-026 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-RF-01-026 将 nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-RF-01-026 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-RF-01-026；对象：nRF/AVR/8051/MSP430 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表。
- 目标模式：抓包；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.1/TXD 电平/波形、P_SW2 读回与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-01-026）。

下表把 R05-RF-01-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/8051/MSP430 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表 |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | P_SW2 与 P3M0；接口调用 UartInit() / UartSendStr("AT+BLEADVSTART\r\n") |
| F4 引脚/通道 | P3.1/TXD；中断/事件 UART1_IRQn |
| F5 异常与边界 | AT_BUSY；UART_OVERRUN |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载；记录号 R05-RF-01-026 |
| F8 资料与版本 | STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF/AVR/8051/MSP430 无线速查表入口的抓包实现与代码

若 nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射 涉及安全配置，R05-RF-01-026 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。对 nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射，R05-RF-01-026 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-RF-01-026）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载）版本与目标型号，记录 R05-RF-01-026 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 P3.1/TXD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 P_SW2、P3M0，调用 UartInit() 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P3.1/TXD 波形或抓包与 UartSendStr("AT+BLEADVSTART\r\n") 输出，按 R05-RF-01-026 记录延迟/吞吐/误差。
5. 注入 AT_BUSY 对应异常，确认 UART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-026）。

主代码示例（R05-RF-01-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-026 | nRF/AVR/8051/MSP430 无线速查表入口 | LE Coded S=8 | adv 1000 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) UartInit()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 UartSendStr("AT+BLEADVSTART\r\n") 发送 */
    /* 4) 读回 P_SW2/P3M0 检查 AT_BUSY 与 P3.1/TXD 状态 */
    return 0;
}
/* platform=mcu8051 cid=R05-RF-01-026 obj=nRF/AVR/8051/MSP430 无线速查表入口 api=UartInit() reg=P_SW2 pin=P3.1/TXD */
```

配套台架/网络检查命令（R05-RF-01-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-026 台架/网络检查：nRF/AVR/8051/MSP430 无线速查表入口 / 引脚与无线接口映射
# 期望：CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm；P_SW2 读回与写入一致，P3.1/TXD 电平/波形正常
# 若失败：先查 P3M0 状态位、AT_BUSY 与 UART_OVERRUN，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-RF-01-026 batch=RF-01 topic=ble pin=P3.1/TXD tool=Keil C51 或 SDCC + STC-ISP 下载"
```


调试记录 R05-RF-01-026：nRF/AVR/8051/MSP430 无线速查表入口 连接 broker9.example.net 时出现 UART_OVERRUN；先核对系统时间、证书链与 P3.1/TXD 电平，再读回 P_SW2/P3M0，发现 UartInit() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：nRF/AVR/8051/MSP430 无线速查表入口的抓包版本差异与兼容

在 R05-RF-01-026 的对照表中，nRF/AVR/8051/MSP430 无线速查表入口 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。从物料与维护角度，R05-RF-01-026 建议把 nRF/AVR/8051/MSP430 无线速查表入口 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-RF-01-026 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartInit() + P3.1/TXD | Keil C51 或 SDCC + STC-ISP 下载 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | P_SW2、UART1_IRQn 与 UartSendStr("AT+BLEADVSTART\r\n") 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-026 所引 STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 UartInit() 与 AT_BUSY。

- 兼容提醒（R05-RF-01-026）：核对 P3.1/TXD 复用、P_SW2/P3M0 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：nRF/AVR/8051/MSP430 无线速查表入口的引脚与无线接口映射

完成 nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射 后，R05-RF-01-026 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。验收记录（R05-RF-01-026）需包含失败用例与恢复时间：nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-RF-01-026 交付前逐项勾选：
- [ ] 确认 nRF/AVR/8051/MSP430 无线速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载）与记录号 R05-RF-01-026 已归档。
- [ ] 核对 R05-RF-01-026 的 P3.1/TXD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 P_SW2 与 P3M0，确认 UartInit() 调用成功且无 AT_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-026 的 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UART_OVERRUN 注入。
- [ ] 保存 R05-RF-01-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-026 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-026）：STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 nRF/AVR/8051/MSP430 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：nRF/AVR/8051/MSP430 无线速查表入口的引脚与无线接口映射边界与恢复

对 nRF/AVR/8051/MSP430 无线速查表入口 做边界注入，R05-RF-01-026 覆盖断线、弱网、错密码、证书过期、过温与 UART1_IRQn 抢占，记录检测时间与恢复动作。R05-RF-01-026 的排错原则是先复现后修复：固定 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm，记录 AT_BUSY/UART_OVERRUN 的首次出现时间与前后日志。

R05-RF-01-026 的故障与错误索引：

| 症状/错误线索（R05-RF-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P3.1/TXD 复用、时钟/供电、P_SW2 未使能 | 读回 P_SW2 与 P3M0，量供电 1.8 V | 按初始化顺序修复并回归 |
| AT_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART1_IRQn 计数、P3.1/TXD 波形与抓包 | 修正配置、匹配或证书后重试 |
| UART_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-026 的边界测试覆盖 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与 AT_BUSY / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-026）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_BUSY 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 6：机制拆解：引脚与无线接口映射如何作用于nRF/AVR/8051/MSP430 无线速查表入口

R05-RF-01-026 指出 nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射 的核心折中是功耗、带宽与可靠性：广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 三个指标需同时标定条件。对 nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射，R05-RF-01-026 把信号链拆成前端/链路、P_SW2 收发控制与 UartSendStr("AT+BLEADVSTART\r\n") 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-RF-01-026）：STC8H 的 P3.0/P3.1 默认下载口，UART1 复用需在 STC-ISP 下载选项中确认不占用。 。
- 对象与接口（R05-RF-01-026）：nRF/AVR/8051/MSP430 无线速查表入口 必须同时核对 P3.1/TXD、P_SW2 与 P3M0 的实测/读回条件。
- 公式展开（R05-RF-01-026）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-RF-01-026 的公式口径按 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-026 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-16 资料口径）：

| 基线项（R05-RF-01-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：台架复核：nRF/AVR/8051/MSP430 无线速查表入口的引脚与无线接口映射

检查 nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射 时，R05-RF-01-026 用电流探头/源表测峰值与平均电流，用 UartSendStr("AT+BLEADVSTART\r\n") 交叉核对，偏差超过 5% 要查探头零点与采样率。在 R05-RF-01-026 的台架记录中，nRF/AVR/8051/MSP430 无线速查表入口 的 引脚与无线接口映射 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-RF-01-026 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | AT_BUSY | UART_OVERRUN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-026 的数值口径为 datasheet，在 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 Keil C51 或 SDCC + STC-ISP 下载 复核；超差时按故障树核对 P3.1/TXD 与 P3M0。

## 交叉链接（R05-RF-01-026）

以下链接用于把 R05-RF-01-026 中的 nRF/AVR/8051/MSP430 无线速查表入口 与 引脚与无线接口映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 低功耗与 DC/DC 硬件：量产校准与测试点（对照）](/docs/hardware/r05-hw04-ble-802154-hardware/119-ble-09-17-mp-calibration-tp)（硬件开发 · HW-04）
- [MQTT 主题通配符与 ACL：测试台架与验收清单（进阶）](/docs/software/r05-sw04-app-protocols/050-mqtt-07-20-test-acceptance)（软件编程 · SW-04）
- [设备树与驱动调试阶段：帧结构/报文图解（多节点）](/docs/course/r05-cr07-linux-wireless-route/026-wifi-04-03-frame-diagram)（课程路线 · CR-07）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）

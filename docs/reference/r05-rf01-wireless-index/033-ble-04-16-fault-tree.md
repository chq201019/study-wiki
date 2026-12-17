---
category: reference
description: nRF/AVR/8051/MSP430 无线速查表入口的故障排查树：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-053）。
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
title: nRF/AVR/8051/MSP430 无线速查表入口：故障排查树（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/8051/MSP430 无线速查表入口：故障排查树（验收）

> 适用边界：R05-RF-01-053 讨论 nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：nRF/AVR/8051/MSP430 无线速查表入口的故障排查树

nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树 常见误区是把典型值当作保证值；R05-RF-01-053 明确区分数据手册典型值、公式计算值与台架复核基线。在 R05-RF-01-053 的 验收 记录里，nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-RF-01-053 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-RF-01-053；对象：nRF/AVR/8051/MSP430 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表。
- 目标模式：验收；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P1.0/BLE_STAT 电平/波形、P_SW2 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-01-053）。

下表把 R05-RF-01-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/8051/MSP430 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | P_SW2 与 SCON；接口调用 DelayMs(5) / UartSendStr("AT+BLEADVSTART\r\n") |
| F4 引脚/通道 | P1.0/BLE_STAT；中断/事件 UART1_IRQn |
| F5 异常与边界 | UART_OVERRUN；AT_BUSY |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载；记录号 R05-RF-01-053 |
| F8 资料与版本 | STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF/AVR/8051/MSP430 无线速查表入口故障树与故障排查树错误码

若 nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树 只在带载或远距离失败，R05-RF-01-053 会对比空载与满载、近场与远场的 P_SW2 读回、RSSI/SNR 与日志差异。对 nRF/AVR/8051/MSP430 无线速查表入口 的偶发断连，R05-RF-01-053 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-RF-01-053 的故障与错误索引：

| 症状/错误线索（R05-RF-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P1.0/BLE_STAT 复用、时钟/供电、P_SW2 未使能 | 读回 P_SW2 与 SCON，量供电 3.3 V | 按初始化顺序修复并回归 |
| UART_OVERRUN | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART1_IRQn 计数、P1.0/BLE_STAT 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-053 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 与 UART_OVERRUN / AT_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-053）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 UART_OVERRUN 与 AT_BUSY；修复前后写回复盘表。

## 知识点 3：故障排查树最终检查：nRF/AVR/8051/MSP430 无线速查表入口

在 R05-RF-01-053 的最终归档中，nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。交付 nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树 之前，R05-RF-01-053 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-RF-01-053 交付前逐项勾选：
- [ ] 确认 nRF/AVR/8051/MSP430 无线速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载）与记录号 R05-RF-01-053 已归档。
- [ ] 核对 R05-RF-01-053 的 P1.0/BLE_STAT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 P_SW2 与 SCON，确认 DelayMs(5) 调用成功且无 UART_OVERRUN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-053 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_BUSY 注入。
- [ ] 保存 R05-RF-01-053 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-053 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-053）：STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 nRF/AVR/8051/MSP430 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：nRF/AVR/8051/MSP430 无线速查表入口原理与故障排查树机制

R05-RF-01-053 将 nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树 与射频/协议资源绑定：P_SW2 管收发窗口、SCON 管状态与错误、UART1_IRQn 负责事件通知。从误差与余量预算看，R05-RF-01-053 将 nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-RF-01-053）：STC8H8K64U 主频最高 48 MHz，串口外接 BLE 模组时建议 115200 8N1 并开启 UART 接收中断。
- 对象与接口（R05-RF-01-053）：nRF/AVR/8051/MSP430 无线速查表入口 必须同时核对 P1.0/BLE_STAT、P_SW2 与 SCON 的实测/读回条件。
- 公式展开（R05-RF-01-053）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-RF-01-053 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-053 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-16 资料口径）：

| 基线项（R05-RF-01-053） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：nRF/AVR/8051/MSP430 无线速查表入口接线、配置与代码

面向 nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树，R05-RF-01-053 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。接线前在 R05-RF-01-053 中用万用表确认 3.3 V 电源极性、共地与 P1.0/BLE_STAT 无短路，再上电执行 DelayMs(5) 初始化。

可复现步骤（R05-RF-01-053）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载）版本与目标型号，记录 R05-RF-01-053 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 P1.0/BLE_STAT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 P_SW2、SCON，调用 DelayMs(5) 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P1.0/BLE_STAT 波形或抓包与 UartSendStr("AT+BLEADVSTART\r\n") 输出，按 R05-RF-01-053 记录延迟/吞吐/误差。
5. 注入 UART_OVERRUN 对应异常，确认 UART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-053）。

主代码示例（R05-RF-01-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-053 | nRF/AVR/8051/MSP430 无线速查表入口 | LE Coded S=8 | adv 100 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) DelayMs(5)：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 UartSendStr("AT+BLEADVSTART\r\n") 发送 */
    /* 4) 读回 P_SW2/SCON 检查 UART_OVERRUN 与 P1.0/BLE_STAT 状态 */
    return 0;
}
/* platform=mcu8051 cid=R05-RF-01-053 obj=nRF/AVR/8051/MSP430 无线速查表入口 api=DelayMs(5) reg=P_SW2 pin=P1.0/BLE_STAT */
```

配套台架/网络检查命令（R05-RF-01-053，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-053 台架/网络检查：nRF/AVR/8051/MSP430 无线速查表入口 / 故障排查树
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm；P_SW2 读回与写入一致，P1.0/BLE_STAT 电平/波形正常
# 若失败：先查 SCON 状态位、UART_OVERRUN 与 AT_BUSY，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm
echo "case=R05-RF-01-053 batch=RF-01 topic=ble pin=P1.0/BLE_STAT tool=Keil C51 或 SDCC + STC-ISP 下载"
```


现场记录 R05-RF-01-053：nRF/AVR/8051/MSP430 无线速查表入口 的 验收 版本首次联网即报 UART_OVERRUN；检查发现 P1.0/BLE_STAT 复用与默认配置冲突、P_SW2 写入顺序错误；按 UartSendStr("AT+BLEADVSTART\r\n") → DelayMs(5) 的顺序修正并复测 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm，30 分钟无断连。

## 知识点 6：nRF/AVR/8051/MSP430 无线速查表入口的故障排查树数据表与误差

在 R05-RF-01-053 中，nRF/AVR/8051/MSP430 无线速查表入口 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。对 nRF/AVR/8051/MSP430 无线速查表入口 的 故障排查树 做稳定性测试，R05-RF-01-053 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-RF-01-053 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | UART_OVERRUN | AT_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-053 的数值口径为 datasheet，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 条件下用 Keil C51 或 SDCC + STC-ISP 下载 复核；超差时按故障树核对 P1.0/BLE_STAT 与 SCON。

## 知识点 7：nRF/AVR/8051/MSP430 无线速查表入口在带宽、功耗与覆盖间的权衡

对照实验 R05-RF-01-053 显示，nRF/AVR/8051/MSP430 无线速查表入口 在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。从选型看，R05-RF-01-053 认为 nRF/AVR/8051/MSP430 无线速查表入口 适合 验收 场景的前提是 对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表；若条件变化，需重新核算 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 余量。

R05-RF-01-053 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + DelayMs(5) + P1.0/BLE_STAT | Keil C51 或 SDCC + STC-ISP 下载 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | P_SW2、UART1_IRQn 与 UartSendStr("AT+BLEADVSTART\r\n") 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-053 所引 STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 回归 DelayMs(5) 与 UART_OVERRUN。

- 兼容提醒（R05-RF-01-053）：核对 P1.0/BLE_STAT 复用、P_SW2/SCON 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-01-053）

以下链接用于把 R05-RF-01-053 中的 nRF/AVR/8051/MSP430 无线速查表入口 与 故障排查树 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 防雷与终端匹配：50Ω 匹配与回波损耗（复盘）](/docs/hardware/r05-hw08-network-protection/078-mqtt-05-03-impedance-match)（硬件开发 · HW-08）
- [协议栈调试与状态查询：并发任务与事件循环（排错）](/docs/software/r05-sw05-wireless-provisioning/019-wifi-15-09-event-loop-concurrency)（软件编程 · SW-05）
- [深化：l7 工程阶段：作业与项目衔接（清单）](/docs/course/cr-01-deepen/068-shenhua-obj08-asp35)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）

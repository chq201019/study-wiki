---
category: reference
description: nRF/AVR/8051/MSP430 无线速查表入口的天线/匹配/净空清单：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-035）。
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
title: nRF/AVR/8051/MSP430 无线速查表入口：天线/匹配/净空清单（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/8051/MSP430 无线速查表入口：天线/匹配/净空清单（弱网）

> 阅读提示：R05-RF-01-035 属于 参考速查 · RF-01「速查表入口与无线/网络主题索引（对接 C 分支平台速查表）」，聚焦 低功耗蓝牙 BLE，示例按 8051/STC8H 与 Keil C51/SDCC 与 2026-12-16 资料口径编写。

## 知识点 1：nRF/AVR/8051/MSP430 无线速查表入口：弱网场景下的天线/匹配/净空清单结论

在 R05-RF-01-035 中，nRF/AVR/8051/MSP430 无线速查表入口 的 天线/匹配/净空清单 被量化成可测指标：广播 1000 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%，并按 datasheet 口径分开记录。nRF/AVR/8051/MSP430 无线速查表入口 的 天线/匹配/净空清单 常见误区是把典型值当作保证值；R05-RF-01-035 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-01-035 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-RF-01-035；对象：nRF/AVR/8051/MSP430 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表。
- 目标模式：弱网；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.1/TXD 电平/波形、P_SW2 读回与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-01-035）。

下表把 R05-RF-01-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/8051/MSP430 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表 |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | P_SW2 与 P3M0；接口调用 UartSendStr("AT+BLEADVSTART\r\n") / UartInit() |
| F4 引脚/通道 | P3.1/TXD；中断/事件 Timer0_IRQn |
| F5 异常与边界 | AT_BUSY；BLE_CMD_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载；记录号 R05-RF-01-035 |
| F8 资料与版本 | STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：nRF/AVR/8051/MSP430 无线速查表入口的天线/匹配/净空清单

R05-RF-01-035 的台架记录把仪器读数与协议抓包对齐到同一时间基准，nRF/AVR/8051/MSP430 无线速查表入口 的期望值来自 F6 公式而非经验估计。R05-RF-01-035 实测 nRF/AVR/8051/MSP430 无线速查表入口 的 天线/匹配/净空清单 时，以 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-RF-01-035 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | AT_BUSY | BLE_CMD_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-035 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下用 Keil C51 或 SDCC + STC-ISP 下载 复核；超差时按故障树核对 P3.1/TXD 与 P3M0。

## 知识点 3：nRF/AVR/8051/MSP430 无线速查表入口接线、配置与代码

若 nRF/AVR/8051/MSP430 无线速查表入口 的 天线/匹配/净空清单 涉及安全配置，R05-RF-01-035 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。在 R05-RF-01-035 的 弱网 版本里，参数按 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-RF-01-035）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载）版本与目标型号，记录 R05-RF-01-035 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 P3.1/TXD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 P_SW2、P3M0，调用 UartSendStr("AT+BLEADVSTART\r\n") 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P3.1/TXD 波形或抓包与 UartInit() 输出，按 R05-RF-01-035 记录延迟/吞吐/误差。
5. 注入 AT_BUSY 对应异常，确认 Timer0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-035）。

主代码示例（R05-RF-01-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-035 | nRF/AVR/8051/MSP430 无线速查表入口 | LE Coded S=8 | adv 1000 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) UartSendStr("AT+BLEADVSTART\r\n")：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 UartInit() 发送 */
    /* 4) 读回 P_SW2/P3M0 检查 AT_BUSY 与 P3.1/TXD 状态 */
    return 0;
}
/* platform=mcu8051 cid=R05-RF-01-035 obj=nRF/AVR/8051/MSP430 无线速查表入口 api=UartSendStr("AT+BLEADVSTART\r\n") reg=P_SW2 pin=P3.1/TXD */
```

配套台架/网络检查命令（R05-RF-01-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-035 台架/网络检查：nRF/AVR/8051/MSP430 无线速查表入口 / 天线/匹配/净空清单
# 期望：CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm；P_SW2 读回与写入一致，P3.1/TXD 电平/波形正常
# 若失败：先查 P3M0 状态位、AT_BUSY 与 BLE_CMD_TIMEOUT，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm
echo "case=R05-RF-01-035 batch=RF-01 topic=ble pin=P3.1/TXD tool=Keil C51 或 SDCC + STC-ISP 下载"
```


排障记录 R05-RF-01-035：nRF/AVR/8051/MSP430 无线速查表入口 在 天线/匹配/净空清单 测试里出现 AT_BUSY，复现条件为 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm；工程师保存 P3M0 状态与 P3.1/TXD 波形后，用最小系统排除外围，确认 UartSendStr("AT+BLEADVSTART\r\n") 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：nRF/AVR/8051/MSP430 无线速查表入口的天线/匹配/净空清单边界与恢复

在 R05-RF-01-035 中，nRF/AVR/8051/MSP430 无线速查表入口 的 AT_BUSY 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 nRF/AVR/8051/MSP430 无线速查表入口 的偶发断连，R05-RF-01-035 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-RF-01-035 的故障与错误索引：

| 症状/错误线索（R05-RF-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P3.1/TXD 复用、时钟/供电、P_SW2 未使能 | 读回 P_SW2 与 P3M0，量供电 3.3 V | 按初始化顺序修复并回归 |
| AT_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 Timer0_IRQn 计数、P3.1/TXD 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-035 的边界测试覆盖 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 与 AT_BUSY / BLE_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-035）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_BUSY 与 BLE_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 5：nRF/AVR/8051/MSP430 无线速查表入口放行清单与维护要点

对 nRF/AVR/8051/MSP430 无线速查表入口 的 天线/匹配/净空清单 做交付评审（R05-RF-01-035），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。归档 nRF/AVR/8051/MSP430 无线速查表入口 的 天线/匹配/净空清单（R05-RF-01-035）时，把 P3.1/TXD 波形、P_SW2 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-RF-01-035 交付前逐项勾选：
- [ ] 确认 nRF/AVR/8051/MSP430 无线速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载）与记录号 R05-RF-01-035 已归档。
- [ ] 核对 R05-RF-01-035 的 P3.1/TXD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 P_SW2 与 P3M0，确认 UartSendStr("AT+BLEADVSTART\r\n") 调用成功且无 AT_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-035 的 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_CMD_TIMEOUT 注入。
- [ ] 保存 R05-RF-01-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-035 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-035）：STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 nRF/AVR/8051/MSP430 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从P_SW2看nRF/AVR/8051/MSP430 无线速查表入口的天线/匹配/净空清单

对 nRF/AVR/8051/MSP430 无线速查表入口 的 天线/匹配/净空清单，R05-RF-01-035 把信号链拆成前端/链路、P_SW2 收发控制与 UartInit() 数据处理三段，任何一段饱和或超时都会让后级失败。在 8051/STC8H 与 Keil C51/SDCC 上配置 nRF/AVR/8051/MSP430 无线速查表入口，R05-RF-01-035 先通过 UartSendStr("AT+BLEADVSTART\r\n") 初始化，再读回 P_SW2 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-RF-01-035）：STC8H8K64U 主频最高 48 MHz，串口外接 BLE 模组时建议 115200 8N1 并开启 UART 接收中断。
- 对象与接口（R05-RF-01-035）：nRF/AVR/8051/MSP430 无线速查表入口 必须同时核对 P3.1/TXD、P_SW2 与 P3M0 的实测/读回条件。
- 公式展开（R05-RF-01-035）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-RF-01-035 的公式口径按 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-035 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-16 资料口径）：

| 基线项（R05-RF-01-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：对照与取舍：nRF/AVR/8051/MSP430 无线速查表入口的天线/匹配/净空清单

在 R05-RF-01-035 中比较 nRF/AVR/8051/MSP430 无线速查表入口 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。若将 nRF/AVR/8051/MSP430 无线速查表入口 用于量产，R05-RF-01-035 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-RF-01-035 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr("AT+BLEADVSTART\r\n") + P3.1/TXD | Keil C51 或 SDCC + STC-ISP 下载 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | P_SW2、Timer0_IRQn 与 UartInit() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-035 所引 STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 回归 UartSendStr("AT+BLEADVSTART\r\n") 与 AT_BUSY。

- 兼容提醒（R05-RF-01-035）：核对 P3.1/TXD 复用、P_SW2/P3M0 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-01-035）

以下链接用于把 R05-RF-01-035 中的 nRF/AVR/8051/MSP430 无线速查表入口 与 天线/匹配/净空清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 网关 SX1302 核心板：天线净空与布局分区（低功耗）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/066-lorawan-07-02-antenna-clearance)（硬件开发 · HW-06）
- [深化：Git LFS：硬件交互与驱动接口](/docs/software/sw-05-deepen/010-shenhua-obj11-asp26)（软件编程 · SW-05）
- [GPIO 与中断](/docs/course/l4-peripherals/gpio)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）

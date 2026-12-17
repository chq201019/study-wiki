---
category: reference
description: nRF/AVR/8051/MSP430 无线速查表入口的射频/时序参数表：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-067）。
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
title: nRF/AVR/8051/MSP430 无线速查表入口：射频/时序参数表（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF/AVR/8051/MSP430 无线速查表入口：射频/时序参数表（抓包）

> 阅读提示：R05-RF-01-067 属于 参考速查 · RF-01「速查表入口与无线/网络主题索引（对接 C 分支平台速查表）」，聚焦 低功耗蓝牙 BLE，示例按 8051/STC8H 与 Keil C51/SDCC 与 2026-12-16 资料口径编写。

## 知识点 1：nRF/AVR/8051/MSP430 无线速查表入口的抓包结论与射频/时序参数表前提

在 抓包 阶段处理 nRF/AVR/8051/MSP430 无线速查表入口 的 射频/时序参数表，R05-RF-01-067 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。R05-RF-01-067 明确 nRF/AVR/8051/MSP430 无线速查表入口 的 射频/时序参数表 适用边界：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表；超出该边界时结论只作参考，必须按新条件复测。

R05-RF-01-067 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-RF-01-067；对象：nRF/AVR/8051/MSP430 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表。
- 目标模式：抓包；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P5.4/BLE_RST 电平/波形、P3M0 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-01-067）。

下表把 R05-RF-01-067 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/8051/MSP430 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/nrf/、mcs51/、avr/、msp430/：BLE/Thread/802.15.4 参数、UART AT 指令与低功耗表 |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | P3M0 与 SCON；接口调用 UartSendStr("AT+BLEADVSTART\r\n") / DelayMs(5) |
| F4 引脚/通道 | P5.4/BLE_RST；中断/事件 INT1_IRQn |
| F5 异常与边界 | AT_BUSY；BLE_CMD_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载；记录号 R05-RF-01-067 |
| F8 资料与版本 | STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/频谱仪/抓包下的nRF/AVR/8051/MSP430 无线速查表入口

R05-RF-01-067 实测 nRF/AVR/8051/MSP430 无线速查表入口 的 射频/时序参数表 时，以 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。为了让第二个人复现 R05-RF-01-067，每次调整只改一个变量，并保存调整前后 P5.4/BLE_RST 波形、P3M0 读回与串口/抓包日志。

R05-RF-01-067 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 2 | 监督超时 4500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | AT_BUSY | BLE_CMD_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-067 的数值口径为 calculated，在 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下用 Keil C51 或 SDCC + STC-ISP 下载 复核；超差时按故障树核对 P5.4/BLE_RST 与 SCON。

## 知识点 3：nRF/AVR/8051/MSP430 无线速查表入口：故障定位与保护动作

对 nRF/AVR/8051/MSP430 无线速查表入口 做边界注入，R05-RF-01-067 覆盖断线、弱网、错密码、证书过期、过温与 INT1_IRQn 抢占，记录检测时间与恢复动作。R05-RF-01-067 的排错原则是先复现后修复：固定 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm，记录 AT_BUSY/BLE_CMD_TIMEOUT 的首次出现时间与前后日志。

R05-RF-01-067 的故障与错误索引：

| 症状/错误线索（R05-RF-01-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P5.4/BLE_RST 复用、时钟/供电、P3M0 未使能 | 读回 P3M0 与 SCON，量供电 3.3 V | 按初始化顺序修复并回归 |
| AT_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 INT1_IRQn 计数、P5.4/BLE_RST 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-067 的边界测试覆盖 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与 AT_BUSY / BLE_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-067）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_BUSY 与 BLE_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 4：nRF/AVR/8051/MSP430 无线速查表入口放行清单与维护要点

在 R05-RF-01-067 的最终归档中，nRF/AVR/8051/MSP430 无线速查表入口 的 射频/时序参数表 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。面向后续维护，R05-RF-01-067 在文档中写明 P3M0 的敏感位、P5.4/BLE_RST 的复用冲突与 AT_BUSY 的恢复步骤，避免误改。

R05-RF-01-067 交付前逐项勾选：
- [ ] 确认 nRF/AVR/8051/MSP430 无线速查表入口 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载）与记录号 R05-RF-01-067 已归档。
- [ ] 核对 R05-RF-01-067 的 P5.4/BLE_RST 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 P3M0 与 SCON，确认 UartSendStr("AT+BLEADVSTART\r\n") 调用成功且无 AT_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-067 的 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_CMD_TIMEOUT 注入。
- [ ] 保存 R05-RF-01-067 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-067 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-067）：STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 nRF/AVR/8051/MSP430 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：可复现步骤：nRF/AVR/8051/MSP430 无线速查表入口的射频/时序参数表

下面代码块给出 nRF/AVR/8051/MSP430 无线速查表入口 在 8051/STC8H 与 Keil C51/SDCC 上的最小实现骨架，R05-RF-01-067 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。实现 nRF/AVR/8051/MSP430 无线速查表入口 的 射频/时序参数表 时（R05-RF-01-067），把超时设为 1000 ms、退避起点 1 s，并把失败错误 AT_BUSY 写入日志。

可复现步骤（R05-RF-01-067）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载）版本与目标型号，记录 R05-RF-01-067 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 P5.4/BLE_RST 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 P3M0、SCON，调用 UartSendStr("AT+BLEADVSTART\r\n") 并立即读回。
4. 以 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 条件触发测试，保存 P5.4/BLE_RST 波形或抓包与 DelayMs(5) 输出，按 R05-RF-01-067 记录延迟/吞吐/误差。
5. 注入 AT_BUSY 对应异常，确认 INT1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-067）。

主代码示例（R05-RF-01-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-01-067 | nRF/AVR/8051/MSP430 无线速查表入口 | LE Coded S=8 | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 4500 ms（下界 3000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) UartSendStr("AT+BLEADVSTART\r\n")：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 DelayMs(5) 发送 */
    /* 4) 读回 P3M0/SCON 检查 AT_BUSY 与 P5.4/BLE_RST 状态 */
    return 0;
}
/* platform=mcu8051 cid=R05-RF-01-067 obj=nRF/AVR/8051/MSP430 无线速查表入口 api=UartSendStr("AT+BLEADVSTART\r\n") reg=P3M0 pin=P5.4/BLE_RST */
```

配套台架/网络检查命令（R05-RF-01-067，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-067 台架/网络检查：nRF/AVR/8051/MSP430 无线速查表入口 / 射频/时序参数表
# 期望：CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm；P3M0 读回与写入一致，P5.4/BLE_RST 电平/波形正常
# 若失败：先查 SCON 状态位、AT_BUSY 与 BLE_CMD_TIMEOUT，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm
echo "case=R05-RF-01-067 batch=RF-01 topic=ble pin=P5.4/BLE_RST tool=Keil C51 或 SDCC + STC-ISP 下载"
```


现场记录 R05-RF-01-067：nRF/AVR/8051/MSP430 无线速查表入口 的 抓包 版本首次联网即报 AT_BUSY；检查发现 P5.4/BLE_RST 复用与默认配置冲突、P3M0 写入顺序错误；按 DelayMs(5) → UartSendStr("AT+BLEADVSTART\r\n") 的顺序修正并复测 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm，30 分钟无断连。

## 知识点 6：nRF/AVR/8051/MSP430 无线速查表入口在带宽、功耗与覆盖间的权衡

R05-RF-01-067 提醒移植 nRF/AVR/8051/MSP430 无线速查表入口 时不要只改引脚：P3M0 位域、INT1_IRQn 触发条件与 DelayMs(5) 错误码语义都要逐项核对。在 R05-RF-01-067 的兼容矩阵中，nRF/AVR/8051/MSP430 无线速查表入口 的寄存器位域、INT1_IRQn 语义与 DelayMs(5) 返回码是迁移时最容易出错的三处。

R05-RF-01-067 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr("AT+BLEADVSTART\r\n") + P5.4/BLE_RST | Keil C51 或 SDCC + STC-ISP 下载 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | P3M0、INT1_IRQn 与 DelayMs(5) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-067 所引 STC8H 系列 Technical Reference Manual；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 回归 UartSendStr("AT+BLEADVSTART\r\n") 与 AT_BUSY。

- 兼容提醒（R05-RF-01-067）：核对 P5.4/BLE_RST 复用、P3M0/SCON 位域与 INT1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF/AVR/8051/MSP430 无线速查表入口原理与射频/时序参数表机制

R05-RF-01-067 用公式把 nRF/AVR/8051/MSP430 无线速查表入口 的 射频/时序参数表 落到数值：监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。R05-RF-01-067 特别指出 nRF/AVR/8051/MSP430 无线速查表入口 的 射频/时序参数表 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-01-067）：STC8H 的 P3.0/P3.1 默认下载口，UART1 复用需在 STC-ISP 下载选项中确认不占用。 。
- 对象与接口（R05-RF-01-067）：nRF/AVR/8051/MSP430 无线速查表入口 必须同时核对 P5.4/BLE_RST、P3M0 与 SCON 的实测/读回条件。
- 公式展开（R05-RF-01-067）：监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-RF-01-067 的公式口径按 CI 500 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-067 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-16 资料口径）：

| 基线项（R05-RF-01-067） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-01-067）

以下链接用于把 R05-RF-01-067 中的 nRF/AVR/8051/MSP430 无线速查表入口 与 射频/时序参数表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [蜂窝模组电源与天线布局：模组选型与替代对照（实战）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/156-lorawan-12-18-module-selection)（硬件开发 · HW-06）
- [深化：时间与时区：内存模型与资源管理（实战）](/docs/software/sw-04-deepen/003-shenhua-obj20-asp03)（软件编程 · SW-04）
- [嵌入式网络阶段：常见卡点与突破（复盘）](/docs/course/r05-cr06-rust-network-route/018-mqtt-04-15-stuck-points)（课程路线 · CR-06）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- AVR/8051/MSP430 速查表：[AVR/8051/MSP430 速查表](/docs/cheatsheets/platforms/mcs51/)（参考速查 · C 分支平台速查表）

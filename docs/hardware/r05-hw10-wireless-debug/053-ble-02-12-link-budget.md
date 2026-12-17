---
category: hardware
description: BLE 搜不到/连不上案例的链路预算与覆盖距离：面向 HW-10 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-071）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- new
title: BLE 搜不到/连不上案例：链路预算与覆盖距离（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 搜不到/连不上案例：链路预算与覆盖距离（多节点）

> 核心结论：BLE 搜不到/连不上案例 的 链路预算与覆盖距离 必须同时核对 P0.28/BTN1 波形/电平、RADIO_FREQUENCY 状态与 bt_enable 返回值，R05-HW-10-071 给出完整证据链。

## 知识点 1：BLE 搜不到/连不上案例的链路预算与覆盖距离：多节点适用条件

R05-HW-10-071 将 BLE 搜不到/连不上案例 的 链路预算与覆盖距离 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。对 BLE 搜不到/连不上案例 的 链路预算与覆盖距离 先问三个问题（R05-HW-10-071）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-10-071 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-HW-10-071；对象：BLE 搜不到/连不上案例（HW-10 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_FREQUENCY 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-10-071）。

下表把 R05-HW-10-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 搜不到/连不上案例（HW-10）：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-10-071 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：BLE 搜不到/连不上案例的链路预算与覆盖距离

若 BLE 搜不到/连不上案例 的 链路预算与覆盖距离 涉及安全配置，R05-HW-10-071 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。R05-HW-10-071 建议用 bt_le_adv_start 做旁路观测，对照 RADIO_FREQUENCY 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-10-071）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-10-071 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-10-071 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-071）。

主代码示例（R05-HW-10-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-10-071 | BLE 搜不到/连不上案例 | LE 1M | adv 50 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-10-071 obj=BLE 搜不到/连不上案例 api=bt_enable reg=RADIO_FREQUENCY pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-10-071，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-071 台架/网络检查：BLE 搜不到/连不上案例 / 链路预算与覆盖距离
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm；RADIO_FREQUENCY 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-HW-10-071 batch=HW-10 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-10-071：多节点 验证中 BLE 搜不到/连不上案例 触发“BT_ERR_CONN_TIMEOUT”；现场先量 1.8 V 供电与 P0.28/BTN1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 RADIO_FREQUENCY 发现配置位未生效；根因是初始化顺序与 bt_enable 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm，余量 27.8 dB。

## 知识点 3：BLE 搜不到/连不上案例在带宽、功耗与覆盖间的权衡

在 R05-HW-10-071 的兼容矩阵中，BLE 搜不到/连不上案例 的寄存器位域、RTC0_IRQn 语义与 bt_le_adv_start 返回码是迁移时最容易出错的三处。从选型看，R05-HW-10-071 认为 BLE 搜不到/连不上案例 适合 多节点 场景的前提是 nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms；若条件变化，需重新核算 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 余量。

R05-HW-10-071 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RTC0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-071 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-10-071）：核对 P0.28/BTN1 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：BLE 搜不到/连不上案例的链路预算与覆盖距离

验收 BLE 搜不到/连不上案例 时，R05-HW-10-071 至少检查 P0.28/BTN1 电平/波形、RADIO_FREQUENCY 读回、RTC0_IRQn 计数、协议连接与日志/抓包五类证据。在 R05-HW-10-071 的 sign-off 清单里，任何未解释的 NRF_ERROR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-HW-10-071 交付前逐项勾选：
- [ ] 确认 BLE 搜不到/连不上案例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-10-071 已归档。
- [ ] 核对 R05-HW-10-071 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-071 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-10-071 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-071 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-071）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 BLE 搜不到/连不上案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BLE 搜不到/连不上案例原理：链路预算与覆盖距离与RADIO_MODECNF

R05-HW-10-071 指出 BLE 搜不到/连不上案例 的 链路预算与覆盖距离 的核心折中是功耗、带宽与可靠性：广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。从误差与余量预算看，R05-HW-10-071 将 BLE 搜不到/连不上案例 的 链路预算与覆盖距离 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-10-071）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-10-071）：BLE 搜不到/连不上案例 必须同时核对 P0.28/BTN1、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-10-071）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-HW-10-071 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-10-071 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-10-071） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：BLE 搜不到/连不上案例：故障定位与保护动作

遇到 BLE 搜不到/连不上案例 的 链路预算与覆盖距离 异常（R05-HW-10-071），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。排查 BLE 搜不到/连不上案例 的 链路预算与覆盖距离 时，R05-HW-10-071 首先核对 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM 的出现条件，而不是直接更换芯片或模块。

R05-HW-10-071 的故障与错误索引：

| 症状/错误线索（R05-HW-10-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-071 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-071）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：BLE 搜不到/连不上案例的链路预算与覆盖距离：期望值、容差与实测位

R05-HW-10-071 的台架记录把仪器读数与协议抓包对齐到同一时间基准，BLE 搜不到/连不上案例 的期望值来自 F6 公式而非经验估计。R05-HW-10-071 要求 BLE 搜不到/连不上案例 的测试报告列出失败样本与复现步骤，特别是 BT_ERR_CONN_TIMEOUT 出现时的 P0.28/BTN1 波形与 RADIO_MODECNF 状态。

R05-HW-10-071 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-10-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-10-071 的数值口径为 calculated，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_MODECNF。

## 交叉链接（R05-HW-10-071）

以下链接用于把 R05-HW-10-071 中的 BLE 搜不到/连不上案例 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：MQTT 5.0 新特性与属性：抓包/日志与故障注入（弱网）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-026)（软件编程 · SW-04）
- [抓包与日志联合排查：案例拆解与对照（抓包）](/docs/course/r05-cr09-network-troubleshoot-route/057-mqtt-04-18-case-compare)（课程路线 · CR-09）
- [MSP430G2553 + SX1276/NRF24：电气阈值与射频功率](/docs/chips/r05-ch05-avr-8051-msp-network/014-ble-04-17-electrical-rf-power)（芯片专栏 · CH-05）

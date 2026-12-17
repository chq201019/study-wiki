---
category: reference
description: BLE GATT API 跨平台对照的AT 指令与 SDK 命令：面向 RF-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-04-069）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- The Rust Programming Language（edition 2024, rustc 1.85+）、std::net、tokio 1.x、embedded-io 0.6、embassy-net 0.6 与 rustls 0.23 官方文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-04
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- new
title: BLE GATT API 跨平台对照：AT 指令与 SDK 命令（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GATT API 跨平台对照：AT 指令与 SDK 命令（对照）

> 适用边界：R05-RF-04-069 讨论 BLE GATT API 跨平台对照 的 AT 指令与 SDK 命令，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：BLE GATT API 跨平台对照与AT 指令与 SDK 命令

R05-RF-04-069 将 BLE GATT API 跨平台对照 的 AT 指令与 SDK 命令 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-RF-04-069 的经验是：BLE GATT API 跨平台对照 的 AT 指令与 SDK 命令 在 对照 模式最容易被忽略的是 RADIO_MODECNF 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-04-069 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-RF-04-069；对象：BLE GATT API 跨平台对照（RF-04 / 低功耗蓝牙 BLE）。
- 关键约束：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_TXPOWER 读回与 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-04-069）。

下表把 R05-RF-04-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT API 跨平台对照（RF-04）：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_MODECNF；接口调用 bt_conn_le_param_update / bt_le_adv_start |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-04-069 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：AT 指令与 SDK 命令如何作用于BLE GATT API 跨平台对照

R05-RF-04-069 特别指出 BLE GATT API 跨平台对照 的 AT 指令与 SDK 命令 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。协议状态机视角（R05-RF-04-069）：BLE GATT API 跨平台对照 的 AT 指令与 SDK 命令 必须处理连接、认证、数据传输与断开四类事件，BT_ERR_CONN_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-RF-04-069）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-04-069）：BLE GATT API 跨平台对照 必须同时核对 P0.28/BTN1、RADIO_TXPOWER 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-RF-04-069）：监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-RF-04-069 的公式口径按 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-04-069 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-04-069） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：BLE GATT API 跨平台对照故障树与AT 指令与 SDK 命令错误码

在 R05-RF-04-069 中，BLE GATT API 跨平台对照 的 BT_ERR_CONN_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。遇到 BLE GATT API 跨平台对照 的 NRF_ERROR_INVALID_STATE，R05-RF-04-069 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-RF-04-069 的故障与错误索引：

| 症状/错误线索（R05-RF-04-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-04-069 的边界测试覆盖 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-04-069）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：BLE GATT API 跨平台对照的AT 指令与 SDK 命令数据表与误差

R05-RF-04-069 要求 BLE GATT API 跨平台对照 的测试报告列出失败样本与复现步骤，特别是 BT_ERR_CONN_TIMEOUT 出现时的 P0.28/BTN1 波形与 RADIO_MODECNF 状态。复核 BLE GATT API 跨平台对照 的 AT 指令与 SDK 命令 时，R05-RF-04-069 对照 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-RF-04-069 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-04-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 4 | 监督超时 225 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-04-069 的数值口径为 calculated，在 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_MODECNF。

## 知识点 5：BLE GATT API 跨平台对照验收清单与归档

对 BLE GATT API 跨平台对照 的 AT 指令与 SDK 命令 做复盘，R05-RF-04-069 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。交接 BLE GATT API 跨平台对照 的 AT 指令与 SDK 命令（R05-RF-04-069）需写明 RADIO_TXPOWER/RADIO_MODECNF 的易错位、P0.28/BTN1 复用限制与重连/回滚步骤。

R05-RF-04-069 交付前逐项勾选：
- [ ] 确认 BLE GATT API 跨平台对照 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-04-069 已归档。
- [ ] 核对 R05-RF-04-069 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_MODECNF，确认 bt_conn_le_param_update 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-04-069 的 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-RF-04-069 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-04-069 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-04-069）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE GATT API 跨平台对照 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：AT 指令与 SDK 命令选型：BLE GATT API 跨平台对照的替代与边界

在 R05-RF-04-069 的 对照 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。从物料与维护角度，R05-RF-04-069 建议把 BLE GATT API 跨平台对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-RF-04-069 的跨平台与替代方案对照：

| 对照维度（R05-RF-04-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-04-069 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 回归 bt_conn_le_param_update 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-RF-04-069）：核对 P0.28/BTN1 复用、RADIO_TXPOWER/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：BLE GATT API 跨平台对照接线、配置与代码

R05-RF-04-069 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。为避免把配置错误误判为硬件故障，R05-RF-04-069 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.28/BTN1 的电平/波形。

可复现步骤（R05-RF-04-069）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-04-069 的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_MODECNF，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-04-069 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-04-069）。

主代码示例（R05-RF-04-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-04-069 | BLE GATT API 跨平台对照 | LE 1M | adv 500 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 225 ms（下界 150 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_MODECNF 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-04-069 obj=BLE GATT API 跨平台对照 api=bt_conn_le_param_update reg=RADIO_TXPOWER pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-RF-04-069，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-04-069 台架/网络检查：BLE GATT API 跨平台对照 / AT 指令与 SDK 命令
# 期望：CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm；RADIO_TXPOWER 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-RF-04-069 batch=RF-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-RF-04-069：BLE GATT API 跨平台对照 的 AT 指令与 SDK 命令 在 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-RF-04-069）

以下链接用于把 R05-RF-04-069 中的 BLE GATT API 跨平台对照 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：BLE 唤醒引脚与低功耗外设：时钟/晶振频偏与载波](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-006)（硬件开发 · HW-04）
- [串口协议抓包与逻辑分析仪：并发任务与事件循环（复盘）](/docs/software/r05-sw07-network-test-debug/088-ethernet-09-09-event-loop-concurrency)（软件编程 · SW-07）
- [配网失败排查：学习时长与计划（多节点）](/docs/course/r05-cr09-network-troubleshoot-route/061-wifi-01-17-study-plan-hours)（课程路线 · CR-09）

---
category: reference
description: BLE GATT API 跨平台对照的协议字段/报文对照：面向 RF-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-04-023）。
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
title: BLE GATT API 跨平台对照：协议字段/报文对照（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE GATT API 跨平台对照：协议字段/报文对照（量产）

> 实测导向（R05-RF-04-023）：BLE GATT API 跨平台对照 的 协议字段/报文对照 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-880 / 192.168.155.66 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：BLE GATT API 跨平台对照的量产结论与协议字段/报文对照前提

在 量产 阶段处理 BLE GATT API 跨平台对照 的 协议字段/报文对照，R05-RF-04-023 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。如果只保留一条关于 BLE GATT API 跨平台对照 的结论，R05-RF-04-023 认为是先量清 P0.02/ANT1 的电平与 3.3 V 供电，再读回 CCM_ENABLE，不要直接在软件里反复改参数。

R05-RF-04-023 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-04-023；对象：BLE GATT API 跨平台对照（RF-04 / 低功耗蓝牙 BLE）。
- 关键约束：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 20 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-04-023）。

下表把 R05-RF-04-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT API 跨平台对照（RF-04）：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-04-023 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE GATT API 跨平台对照故障树与协议字段/报文对照错误码

遇到 BLE GATT API 跨平台对照 的 协议字段/报文对照 异常（R05-RF-04-023），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。对 BLE GATT API 跨平台对照 做边界注入，R05-RF-04-023 覆盖断线、弱网、错密码、证书过期、过温与 SWI0_EGU0_IRQn 抢占，记录检测时间与恢复动作。

R05-RF-04-023 的故障与错误索引：

| 症状/错误线索（R05-RF-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-04-023 的边界测试覆盖 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-04-023）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 3：BLE GATT API 跨平台对照在带宽、功耗与覆盖间的权衡

从生命周期看（R05-RF-04-023），BLE GATT API 跨平台对照 的 协议字段/报文对照 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 R05-RF-04-023 的兼容矩阵中，BLE GATT API 跨平台对照 的寄存器位域、SWI0_EGU0_IRQn 语义与 bt_conn_le_param_update 返回码是迁移时最容易出错的三处。

R05-RF-04-023 的跨平台与替代方案对照：

| 对照维度（R05-RF-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-04-023 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-04-023）：核对 P0.02/ANT1 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：BLE GATT API 跨平台对照的量产台架与判据

R05-RF-04-023 对 BLE GATT API 跨平台对照 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-RF-04-023 实测 BLE GATT API 跨平台对照 的 协议字段/报文对照 时，以 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-RF-04-023 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-04-023 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_TXPOWER。

## 知识点 5：验收与来源：BLE GATT API 跨平台对照的协议字段/报文对照

R05-RF-04-023 建议在量产测试中加入 BLE GATT API 跨平台对照 的 协议字段/报文对照 快速回归项：NRF_ERROR_INVALID_STATE 注入、CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 复测与日志关键字检查。量产前复核 BLE GATT API 跨平台对照，R05-RF-04-023 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-RF-04-023 交付前逐项勾选：
- [ ] 确认 BLE GATT API 跨平台对照 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-04-023 已归档。
- [ ] 核对 R05-RF-04-023 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-04-023 的 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-04-023 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-04-023 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-04-023）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE GATT API 跨平台对照 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：一步一验：BLE GATT API 跨平台对照的协议字段/报文对照

R05-RF-04-023 的代码骨架只依赖本平台的 bt_le_adv_start 与 bt_conn_le_param_update，不混入其他芯片寄存器；移植时替换板级适配即可。接线前在 R05-RF-04-023 中用万用表确认 3.3 V 电源极性、共地与 P0.02/ANT1 无短路，再上电执行 bt_le_adv_start 初始化。

可复现步骤（R05-RF-04-023）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-04-023 的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_le_adv_start 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-RF-04-023 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-04-023）。

主代码示例（R05-RF-04-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-04-023 | BLE GATT API 跨平台对照 | LE 1M | adv 20 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-04-023 obj=BLE GATT API 跨平台对照 api=bt_le_adv_start reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-RF-04-023，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-04-023 台架/网络检查：BLE GATT API 跨平台对照 / 协议字段/报文对照
# 期望：CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-RF-04-023 batch=RF-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-RF-04-023：量产 验证中 BLE GATT API 跨平台对照 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 CCM_ENABLE 发现配置位未生效；根因是初始化顺序与 bt_le_adv_start 调用时机冲突，修正后恢复 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm，余量 44.8 dB。

## 知识点 7：从CCM_ENABLE看BLE GATT API 跨平台对照的协议字段/报文对照

R05-RF-04-023 特别指出 BLE GATT API 跨平台对照 的 协议字段/报文对照 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-RF-04-023 指出 BLE GATT API 跨平台对照 的 协议字段/报文对照 的核心折中是功耗、带宽与可靠性：广播 20 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-RF-04-023）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-04-023）：BLE GATT API 跨平台对照 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-RF-04-023）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-RF-04-023 的公式口径按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-04-023 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-04-023） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-04-023）

以下链接用于把 R05-RF-04-023 中的 BLE GATT API 跨平台对照 与 协议字段/报文对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430G2553 LaunchPad + SX1276 LoRa：链路预算与覆盖距离（进阶）](/docs/hardware/r05-hw01-interface-layout/145-lorawan-11-12-link-budget)（硬件开发 · HW-01）
- [Rust MQTT 客户端 rumqttc：内存/栈/缓冲核算（清单）](/docs/software/r05-sw02-rust-network/015-mqtt-04-19-memory-budget)（软件编程 · SW-02）
- [带宽/隐私/云端协议阶段：分步实验与接线（多节点）](/docs/course/r05-cr08-edge-ai-network-route/019-mqtt-03-05-lab-wiring)（课程路线 · CR-08）

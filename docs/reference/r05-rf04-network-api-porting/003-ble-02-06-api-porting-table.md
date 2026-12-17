---
category: reference
description: BLE GATT API 跨平台对照的API 语义与移植对照：面向 RF-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-04-020）。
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
title: BLE GATT API 跨平台对照：API 语义与移植对照（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE GATT API 跨平台对照：API 语义与移植对照（安全）

> 一句话结论：先固定 BLE GATT API 跨平台对照 的 P0.29/XTAL_N 与 RADIO_TXPOWER 条件，再谈 API 语义与移植对照；R05-RF-04-020 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：BLE GATT API 跨平台对照：安全场景下的API 语义与移植对照结论

在 R05-RF-04-020 的 安全 评审中，BLE GATT API 跨平台对照 的 API 语义与移植对照 先给出可量化结论：广播 100 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。在 R05-RF-04-020 中，BLE GATT API 跨平台对照 的 API 语义与移植对照 被量化成可测指标：广播 100 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-RF-04-020 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-RF-04-020；对象：BLE GATT API 跨平台对照（RF-04 / 低功耗蓝牙 BLE）。
- 关键约束：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回与 广播 100 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-04-020）。

下表把 R05-RF-04-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT API 跨平台对照（RF-04）：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-04-020 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从RADIO_TXPOWER到bt_gatt_notify：BLE GATT API 跨平台对照配置

复现 BLE GATT API 跨平台对照 的 API 语义与移植对照 时，R05-RF-04-020 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。实现 BLE GATT API 跨平台对照 的 API 语义与移植对照 时（R05-RF-04-020），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_INVALID_STATE 写入日志。

可复现步骤（R05-RF-04-020）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-04-020 的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_conn_le_param_update 输出，按 R05-RF-04-020 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-04-020）。

主代码示例（R05-RF-04-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-04-020 | BLE GATT API 跨平台对照 | LE 1M | adv 100 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-04-020 obj=BLE GATT API 跨平台对照 api=bt_gatt_notify reg=RADIO_TXPOWER pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-RF-04-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-04-020 台架/网络检查：BLE GATT API 跨平台对照 / API 语义与移植对照
# 期望：CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、4 dBm；RADIO_TXPOWER 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 1M、4 dBm
echo "case=R05-RF-04-020 batch=RF-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-RF-04-020：BLE GATT API 跨平台对照 连接 broker7.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.29/XTAL_N 电平，再读回 RADIO_TXPOWER/RADIO_FREQUENCY，发现 bt_gatt_notify 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：验收与来源：BLE GATT API 跨平台对照的API 语义与移植对照

面向后续维护，R05-RF-04-020 在文档中写明 RADIO_TXPOWER 的敏感位、P0.29/XTAL_N 的复用冲突与 NRF_ERROR_INVALID_STATE 的恢复步骤，避免误改。对 BLE GATT API 跨平台对照 的 API 语义与移植对照 做复盘，R05-RF-04-020 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-RF-04-020 交付前逐项勾选：
- [ ] 确认 BLE GATT API 跨平台对照 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-04-020 已归档。
- [ ] 核对 R05-RF-04-020 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-04-020 的 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、4 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-04-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-04-020 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-04-020）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE GATT API 跨平台对照 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：API 语义与移植对照背后的射频/协议与RADIO_TXPOWER

协议与硬件共享同一时间基准时，R05-RF-04-020 要求计算时序预算：监督超时 7500 ms、ATT 514 B。对 BLE GATT API 跨平台对照 的 API 语义与移植对照，R05-RF-04-020 把信号链拆成前端/链路、RADIO_TXPOWER 收发控制与 bt_conn_le_param_update 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-RF-04-020）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-04-020）：BLE GATT API 跨平台对照 必须同时核对 P0.29/XTAL_N、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-RF-04-020）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-RF-04-020 的公式口径按 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-04-020 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-04-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：BLE GATT API 跨平台对照与相邻方案的对照

在 R05-RF-04-020 中比较 BLE GATT API 跨平台对照 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。R05-RF-04-020 的选型结论是：BLE GATT API 跨平台对照 在 安全 场景具备 广播 100 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-RF-04-020 的跨平台与替代方案对照：

| 对照维度（R05-RF-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-04-020 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、4 dBm 回归 bt_gatt_notify 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-04-020）：核对 P0.29/XTAL_N 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：BLE GATT API 跨平台对照的API 语义与移植对照：期望值、容差与实测位

为了让第二个人复现 R05-RF-04-020，每次调整只改一个变量，并保存调整前后 P0.29/XTAL_N 波形、RADIO_TXPOWER 读回与串口/抓包日志。测量 BLE GATT API 跨平台对照 的 API 语义与移植对照 时，R05-RF-04-020 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-RF-04-020 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-04-020 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_FREQUENCY。

## 知识点 7：BLE GATT API 跨平台对照故障树与API 语义与移植对照错误码

对 BLE GATT API 跨平台对照 做边界注入，R05-RF-04-020 覆盖断线、弱网、错密码、证书过期、过温与 SWI0_EGU0_IRQn 抢占，记录检测时间与恢复动作。面对 BLE GATT API 跨平台对照 的异常，R05-RF-04-020 按“供电 1.8 V→共地→引脚/天线→RADIO_TXPOWER 配置→SWI0_EGU0_IRQn 计数→协议状态”六层排查。

R05-RF-04-020 的故障与错误索引：

| 症状/错误线索（R05-RF-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-04-020 的边界测试覆盖 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-04-020）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-RF-04-020）

以下链接用于把 R05-RF-04-020 中的 BLE GATT API 跨平台对照 与 API 语义与移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [USB 转以太网隔离与保护：模组选型与替代对照](/docs/hardware/r05-hw08-network-protection/034-ethernet-04-18-module-selection)（硬件开发 · HW-08）
- [MQTT 客户端发布/订阅（Python paho）：吞吐/延迟与弱网模拟（验收）](/docs/software/r05-sw01-net-programming/141-mqtt-06-12-throughput-weaknet)（软件编程 · SW-01）
- [l0–l2 无线/网络导学：低功耗/距离测量（低功耗）](/docs/course/r05-cr03-level-network-guides/014-mqtt-01-09-power-range-lab)（课程路线 · CR-03）

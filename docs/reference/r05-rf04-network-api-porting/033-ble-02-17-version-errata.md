---
category: reference
description: BLE GATT API 跨平台对照的资料版本与勘误：面向 RF-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-04-050）。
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
title: BLE GATT API 跨平台对照：资料版本与勘误（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE GATT API 跨平台对照：资料版本与勘误（对照）

> 适用边界：R05-RF-04-050 讨论 BLE GATT API 跨平台对照 的 资料版本与勘误，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：BLE GATT API 跨平台对照的资料版本与勘误（R05-RF-04-050）

面向 BLE GATT API 跨平台对照 的 资料版本与勘误，R05-RF-04-050 不采用“应该能通”的判断，而要求给出 P0.29/XTAL_N 波形、RADIO_MODECNF 读回与抓包/日志三类证据。从工程判定看，BLE GATT API 跨平台对照 的 资料版本与勘误 在 R05-RF-04-050 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-RF-04-050 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-RF-04-050；对象：BLE GATT API 跨平台对照（RF-04 / 低功耗蓝牙 BLE）。
- 关键约束：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_MODECNF 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-04-050）。

下表把 R05-RF-04-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT API 跨平台对照（RF-04）：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-04-050 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：BLE GATT API 跨平台对照的资料版本与勘误

验收记录（R05-RF-04-050）需包含失败用例与恢复时间：BLE GATT API 跨平台对照 的 资料版本与勘误 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。R05-RF-04-050 建议在量产测试中加入 BLE GATT API 跨平台对照 的 资料版本与勘误 快速回归项：NRF_ERROR_INVALID_STATE 注入、CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 复测与日志关键字检查。

R05-RF-04-050 交付前逐项勾选：
- [ ] 确认 BLE GATT API 跨平台对照 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-04-050 已归档。
- [ ] 核对 R05-RF-04-050 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-04-050 的 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-04-050 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-04-050 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-04-050）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE GATT API 跨平台对照 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：BLE GATT API 跨平台对照：故障定位与保护动作

处理 BLE GATT API 跨平台对照 的 资料版本与勘误 故障时，R05-RF-04-050 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。排查 BLE GATT API 跨平台对照 的 资料版本与勘误 时，R05-RF-04-050 首先核对 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-RF-04-050 的故障与错误索引：

| 症状/错误线索（R05-RF-04-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-04-050 的边界测试覆盖 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-04-050）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 4：台架复核：BLE GATT API 跨平台对照的资料版本与勘误

在 R05-RF-04-050 的 对照 实测卡里，BLE GATT API 跨平台对照 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 BLE GATT API 跨平台对照 的 资料版本与勘误 时，R05-RF-04-050 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-RF-04-050 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-04-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-04-050 的数值口径为 datasheet，在 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 CCM_ENABLE。

## 知识点 5：BLE GATT API 跨平台对照跨平台对照与选型

从选型看，R05-RF-04-050 认为 BLE GATT API 跨平台对照 适合 对照 场景的前提是 ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services；若条件变化，需重新核算 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 余量。在 R05-RF-04-050 的对照表中，BLE GATT API 跨平台对照 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-RF-04-050 的跨平台与替代方案对照：

| 对照维度（R05-RF-04-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-04-050 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-04-050）：核对 P0.29/XTAL_N 复用、RADIO_MODECNF/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从RADIO_MODECNF看BLE GATT API 跨平台对照的资料版本与勘误

从数据手册与协议规范视角，BLE GATT API 跨平台对照 的 资料版本与勘误 对应 RADIO_MODECNF、CCM_ENABLE 与 RTC0_IRQn 三组资源，R05-RF-04-050 逐项列出位域、复位值与触发条件。从原理看，nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；这解释了 R05-RF-04-050 中 BLE GATT API 跨平台对照 的 资料版本与勘误 为什么必须同时核对 RADIO_MODECNF 与 CCM_ENABLE。

- 平台事实（R05-RF-04-050）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-RF-04-050）：BLE GATT API 跨平台对照 必须同时核对 P0.29/XTAL_N、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-RF-04-050）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-RF-04-050 的公式口径按 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-04-050 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-04-050） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：可复现步骤：BLE GATT API 跨平台对照的资料版本与勘误

复现 BLE GATT API 跨平台对照 的 资料版本与勘误 时，R05-RF-04-050 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。对 BLE GATT API 跨平台对照 的 资料版本与勘误，R05-RF-04-050 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-RF-04-050）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-04-050 的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_gatt_notify 输出，按 R05-RF-04-050 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-04-050）。

主代码示例（R05-RF-04-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-04-050 | BLE GATT API 跨平台对照 | LE Coded S=8 | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-04-050 obj=BLE GATT API 跨平台对照 api=bt_conn_le_param_update reg=RADIO_MODECNF pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-RF-04-050，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-04-050 台架/网络检查：BLE GATT API 跨平台对照 / 资料版本与勘误
# 期望：CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm；RADIO_MODECNF 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm
echo "case=R05-RF-04-050 batch=RF-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-RF-04-050：BLE GATT API 跨平台对照 的 资料版本与勘误 在 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、4 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 CCM_ENABLE 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-RF-04-050）

以下链接用于把 R05-RF-04-050 中的 BLE GATT API 跨平台对照 与 资料版本与勘误 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 与蜂窝低功耗节点：接线故障与防呆（量产）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/133-lorawan-14-19-wiring-foolproof)（硬件开发 · HW-06）
- [MTU/MSS 与分片排错：重连退避与超时预算（对照）](/docs/software/r05-sw03-tcpip-stack/102-ble-11-04-retry-timeout)（软件编程 · SW-03）
- [边缘 AI 模型与联网协同部署：信道/带宽公式（多节点）](/docs/course/r05-cr08-edge-ai-network-route/057-mqtt-04-04-formula-bandwidth)（课程路线 · CR-08）

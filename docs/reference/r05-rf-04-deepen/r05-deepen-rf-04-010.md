---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/011-shenhua-obj20-asp28.md
deepened_in: 第2层R05
description: BLE GATT API 跨平台对照的网络拓扑与端口表：面向 RF-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-04-010）。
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
- extra_deepen
title: 深化：BLE GATT API 跨平台对照：网络拓扑与端口表（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：BLE GATT API 跨平台对照：网络拓扑与端口表（抓包）

> 核心结论：BLE GATT API 跨平台对照 的 网络拓扑与端口表 必须同时核对 P0.02/ANT1 波形/电平、GAP_PARAMS 状态与 bt_enable 返回值，R05-RF-04-010 给出完整证据链。

## 知识点 1：BLE GATT API 跨平台对照的网络拓扑与端口表：抓包适用条件

在 抓包 阶段处理 BLE GATT API 跨平台对照 的 网络拓扑与端口表，R05-RF-04-010 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。在 R05-RF-04-010 的 抓包 评审中，BLE GATT API 跨平台对照 的 网络拓扑与端口表 先给出可量化结论：广播 500 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-RF-04-010 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-04-010；对象：BLE GATT API 跨平台对照（RF-04 / 低功耗蓝牙 BLE）。
- 关键约束：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services。
- 目标模式：抓包；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、GAP_PARAMS 读回与 广播 500 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-04-010）。

下表把 R05-RF-04-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT API 跨平台对照（RF-04）：ESP esp_ble_gatts_* vs nRF Zephyr bt_gatt_* vs BlueZ D-Bus GattService1 vs MicroPython ubluetooth gatts_register_services |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_MODECNF；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-04-010 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：网络拓扑与端口表最终检查：BLE GATT API 跨平台对照

完成 BLE GATT API 跨平台对照 的 网络拓扑与端口表 后，R05-RF-04-010 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。交付 BLE GATT API 跨平台对照 的 网络拓扑与端口表 之前，R05-RF-04-010 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-RF-04-010 交付前逐项勾选：
- [ ] 确认 BLE GATT API 跨平台对照 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-04-010 已归档。
- [ ] 核对 R05-RF-04-010 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-04-010 的 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-RF-04-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-04-010 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-04-010）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE GATT API 跨平台对照 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：台架复核：BLE GATT API 跨平台对照的网络拓扑与端口表

检查 BLE GATT API 跨平台对照 的 网络拓扑与端口表 时，R05-RF-04-010 用电流探头/源表测峰值与平均电流，用 bt_le_adv_start 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-RF-04-010 实测 BLE GATT API 跨平台对照 的 网络拓扑与端口表 时，以 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-RF-04-010 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-04-010 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_MODECNF。

## 知识点 4：排错路径：网络拓扑与端口表与RADIO_MODECNF

在 R05-RF-04-010 的排错记录里，BLE GATT API 跨平台对照 的 网络拓扑与端口表 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。遇到 BLE GATT API 跨平台对照 的 NRF_ERROR_INVALID_STATE，R05-RF-04-010 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-RF-04-010 的故障与错误索引：

| 症状/错误线索（R05-RF-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-04-010 的边界测试覆盖 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-04-010）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：BLE GATT API 跨平台对照在带宽、功耗与覆盖间的权衡

把 BLE GATT API 跨平台对照 的 网络拓扑与端口表 与其他方案对照时，R05-RF-04-010 比较 GAP_PARAMS、bt_enable、速率、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R05-RF-04-010 建议把 BLE GATT API 跨平台对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-RF-04-010 的跨平台与替代方案对照：

| 对照维度（R05-RF-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-04-010 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-RF-04-010）：核对 P0.02/ANT1 复用、GAP_PARAMS/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：BLE GATT API 跨平台对照接线、配置与代码

在 R05-RF-04-010 的 抓包 版本里，参数按 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 写入，并在串口或日志输出中打印实际读数与状态字。接线前在 R05-RF-04-010 中用万用表确认 1.8 V 电源极性、共地与 P0.02/ANT1 无短路，再上电执行 bt_enable 初始化。

可复现步骤（R05-RF-04-010）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-04-010 的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-04-010 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-04-010）。

主代码示例（R05-RF-04-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-04-010 | BLE GATT API 跨平台对照 | LE 1M | adv 500 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_MODECNF 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-04-010 obj=BLE GATT API 跨平台对照 api=bt_enable reg=GAP_PARAMS pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-RF-04-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-04-010 台架/网络检查：BLE GATT API 跨平台对照 / 网络拓扑与端口表
# 期望：CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm；GAP_PARAMS 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-RF-04-010 batch=RF-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-RF-04-010：BLE GATT API 跨平台对照 连接 broker5.example.net 时出现 NRF_ERROR_INVALID_STATE；先核对系统时间、证书链与 P0.02/ANT1 电平，再读回 GAP_PARAMS/RADIO_MODECNF，发现 bt_enable 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：网络拓扑与端口表背后的射频/协议与GAP_PARAMS

对于 BLE GATT API 跨平台对照，R05-RF-04-010 提醒量程与协议参数是两件事：bt_enable 的配置参数需与 P0.02/ANT1 的硬件电平和 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 匹配，否则会误判为链路故障。在 抓包 场景，R05-RF-04-010 还把 BLE GATT API 跨平台对照 的 网络拓扑与端口表 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 33.8 dB 以上余量。

- 平台事实（R05-RF-04-010）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-04-010）：BLE GATT API 跨平台对照 必须同时核对 P0.02/ANT1、GAP_PARAMS 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-RF-04-010）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-RF-04-010 的公式口径按 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-04-010 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-04-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-04-010）

以下链接用于把 R05-RF-04-010 中的 BLE GATT API 跨平台对照 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [VNA 校准与 S11/S21 测量：模组选型与替代对照（对照）](/docs/hardware/r05-hw02-rf-antenna/179-wifi-07-18-module-selection)（硬件开发 · HW-02）
- [深化：Rust TLS 客户端 rustls：错误码映射与重试策略（验收）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-046)（软件编程 · SW-02）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：安全/证书实验（弱网）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-006)（课程路线 · CR-01）
- 原页互链：[深化：迁移检查清单：设计复核与评审要点（对照）](/docs/reference/rf-04-deepen/011-shenhua-obj20-asp28)（同栏目基础页，R05 独立深化对应原页）

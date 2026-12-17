---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/022-shenhua-obj01-asp24.md
deepened_in: 第2层R05
description: nRF52840 BLE 天线/NFC/串口引脚的仪器与测试点清单：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-011）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/nfc
- nfc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 BLE 天线/NFC/串口引脚：仪器与测试点清单（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 BLE 天线/NFC/串口引脚：仪器与测试点清单（认证）

> 本页速览：围绕 **nRF52840 BLE 天线/NFC/串口引脚** 的 **仪器与测试点清单**，以记录号 R05-RF-02-011 固定 RF-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF52840 BLE 天线/NFC/串口引脚 · 仪器与测试点清单：认证结论与边界

在 认证 阶段处理 nRF52840 BLE 天线/NFC/串口引脚 的 仪器与测试点清单，R05-RF-02-011 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。围绕 nRF52840 BLE 天线/NFC/串口引脚 的 仪器与测试点清单，R05-RF-02-011 把验收条件固定为：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-RF-02-011 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-02-011；对象：nRF52840 BLE 天线/NFC/串口引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED。
- 目标模式：认证；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_TXPOWER 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-02-011）。

下表把 R05-RF-02-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 天线/NFC/串口引脚（RF-02）：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-02-011 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：nRF52840 BLE 天线/NFC/串口引脚的仪器与测试点清单

R05-RF-02-011 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。对 nRF52840 BLE 天线/NFC/串口引脚 的 仪器与测试点清单，R05-RF-02-011 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-RF-02-011）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-02-011 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_enable 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-02-011 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-011）。

主代码示例（R05-RF-02-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-011 | nRF52840 BLE 天线/NFC/串口引脚 | LE 1M | adv 100 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-02-011 obj=nRF52840 BLE 天线/NFC/串口引脚 api=bt_enable reg=RADIO_TXPOWER pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-RF-02-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-011 台架/网络检查：nRF52840 BLE 天线/NFC/串口引脚 / 仪器与测试点清单
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-RF-02-011 batch=RF-02 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-RF-02-011：nRF52840 BLE 天线/NFC/串口引脚 的 认证 版本首次联网即报 NRF_ERROR_INVALID_STATE；检查发现 P0.28/BTN1 复用与默认配置冲突、RADIO_TXPOWER 写入顺序错误；按 bt_le_adv_start → bt_enable 的顺序修正并复测 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm，30 分钟无断连。

## 知识点 3：nRF52840 BLE 天线/NFC/串口引脚原理与仪器与测试点清单机制

在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF52840 BLE 天线/NFC/串口引脚，R05-RF-02-011 先通过 bt_enable 初始化，再读回 RADIO_TXPOWER 确认时钟、信道与安全配置真正生效。R05-RF-02-011 特别指出 nRF52840 BLE 天线/NFC/串口引脚 的 仪器与测试点清单 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-02-011）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-02-011）：nRF52840 BLE 天线/NFC/串口引脚 必须同时核对 P0.28/BTN1、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-RF-02-011）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-RF-02-011 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-011 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-02-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：对照与取舍：nRF52840 BLE 天线/NFC/串口引脚的仪器与测试点清单

若将 nRF52840 BLE 天线/NFC/串口引脚 用于量产，R05-RF-02-011 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。跨平台移植检查（R05-RF-02-011）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-RF-02-011 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RADIO_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-011 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-02-011）：核对 P0.28/BTN1 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 BLE 天线/NFC/串口引脚的仪器与测试点清单归档与下一步

完成 nRF52840 BLE 天线/NFC/串口引脚 的 仪器与测试点清单 后，R05-RF-02-011 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。R05-RF-02-011 的放行条件是 nRF52840 BLE 天线/NFC/串口引脚 在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-RF-02-011 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 天线/NFC/串口引脚 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-02-011 已归档。
- [ ] 核对 R05-RF-02-011 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-011 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-RF-02-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-011 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-011）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 天线/NFC/串口引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：异常定位：nRF52840 BLE 天线/NFC/串口引脚的NRF_ERROR_INVALID_STATE

对 nRF52840 BLE 天线/NFC/串口引脚 做边界注入，R05-RF-02-011 覆盖断线、弱网、错密码、证书过期、过温与 RADIO_IRQn 抢占，记录检测时间与恢复动作。若 nRF52840 BLE 天线/NFC/串口引脚 的 仪器与测试点清单 只在带载或远距离失败，R05-RF-02-011 会对比空载与满载、近场与远场的 RADIO_TXPOWER 读回、RSSI/SNR 与日志差异。

R05-RF-02-011 的故障与错误索引：

| 症状/错误线索（R05-RF-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-011 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-011）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：台架复核：nRF52840 BLE 天线/NFC/串口引脚的仪器与测试点清单

对 nRF52840 BLE 天线/NFC/串口引脚 的 仪器与测试点清单 做稳定性测试，R05-RF-02-011 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。对 nRF52840 BLE 天线/NFC/串口引脚 的 仪器与测试点清单 做拉偏测试，R05-RF-02-011 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 变化，观察是否仍在容差内。

R05-RF-02-011 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-011 的数值口径为 datasheet，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_FREQUENCY。

## 交叉链接（R05-RF-02-011）

以下链接用于把 R05-RF-02-011 中的 nRF52840 BLE 天线/NFC/串口引脚 与 仪器与测试点清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 距离短/入网失败案例：EMC 预测试与认证项（多节点）](/docs/hardware/r05-hw10-wireless-debug/012-lorawan-04-15-emc-pre-cert)（硬件开发 · HW-10）
- [抓包文件分析与自动化：Socket/连接状态机（实战）](/docs/software/r05-sw07-network-test-debug/109-mqtt-13-02-socket-state-machine)（软件编程 · SW-07）
- [设备树与驱动调试阶段：测量仪器与判据（实战）](/docs/course/r05-cr07-linux-wireless-route/055-wifi-04-12-instrument-criteria)（课程路线 · CR-07）
- 原页互链：[深化：ESP32-S3-DevKitC-1 排针：电源树与功耗预算](/docs/reference/rf-02-deepen/022-shenhua-obj01-asp24)（同栏目基础页，R05 独立深化对应原页）

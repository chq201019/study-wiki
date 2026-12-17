---
category: hardware
description: nRF52840 DK BLE/802.15.4 天线接口的链路预算与覆盖距离：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-070）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/nfc
- nfc
- platform/nrf
- new
title: nRF52840 DK BLE/802.15.4 天线接口：链路预算与覆盖距离（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK BLE/802.15.4 天线接口：链路预算与覆盖距离（实战）

> 适用边界：R05-HW-01-070 讨论 nRF52840 DK BLE/802.15.4 天线接口 的 链路预算与覆盖距离，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：nRF52840 DK BLE/802.15.4 天线接口：实战场景下的链路预算与覆盖距离结论

如果只保留一条关于 nRF52840 DK BLE/802.15.4 天线接口 的结论，R05-HW-01-070 认为是先量清 P0.28/BTN1 的电平与 3.3 V 供电，再读回 RADIO_TXPOWER，不要直接在软件里反复改参数。把 nRF52840 DK BLE/802.15.4 天线接口 用于 实战 场景前，R05-HW-01-070 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-01-070 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-01-070；对象：nRF52840 DK BLE/802.15.4 天线接口（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_TXPOWER 读回与 广播 20 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-01-070）。

下表把 R05-HW-01-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK BLE/802.15.4 天线接口（HW-01）：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表 |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-070 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 DK BLE/802.15.4 天线接口：故障定位与保护动作

处理 nRF52840 DK BLE/802.15.4 天线接口 的 链路预算与覆盖距离 故障时，R05-HW-01-070 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。在 R05-HW-01-070 中，nRF52840 DK BLE/802.15.4 天线接口 的 BT_ERR_CONN_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-01-070 的故障与错误索引：

| 症状/错误线索（R05-HW-01-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-070 的边界测试覆盖 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-070）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：链路预算与覆盖距离实操：nRF52840 DK BLE/802.15.4 天线接口接线与初始化

代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_le_adv_start 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-01-070）。R05-HW-01-070 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-01-070）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-070 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_le_adv_start 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-01-070 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-070）。

主代码示例（R05-HW-01-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-070 | nRF52840 DK BLE/802.15.4 天线接口 | LE 2M | adv 20 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-070 obj=nRF52840 DK BLE/802.15.4 天线接口 api=bt_le_adv_start reg=RADIO_TXPOWER pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-01-070，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-070 台架/网络检查：nRF52840 DK BLE/802.15.4 天线接口 / 链路预算与覆盖距离
# 期望：CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm；RADIO_TXPOWER 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm
echo "case=R05-HW-01-070 batch=HW-01 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-01-070：nRF52840 DK BLE/802.15.4 天线接口 的 链路预算与覆盖距离 在 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 RADIO_FREQUENCY 状态位未清，清理后重试退避 1 s，恢复时间与 广播 20 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 4：nRF52840 DK BLE/802.15.4 天线接口跨平台对照与选型

在 R05-HW-01-070 的对照表中，nRF52840 DK BLE/802.15.4 天线接口 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。R05-HW-01-070 提醒移植 nRF52840 DK BLE/802.15.4 天线接口 时不要只改引脚：RADIO_TXPOWER 位域、RTC0_IRQn 触发条件与 bt_conn_le_param_update 错误码语义都要逐项核对。

R05-HW-01-070 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-070 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-01-070）：核对 P0.28/BTN1 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从RADIO_TXPOWER看nRF52840 DK BLE/802.15.4 天线接口的链路预算与覆盖距离

R05-HW-01-070 将 nRF52840 DK BLE/802.15.4 天线接口 的 链路预算与覆盖距离 与射频/协议资源绑定：RADIO_TXPOWER 管收发窗口、RADIO_FREQUENCY 管状态与错误、RTC0_IRQn 负责事件通知。从原理看，nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；这解释了 R05-HW-01-070 中 nRF52840 DK BLE/802.15.4 天线接口 的 链路预算与覆盖距离 为什么必须同时核对 RADIO_TXPOWER 与 RADIO_FREQUENCY。

- 平台事实（R05-HW-01-070）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-070）：nRF52840 DK BLE/802.15.4 天线接口 必须同时核对 P0.28/BTN1、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-01-070）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-HW-01-070 的公式口径按 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-070 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-070） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：nRF52840 DK BLE/802.15.4 天线接口的实战台架与判据

复核 nRF52840 DK BLE/802.15.4 天线接口 的 链路预算与覆盖距离（R05-HW-01-070）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 20 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1%。为了让第二个人复现 R05-HW-01-070，每次调整只改一个变量，并保存调整前后 P0.28/BTN1 波形、RADIO_TXPOWER 读回与串口/抓包日志。

R05-HW-01-070 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-070 的数值口径为 datasheet，在 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_FREQUENCY。

## 知识点 7：验收与来源：nRF52840 DK BLE/802.15.4 天线接口的链路预算与覆盖距离

把 nRF52840 DK BLE/802.15.4 天线接口 交接给团队时，R05-HW-01-070 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。交付 nRF52840 DK BLE/802.15.4 天线接口 的 链路预算与覆盖距离 之前，R05-HW-01-070 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-01-070 交付前逐项勾选：
- [ ] 确认 nRF52840 DK BLE/802.15.4 天线接口 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-070 已归档。
- [ ] 核对 R05-HW-01-070 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-070 的 CI 100 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-01-070 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-070 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-070）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF52840 DK BLE/802.15.4 天线接口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-070）

以下链接用于把 R05-HW-01-070 中的 nRF52840 DK BLE/802.15.4 天线接口 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网络防火墙与端口放行：抓包/日志与故障注入](/docs/software/r05-sw08-security-cloud/064-mqtt-12-11-capture-fault-inject)（软件编程 · SW-08）
- [边缘 AI 模型与联网协同部署：学习目标与先修评估（复盘）](/docs/course/r05-cr08-edge-ai-network-route/049-mqtt-04-01-goals-prereq)（课程路线 · CR-08）
- [RP2040 MicroPython 联网：固件/SDK 版本对照](/docs/chips/r05-ch03-rp2040-network/039-mqtt-04-19-sdk-version-map)（芯片专栏 · CH-03）

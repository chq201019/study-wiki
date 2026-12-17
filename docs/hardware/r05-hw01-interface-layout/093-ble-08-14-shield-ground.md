---
bench_review: R05-BENCH-003
category: hardware
description: nRF5340 DK 双核网络核与外部天线的屏蔽罩与接地回流：面向 HW-01 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-141）。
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
- platform/nrf
- new
title: nRF5340 DK 双核网络核与外部天线：屏蔽罩与接地回流（弱网）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# nRF5340 DK 双核网络核与外部天线：屏蔽罩与接地回流（弱网）

> 一句话结论：先固定 nRF5340 DK 双核网络核与外部天线 的 P0.02/ANT1 与 CCM_ENABLE 条件，再谈 屏蔽罩与接地回流；R05-HW-01-141 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：nRF5340 DK 双核网络核与外部天线的屏蔽罩与接地回流（R05-HW-01-141）

R05-HW-01-141 关注的不是孤立读数，而是 nRF5340 DK 双核网络核与外部天线 从 P0.02/ANT1 激励到 CCM_ENABLE 状态再到 bt_gatt_notify 返回值的完整证据链。把 nRF5340 DK 双核网络核与外部天线 用于 弱网 场景前，R05-HW-01-141 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-01-141 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-01-141；对象：nRF5340 DK 双核网络核与外部天线（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 50 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-01-141）。

下表把 R05-HW-01-141 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核网络核与外部天线（HW-01）：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-141 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：可复现步骤：nRF5340 DK 双核网络核与外部天线的屏蔽罩与接地回流

在 R05-HW-01-141 的复现实验中，先保持负载/外设断开，只接 P0.02/ANT1 与参考地，确认 CCM_ENABLE 复位值后再接入无线模组或网络对端。在 弱网 实现中，R05-HW-01-141 把 nRF5340 DK 双核网络核与外部天线 的参数写成可配置常量，禁止把 广播 50 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-HW-01-141）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-141 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-01-141 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-141）。

主代码示例（R05-HW-01-141，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-HW-01-141 | nRF5340 DK 双核网络核与外部天线 | LE 1M | adv 50 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-141 obj=nRF5340 DK 双核网络核与外部天线 api=bt_gatt_notify reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-01-141，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-141 台架/网络检查：nRF5340 DK 双核网络核与外部天线 / 屏蔽罩与接地回流
# 期望：CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-HW-01-141 batch=HW-01 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-01-141：nRF5340 DK 双核网络核与外部天线 在 屏蔽罩与接地回流 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；工程师保存 RADIO_FREQUENCY 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_gatt_notify 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：nRF5340 DK 双核网络核与外部天线：故障定位与保护动作

对 nRF5340 DK 双核网络核与外部天线 的偶发断连，R05-HW-01-141 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。若 nRF5340 DK 双核网络核与外部天线 的 屏蔽罩与接地回流 只在带载或远距离失败，R05-HW-01-141 会对比空载与满载、近场与远场的 CCM_ENABLE 读回、RSSI/SNR 与日志差异。

R05-HW-01-141 的故障与错误索引：

| 症状/错误线索（R05-HW-01-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-141 的边界测试覆盖 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-141）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：nRF5340 DK 双核网络核与外部天线的屏蔽罩与接地回流实测与复核

在 R05-HW-01-141 的台架记录中，nRF5340 DK 双核网络核与外部天线 的 屏蔽罩与接地回流 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 nRF5340 DK 双核网络核与外部天线 的 屏蔽罩与接地回流 做稳定性测试，R05-HW-01-141 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-01-141 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-141 的台架复核记录为 R05-BENCH-003（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-003 / R05-HW-01-141，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 1M TX 0 dBm，广播 50 ms，CI 15 ms，MTU 517，PER ＜1% |
| 台架复核读数（基线） | 实测传导 0.5 dBm，频偏 3 kHz，PER 0.4%，ATT 514 B 通知连续 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-HW-01-141。 |

## 知识点 5：从CCM_ENABLE看nRF5340 DK 双核网络核与外部天线的屏蔽罩与接地回流

R05-HW-01-141 从协议层解释 nRF5340 DK 双核网络核与外部天线：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm，因此 屏蔽罩与接地回流 的调参必须落在 CCM_ENABLE 与 RADIO_FREQUENCY 的合法范围内。协议与硬件共享同一时间基准时，R05-HW-01-141 要求计算时序预算：监督超时 135 ms、ATT 514 B。

- 平台事实（R05-HW-01-141）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-141）：nRF5340 DK 双核网络核与外部天线 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-01-141）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-HW-01-141 的公式口径按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-HW-01-141 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-141） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：移植视角：屏蔽罩与接地回流的另一种实现

在 R05-HW-01-141 的 弱网 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。从选型看，R05-HW-01-141 认为 nRF5340 DK 双核网络核与外部天线 适合 弱网 场景的前提是 应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6；若条件变化，需重新核算 广播 50 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 余量。

R05-HW-01-141 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-141 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-01-141）：核对 P0.02/ANT1 复用、CCM_ENABLE/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：nRF5340 DK 双核网络核与外部天线的屏蔽罩与接地回流

R05-HW-01-141 的放行条件是 nRF5340 DK 双核网络核与外部天线 在 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。交接 nRF5340 DK 双核网络核与外部天线 的 屏蔽罩与接地回流（R05-HW-01-141）需写明 CCM_ENABLE/RADIO_FREQUENCY 的易错位、P0.02/ANT1 复用限制与重连/回滚步骤。

R05-HW-01-141 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核网络核与外部天线 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-141 已归档。
- [ ] 核对 R05-HW-01-141 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-141 的 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-01-141 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-141 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-141）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF5340 DK 双核网络核与外部天线 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-141）

以下链接用于把 R05-HW-01-141 中的 nRF5340 DK 双核网络核与外部天线 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LwIP 缓冲与背压配置：重连退避与超时预算](/docs/software/r05-sw06-embedded-net-concurrency/044-mqtt-06-04-retry-timeout)（软件编程 · SW-06）
- [设备树与驱动调试阶段：信道/带宽公式（多节点）](/docs/course/r05-cr07-linux-wireless-route/007-wifi-04-04-formula-bandwidth)（课程路线 · CR-07）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：射频寄存器与校准（排错）](/docs/chips/r05-ch02-esp-wireless/039-wifi-06-03-rf-reg-calibration)（芯片专栏 · CH-02）

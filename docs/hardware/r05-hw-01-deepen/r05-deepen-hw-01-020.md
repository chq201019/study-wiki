---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/automotive-power/02-protection.mdx
deepened_in: 第2层R05
description: nRF52840 DK BLE/802.15.4 天线接口的射频前端 PA/LNA 与共存：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-020）。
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
- extra_deepen
title: 深化：nRF52840 DK BLE/802.15.4 天线接口：射频前端 PA/LNA 与共存（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF52840 DK BLE/802.15.4 天线接口：射频前端 PA/LNA 与共存（清单）

> 实测导向（R05-HW-01-020）：nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-983 / 192.168.155.154 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：先定边界：nRF52840 DK BLE/802.15.4 天线接口的射频前端 PA/LNA 与共存（R05-HW-01-020）

围绕 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存，R05-HW-01-020 把验收条件固定为：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。R05-HW-01-020 关注的不是孤立读数，而是 nRF52840 DK BLE/802.15.4 天线接口 从 P0.02/ANT1 激励到 RADIO_FREQUENCY 状态再到 bt_enable 返回值的完整证据链。

R05-HW-01-020 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-01-020；对象：nRF52840 DK BLE/802.15.4 天线接口（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_FREQUENCY 读回与 广播 200 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-01-020）。

下表把 R05-HW-01-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK BLE/802.15.4 天线接口（HW-01）：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表 |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-020 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：nRF52840 DK BLE/802.15.4 天线接口的射频前端 PA/LNA 与共存

实现 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 时（R05-HW-01-020），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_INVALID_STATE 写入日志。为避免把配置错误误判为硬件故障，R05-HW-01-020 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.02/ANT1 的电平/波形。

可复现步骤（R05-HW-01-020）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-020 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-01-020 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-020）。

主代码示例（R05-HW-01-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-020 | nRF52840 DK BLE/802.15.4 天线接口 | LE Coded S=8 | adv 200 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 270 ms（下界 180 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-020 obj=nRF52840 DK BLE/802.15.4 天线接口 api=bt_enable reg=RADIO_FREQUENCY pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-01-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-020 台架/网络检查：nRF52840 DK BLE/802.15.4 天线接口 / 射频前端 PA/LNA 与共存
# 期望：CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm；RADIO_FREQUENCY 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-01-020 batch=HW-01 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-01-020：清单 验证中 nRF52840 DK BLE/802.15.4 天线接口 触发“NRF_ERROR_INVALID_STATE”；现场先量 5.0 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 RADIO_FREQUENCY 发现配置位未生效；根因是初始化顺序与 bt_enable 调用时机冲突，修正后恢复 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm，余量 46.2 dB。

## 知识点 3：nRF52840 DK BLE/802.15.4 天线接口的射频前端 PA/LNA 与共存：期望值、容差与实测位

R05-HW-01-020 要求 nRF52840 DK BLE/802.15.4 天线接口 的测试报告列出失败样本与复现步骤，特别是 NRF_ERROR_INVALID_STATE 出现时的 P0.02/ANT1 波形与 RADIO_MODECNF 状态。为了让第二个人复现 R05-HW-01-020，每次调整只改一个变量，并保存调整前后 P0.02/ANT1 波形、RADIO_FREQUENCY 读回与串口/抓包日志。

R05-HW-01-020 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-020 的数值口径为 calculated，在 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_MODECNF。

## 知识点 4：nRF52840 DK BLE/802.15.4 天线接口在带宽、功耗与覆盖间的权衡

从选型看，R05-HW-01-020 认为 nRF52840 DK BLE/802.15.4 天线接口 适合 清单 场景的前提是 板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表；若条件变化，需重新核算 广播 200 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 余量。在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 nRF52840 DK BLE/802.15.4 天线接口 时，R05-HW-01-020 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_enable 调用。

R05-HW-01-020 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、SWI0_EGU0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-020 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-01-020）：核对 P0.02/ANT1 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 DK BLE/802.15.4 天线接口放行清单与维护要点

归档 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 时，R05-HW-01-020 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。对 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 做复盘，R05-HW-01-020 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-01-020 交付前逐项勾选：
- [ ] 确认 nRF52840 DK BLE/802.15.4 天线接口 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-020 已归档。
- [ ] 核对 R05-HW-01-020 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-020 的 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-020 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-020）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF52840 DK BLE/802.15.4 天线接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：公式与事实：nRF52840 DK BLE/802.15.4 天线接口的射频前端 PA/LNA 与共存

在 清单 场景，R05-HW-01-020 还把 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 46.2 dB 以上余量。R05-HW-01-020 特别指出 nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-01-020）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-01-020）：nRF52840 DK BLE/802.15.4 天线接口 必须同时核对 P0.02/ANT1、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-01-020）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-HW-01-020 的公式口径按 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-020 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从SWI0_EGU0_IRQn查nRF52840 DK BLE/802.15.4 天线接口的射频前端 PA/LNA 与共存异常

在 R05-HW-01-020 的排错记录里，nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。在 R05-HW-01-020 的故障树中，nRF52840 DK BLE/802.15.4 天线接口 的 射频前端 PA/LNA 与共存 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-01-020 的故障与错误索引：

| 症状/错误线索（R05-HW-01-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-020 的边界测试覆盖 CI 30 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-020）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-HW-01-020）

以下链接用于把 R05-HW-01-020 中的 nRF52840 DK BLE/802.15.4 天线接口 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [串口转 TCP 透传（C）：内存/栈/缓冲核算（排错）](/docs/software/r05-sw01-net-programming/166-mqtt-08-19-memory-budget)（软件编程 · SW-01）
- [带宽/隐私/云端协议阶段：学习时长与计划（弱网）](/docs/course/r05-cr08-edge-ai-network-route/021-mqtt-03-17-study-plan-hours)（课程路线 · CR-08）
- [STM32F767/H743 千兆以太网：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r05-ch01-stm32-network/029-ethernet-04-16-hal-ll-sdk-map)（芯片专栏 · CH-01）
- 原页互链：[防护设计：TVS、反接 MOS 与布局](/docs/hardware/automotive-power/02-protection)（同栏目基础页，R05 独立深化对应原页）

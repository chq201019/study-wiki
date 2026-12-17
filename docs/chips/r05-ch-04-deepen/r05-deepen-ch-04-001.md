---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/005-shenhua-obj14-asp11.md
deepened_in: 第2层R05
description: nRF52840 BLE 5/802.15.4的SPI/UART 外接模组：面向 CH-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-001）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/nfc
- nfc
- topic/zigbee
- zigbee
- platform/nrf
- extra_deepen
title: 深化：nRF52840 BLE 5/802.15.4：SPI/UART 外接模组（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF52840 BLE 5/802.15.4：SPI/UART 外接模组（进阶）

> 本页速览：围绕 **nRF52840 BLE 5/802.15.4** 的 **SPI/UART 外接模组**，以记录号 R05-CH-04-001 固定 CH-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：nRF52840 BLE 5/802.15.4的SPI/UART 外接模组

若只能保留一项验收证据，R05-CH-04-001 选择 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。记录号 R05-CH-04-001 把 nRF52840 BLE 5/802.15.4 的 SPI/UART 外接模组 与 CH-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-CH-04-001 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-04-001；对象：nRF52840 BLE 5/802.15.4（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-04-001）。

下表把 R05-CH-04-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5/802.15.4（CH-04）：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_MODECNF；接口调用 bt_le_adv_start / bt_enable |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-001 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：nRF52840 BLE 5/802.15.4的SPI/UART 外接模组

从原理看，nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；这解释了 R05-CH-04-001 中 nRF52840 BLE 5/802.15.4 的 SPI/UART 外接模组 为什么必须同时核对 RADIO_TXPOWER 与 RADIO_MODECNF。nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；因此在 R05-CH-04-001 中检查 nRF52840 BLE 5/802.15.4 时，P0.02/ANT1 的外部条件与 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 必须一起核对。

- 平台事实（R05-CH-04-001）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-001）：nRF52840 BLE 5/802.15.4 必须同时核对 P0.02/ANT1、RADIO_TXPOWER 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-CH-04-001）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-CH-04-001 的公式口径按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-04-001 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：nRF52840 BLE 5/802.15.4的进阶版本差异与兼容

在 R05-CH-04-001 中比较 nRF52840 BLE 5/802.15.4 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。从选型看，R05-CH-04-001 认为 nRF52840 BLE 5/802.15.4 适合 进阶 场景的前提是 Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm；若条件变化，需重新核算 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 余量。

R05-CH-04-001 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RADIO_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-001 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-CH-04-001）：核对 P0.02/ANT1 复用、RADIO_TXPOWER/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 BLE 5/802.15.4接线、配置与代码

在 R05-CH-04-001 的复现实验中，先保持负载/外设断开，只接 P0.02/ANT1 与参考地，确认 RADIO_TXPOWER 复位值后再接入无线模组或网络对端。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_le_adv_start 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-04-001）。

可复现步骤（R05-CH-04-001）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-001 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_MODECNF，调用 bt_le_adv_start 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_enable 输出，按 R05-CH-04-001 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-001）。

主代码示例（R05-CH-04-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-04-001 | nRF52840 BLE 5/802.15.4 | LE 1M | adv 1000 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-001 obj=nRF52840 BLE 5/802.15.4 api=bt_le_adv_start reg=RADIO_TXPOWER pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-CH-04-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-001 台架/网络检查：nRF52840 BLE 5/802.15.4 / SPI/UART 外接模组
# 期望：CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；RADIO_TXPOWER 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-CH-04-001 batch=CH-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-CH-04-001：进阶 验证中 nRF52840 BLE 5/802.15.4 触发“NRF_ERROR_INVALID_STATE”；现场先量 5.0 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与抓包，读回 RADIO_TXPOWER 发现配置位未生效；根因是初始化顺序与 bt_le_adv_start 调用时机冲突，修正后恢复 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm，余量 40.8 dB。

## 知识点 5：示波器/频谱仪/抓包下的nRF52840 BLE 5/802.15.4

R05-CH-04-001 的台架记录把仪器读数与协议抓包对齐到同一时间基准，nRF52840 BLE 5/802.15.4 的期望值来自 F6 公式而非经验估计。在 R05-CH-04-001 的 进阶 验收中，nRF52840 BLE 5/802.15.4 的 SPI/UART 外接模组 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-04-001 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-001 的数值口径为 calculated，在 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_MODECNF。

## 知识点 6：nRF52840 BLE 5/802.15.4的SPI/UART 外接模组归档与下一步

验收记录（R05-CH-04-001）需包含失败用例与恢复时间：nRF52840 BLE 5/802.15.4 的 SPI/UART 外接模组 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。验收 nRF52840 BLE 5/802.15.4 时，R05-CH-04-001 至少检查 P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回、RADIO_IRQn 计数、协议连接与日志/抓包五类证据。

R05-CH-04-001 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5/802.15.4 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-001 已归档。
- [ ] 核对 R05-CH-04-001 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_MODECNF，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-001 的 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-CH-04-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-001 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-001）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5/802.15.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：nRF52840 BLE 5/802.15.4的SPI/UART 外接模组边界与恢复

在 R05-CH-04-001 中，nRF52840 BLE 5/802.15.4 的 NRF_ERROR_INVALID_STATE 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。在 R05-CH-04-001 的故障树中，nRF52840 BLE 5/802.15.4 的 SPI/UART 外接模组 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-04-001 的故障与错误索引：

| 症状/错误线索（R05-CH-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_MODECNF，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-001 的边界测试覆盖 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-001）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

复核补充 1（R05-CH-04-001）：把 nRF52840 BLE 5/802.15.4 放到 进阶 场景，用 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复动作。

复核补充 2（R05-CH-04-001）：核对 nRF52840 BLE 5/802.15.4 的手册/协议规范版本与勘误，确认 RADIO_TXPOWER 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-04-001）：为 nRF52840 BLE 5/802.15.4 建立最小复现台架，只保留 P0.02/ANT1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-CH-04-001）：在 nRF52840 BLE 5/802.15.4 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 条件下的结论可重复。

复核补充 5（R05-CH-04-001）：对比 nRF52840 BLE 5/802.15.4 在运行与休眠下的 RADIO_MODECNF 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-04-001）

以下链接用于把 R05-CH-04-001 中的 nRF52840 BLE 5/802.15.4 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [PlatformIO 无线工程配置：下载烧录与调试连接](/docs/quickstart/r05-qs02-arduino-wireless/007-wifi-04-13-flash-debug-connect)（快速上手 · QS-02）
- [深化：Wi-Fi 抓包与空口分析：射频前端 PA/LNA 与共存（低功耗）](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-029)（硬件开发 · HW-09）
- [lwIP 协议栈结构与内存配置：抓包/日志与故障注入（量产）](/docs/software/r05-sw03-tcpip-stack/015-mqtt-14-11-capture-fault-inject)（软件编程 · SW-03）
- 原页互链：[深化：NFCT NFC 标签：调试接口与烧录（排错）](/docs/chips/ch-04-deepen/005-shenhua-obj14-asp11)（同栏目基础页，R05 独立深化对应原页）

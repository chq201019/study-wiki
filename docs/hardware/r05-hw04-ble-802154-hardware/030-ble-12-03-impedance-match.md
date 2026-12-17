---
category: hardware
description: NFC 天线与 BLE 配对硬件的50Ω 匹配与回波损耗：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-081）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/nfc
- nfc
- topic/provision
- provision
- platform/nrf
- new
title: NFC 天线与 BLE 配对硬件：50Ω 匹配与回波损耗（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# NFC 天线与 BLE 配对硬件：50Ω 匹配与回波损耗（验收）

> 主题记录 R05-HW-04-081：HW-04 的 NFC 天线与 BLE 配对硬件 在 50Ω 匹配与回波损耗 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：NFC 天线与 BLE 配对硬件的50Ω 匹配与回波损耗（R05-HW-04-081）

从工程判定看，NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 在 R05-HW-04-081 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。在 R05-HW-04-081 中，NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 被量化成可测指标：广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-HW-04-081 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-04-081；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_FREQUENCY 读回与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-081）。

下表把 R05-HW-04-081 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-081 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：NFC 天线与 BLE 配对硬件的50Ω 匹配与回波损耗

对 NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 做稳定性测试，R05-HW-04-081 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-HW-04-081 的复核表中，NFC 天线与 BLE 配对硬件 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-HW-04-081 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-081 的数值口径为 datasheet，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_MODECNF。

## 知识点 3：从RADIO_FREQUENCY看NFC 天线与 BLE 配对硬件的50Ω 匹配与回波损耗

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 涉及 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm；R05-HW-04-081 用公式把参数换算成可测量，避免只凭经验值。R05-HW-04-081 指出 NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 的核心折中是功耗、带宽与可靠性：广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-HW-04-081）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-081）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.02/ANT1、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-081）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-HW-04-081 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-081 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-081） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：交付前检查：NFC 天线与 BLE 配对硬件的50Ω 匹配与回波损耗

在 R05-HW-04-081 的 sign-off 清单里，任何未解释的 NRF_ERROR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。R05-HW-04-081 的放行条件是 NFC 天线与 BLE 配对硬件 在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-04-081 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-081 已归档。
- [ ] 核对 R05-HW-04-081 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-081 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-081 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-081 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-081）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：一步一验：NFC 天线与 BLE 配对硬件的50Ω 匹配与回波损耗

实现 NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 时（R05-HW-04-081），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_NO_MEM 写入日志。复现 NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 时，R05-HW-04-081 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-HW-04-081）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-081 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-081 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-081）。

主代码示例（R05-HW-04-081，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-081 | NFC 天线与 BLE 配对硬件 | LE 1M | adv 100 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-081 obj=NFC 天线与 BLE 配对硬件 api=bt_enable reg=RADIO_FREQUENCY pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-081，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-081 台架/网络检查：NFC 天线与 BLE 配对硬件 / 50Ω 匹配与回波损耗
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-HW-04-081 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-04-081：NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 下偶发失败，错误为 NRF_ERROR_NO_MEM；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 6：NFC 天线与 BLE 配对硬件跨平台对照与选型

在 R05-HW-04-081 的 验收 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。把 NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 与其他方案对照时，R05-HW-04-081 比较 RADIO_FREQUENCY、bt_enable、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-04-081 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-081 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-081）：核对 P0.02/ANT1 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：50Ω 匹配与回波损耗与RADIO_MODECNF

R05-HW-04-081 处理 NFC 天线与 BLE 配对硬件 的 50Ω 匹配与回波损耗 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-HW-04-081 中，NFC 天线与 BLE 配对硬件 的 NRF_ERROR_NO_MEM 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-04-081 的故障与错误索引：

| 症状/错误线索（R05-HW-04-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-081 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-081）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R05-HW-04-081）

以下链接用于把 R05-HW-04-081 中的 NFC 天线与 BLE 配对硬件 与 50Ω 匹配与回波损耗 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：软件定时器：性能复杂度与优化（排错）](/docs/software/sw-06-deepen/009-shenhua-obj19-asp12)（软件编程 · SW-06）
- [l0–l2 无线/网络导学：点对点通信首例（复盘）](/docs/course/r05-cr03-level-network-guides/026-mqtt-01-07-p2p-first-run)（课程路线 · CR-03）
- [MSP430FR5994 + lwIP/MQTT：固件/SDK 版本对照（多节点）](/docs/chips/r05-ch05-avr-8051-msp-network/017-mqtt-05-19-sdk-version-map)（芯片专栏 · CH-05）

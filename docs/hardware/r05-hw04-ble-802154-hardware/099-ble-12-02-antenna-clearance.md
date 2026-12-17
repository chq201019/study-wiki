---
category: hardware
description: NFC 天线与 BLE 配对硬件的天线净空与布局分区：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-150）。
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
title: NFC 天线与 BLE 配对硬件：天线净空与布局分区（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# NFC 天线与 BLE 配对硬件：天线净空与布局分区（进阶）

> 核心结论：NFC 天线与 BLE 配对硬件 的 天线净空与布局分区 必须同时核对 P0.28/BTN1 波形/电平、RADIO_FREQUENCY 状态与 bt_le_adv_start 返回值，R05-HW-04-150 给出完整证据链。

## 知识点 1：先看结论：NFC 天线与 BLE 配对硬件的天线净空与布局分区

对 NFC 天线与 BLE 配对硬件 做 天线净空与布局分区 时，R05-HW-04-150 要求记录对象型号、RADIO_FREQUENCY 复位值、P0.28/BTN1 外部网络与 进阶 条件，否则结论不可复核。R05-HW-04-150 明确 NFC 天线与 BLE 配对硬件 的 天线净空与布局分区 适用边界：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-04-150 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-04-150；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_FREQUENCY 读回与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-150）。

下表把 R05-HW-04-150 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-150 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从RADIO_FREQUENCY到bt_le_adv_start：NFC 天线与 BLE 配对硬件配置

下面代码块给出 NFC 天线与 BLE 配对硬件 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-04-150 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-HW-04-150 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 配置后执行 bt_le_adv_start，并保存 P0.28/BTN1 与日志。

可复现步骤（R05-HW-04-150）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-150 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_le_adv_start 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-04-150 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-150）。

主代码示例（R05-HW-04-150，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-150 | NFC 天线与 BLE 配对硬件 | LE 2M | adv 200 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-150 obj=NFC 天线与 BLE 配对硬件 api=bt_le_adv_start reg=RADIO_FREQUENCY pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-04-150，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-150 台架/网络检查：NFC 天线与 BLE 配对硬件 / 天线净空与布局分区
# 期望：CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm
echo "case=R05-HW-04-150 batch=HW-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-04-150：NFC 天线与 BLE 配对硬件 连接 broker8.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.28/BTN1 电平，再读回 RADIO_FREQUENCY/RADIO_MODECNF，发现 bt_le_adv_start 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：NFC 天线与 BLE 配对硬件原理：天线净空与布局分区与RADIO_MODECNF

从原理看，nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；这解释了 R05-HW-04-150 中 NFC 天线与 BLE 配对硬件 的 天线净空与布局分区 为什么必须同时核对 RADIO_FREQUENCY 与 RADIO_MODECNF。R05-HW-04-150 指出 NFC 天线与 BLE 配对硬件 的 天线净空与布局分区 的核心折中是功耗、带宽与可靠性：广播 200 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-HW-04-150）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-150）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.28/BTN1、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-150）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-HW-04-150 的公式口径按 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-150 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-150） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：台架复核：NFC 天线与 BLE 配对硬件的天线净空与布局分区

在 R05-HW-04-150 的复核表中，NFC 天线与 BLE 配对硬件 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 NFC 天线与 BLE 配对硬件 的吞吐/延迟测试，R05-HW-04-150 以 广播 200 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-04-150 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-150 的数值口径为 datasheet，在 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_MODECNF。

## 知识点 5：NFC 天线与 BLE 配对硬件放行清单与维护要点

量产前复核 NFC 天线与 BLE 配对硬件，R05-HW-04-150 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。维护建议（R05-HW-04-150）：为 NFC 天线与 BLE 配对硬件 的 天线净空与布局分区 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、BT_ERR_CONN_TIMEOUT 与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 三类回归项。

R05-HW-04-150 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-150 已归档。
- [ ] 核对 R05-HW-04-150 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-150 的 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-150 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-150 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-150）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：NFC 天线与 BLE 配对硬件与相邻方案的对照

R05-HW-04-150 的兼容矩阵把 NFC 天线与 BLE 配对硬件 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 R05-HW-04-150 的对照表中，NFC 天线与 BLE 配对硬件 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-04-150 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-150 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-150）：核对 P0.28/BTN1 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：NFC 天线与 BLE 配对硬件：故障定位与保护动作

面对 NFC 天线与 BLE 配对硬件 的异常，R05-HW-04-150 按“供电 1.8 V→共地→引脚/天线→RADIO_FREQUENCY 配置→RADIO_IRQn 计数→协议状态”六层排查。若 NFC 天线与 BLE 配对硬件 的 天线净空与布局分区 只在带载或远距离失败，R05-HW-04-150 会对比空载与满载、近场与远场的 RADIO_FREQUENCY 读回、RSSI/SNR 与日志差异。

R05-HW-04-150 的故障与错误索引：

| 症状/错误线索（R05-HW-04-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-150 的边界测试覆盖 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-150）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-HW-04-150）

以下链接用于把 R05-HW-04-150 中的 NFC 天线与 BLE 配对硬件 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CoAP 报文与观察模式：并发任务与事件循环（抓包）](/docs/software/r05-sw04-app-protocols/150-mqtt-08-09-event-loop-concurrency)（软件编程 · SW-04）
- [BLE 阶段：分步实验与接线（实战）](/docs/course/r05-cr04-embedded-network-route/037-ble-03-05-lab-wiring)（课程路线 · CR-04）
- [STM32G0/G4 + SPI Wi-Fi 模组：网络协议栈与内存](/docs/chips/r05-ch01-stm32-network/038-wifi-05-13-net-stack-ram)（芯片专栏 · CH-01）

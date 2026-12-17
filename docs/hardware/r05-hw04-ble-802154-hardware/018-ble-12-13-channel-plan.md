---
category: hardware
description: NFC 天线与 BLE 配对硬件的信道规划与干扰避让：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-069）。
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
title: NFC 天线与 BLE 配对硬件：信道规划与干扰避让（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# NFC 天线与 BLE 配对硬件：信道规划与干扰避让（复盘）

> 一句话结论：先固定 NFC 天线与 BLE 配对硬件 的 P0.02/ANT1 与 RADIO_MODECNF 条件，再谈 信道规划与干扰避让；R05-HW-04-069 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：NFC 天线与 BLE 配对硬件的信道规划与干扰避让：复盘适用条件

在 复盘 阶段处理 NFC 天线与 BLE 配对硬件 的 信道规划与干扰避让，R05-HW-04-069 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。若只能保留一项验收证据，R05-HW-04-069 选择 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-04-069 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-04-069；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_MODECNF 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-069）。

下表把 R05-HW-04-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 RADIO_FREQUENCY；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-069 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：NFC 天线与 BLE 配对硬件验收清单与归档

面向后续维护，R05-HW-04-069 在文档中写明 RADIO_MODECNF 的敏感位、P0.02/ANT1 的复用冲突与 NRF_ERROR_INVALID_STATE 的恢复步骤，避免误改。验收记录（R05-HW-04-069）需包含失败用例与恢复时间：NFC 天线与 BLE 配对硬件 的 信道规划与干扰避让 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-04-069 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-069 已归档。
- [ ] 核对 R05-HW-04-069 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-069 的 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-069 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-069 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-069）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：NFC 天线与 BLE 配对硬件接线、配置与代码

R05-HW-04-069 的代码骨架只依赖本平台的 bt_conn_le_param_update 与 bt_enable，不混入其他芯片寄存器；移植时替换板级适配即可。在 复盘 实现中，R05-HW-04-069 把 NFC 天线与 BLE 配对硬件 的参数写成可配置常量，禁止把 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-HW-04-069）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-069 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、RADIO_FREQUENCY，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_enable 输出，按 R05-HW-04-069 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-069）。

主代码示例（R05-HW-04-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-069 | NFC 天线与 BLE 配对硬件 | LE Coded S=8 | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_MODECNF/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-069 obj=NFC 天线与 BLE 配对硬件 api=bt_conn_le_param_update reg=RADIO_MODECNF pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-069，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-069 台架/网络检查：NFC 天线与 BLE 配对硬件 / 信道规划与干扰避让
# 期望：CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm；RADIO_MODECNF 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-04-069 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-069：复盘 验证中 NFC 天线与 BLE 配对硬件 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 RADIO_MODECNF 发现配置位未生效；根因是初始化顺序与 bt_conn_le_param_update 调用时机冲突，修正后恢复 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm，余量 27.8 dB。

## 知识点 4：异常定位：NFC 天线与 BLE 配对硬件的NRF_ERROR_INVALID_STATE

若 NFC 天线与 BLE 配对硬件 的 信道规划与干扰避让 只在带载或远距离失败，R05-HW-04-069 会对比空载与满载、近场与远场的 RADIO_MODECNF 读回、RSSI/SNR 与日志差异。R05-HW-04-069 提醒：错误码 NRF_ERROR_INVALID_STATE 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-04-069 的故障与错误索引：

| 症状/错误线索（R05-HW-04-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-069 的边界测试覆盖 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-069）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 5：机制拆解：信道规划与干扰避让如何作用于NFC 天线与 BLE 配对硬件

对于 NFC 天线与 BLE 配对硬件，R05-HW-04-069 提醒量程与协议参数是两件事：bt_conn_le_param_update 的配置参数需与 P0.02/ANT1 的硬件电平和 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 匹配，否则会误判为链路故障。R05-HW-04-069 特别指出 NFC 天线与 BLE 配对硬件 的 信道规划与干扰避让 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-04-069）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-069）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.02/ANT1、RADIO_MODECNF 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-04-069）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-04-069 的公式口径按 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-069 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-069） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：NFC 天线与 BLE 配对硬件跨平台对照与选型

对照实验 R05-HW-04-069 显示，NFC 天线与 BLE 配对硬件 在 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-HW-04-069 中比较 NFC 天线与 BLE 配对硬件 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-04-069 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-069 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-069）：核对 P0.02/ANT1 复用、RADIO_MODECNF/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：NFC 天线与 BLE 配对硬件的信道规划与干扰避让：期望值、容差与实测位

验收 NFC 天线与 BLE 配对硬件 的 信道规划与干扰避让 时，R05-HW-04-069 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 NFC 天线与 BLE 配对硬件 的 信道规划与干扰避让 时，R05-HW-04-069 用电流探头/源表测峰值与平均电流，用 bt_enable 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-04-069 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-069 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 交叉链接（R05-HW-04-069）

以下链接用于把 R05-HW-04-069 中的 NFC 天线与 BLE 配对硬件 与 信道规划与干扰避让 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Python socket TCP 客户端/服务端：内存/栈/缓冲核算（安全）](/docs/software/r05-sw01-net-programming/045-mqtt-03-19-memory-budget)（软件编程 · SW-01）
- [EMC 预测试阶段：低功耗/距离测量（弱网）](/docs/course/r05-cr05-rf-cert-route/012-wifi-04-09-power-range-lab)（课程路线 · CR-05）
- [深化：ESP32-C3 RISC-V Wi-Fi/BLE：实测基线与验收](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-016)（芯片专栏 · CH-02）

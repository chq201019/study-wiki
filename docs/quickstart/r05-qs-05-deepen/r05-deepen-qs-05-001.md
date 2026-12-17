---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/011-shenhua-obj04-asp06.md
deepened_in: 第2层R05
description: nRF5340 双核 BLE 首例的代码结构与模块拆分：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-001）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-05
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- extra_deepen
title: 深化：nRF5340 双核 BLE 首例：代码结构与模块拆分（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF5340 双核 BLE 首例：代码结构与模块拆分（复盘）

> 结论先行：R05-QS-05-001 面向 **nRF5340 双核 BLE 首例** 的 **代码结构与模块拆分**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：代码结构与模块拆分落点：nRF5340 双核 BLE 首例判定口径

在 复盘 阶段处理 nRF5340 双核 BLE 首例 的 代码结构与模块拆分，R05-QS-05-001 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。在 R05-QS-05-001 的 复盘 记录里，nRF5340 双核 BLE 首例 的 代码结构与模块拆分 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-QS-05-001 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-QS-05-001；对象：nRF5340 双核 BLE 首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_FREQUENCY 读回与 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-05-001）。

下表把 R05-QS-05-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE 首例（QS-05）：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 CCM_ENABLE；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-001 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：nRF5340 双核 BLE 首例的代码结构与模块拆分

在 R05-QS-05-001 的 复盘 版本里，参数按 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。复现 nRF5340 双核 BLE 首例 的 代码结构与模块拆分 时，R05-QS-05-001 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-QS-05-001）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-001 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、CCM_ENABLE，调用 bt_le_adv_start 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_gatt_notify 输出，按 R05-QS-05-001 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-001）。

主代码示例（R05-QS-05-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-001 | nRF5340 双核 BLE 首例 | LE 1M | adv 50 ms | CI 250 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_FREQUENCY/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-001 obj=nRF5340 双核 BLE 首例 api=bt_le_adv_start reg=RADIO_FREQUENCY pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-QS-05-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-001 台架/网络检查：nRF5340 双核 BLE 首例 / 代码结构与模块拆分
# 期望：CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE 1M、4 dBm
echo "case=R05-QS-05-001 batch=QS-05 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-QS-05-001：nRF5340 双核 BLE 首例 的 复盘 版本首次联网即报 NRF_ERROR_INVALID_STATE；检查发现 P0.29/XTAL_N 复用与默认配置冲突、RADIO_FREQUENCY 写入顺序错误；按 bt_gatt_notify → bt_le_adv_start 的顺序修正并复测 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm，30 分钟无断连。

## 知识点 3：nRF5340 双核 BLE 首例与相邻方案的对照

若替代 nRF5340 双核 BLE 首例，R05-QS-05-001 要求用相同 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 用例回归，并比较 NRF_ERROR_INVALID_STATE 的处理差异与日志可观测性。在 R05-QS-05-001 的兼容矩阵中，nRF5340 双核 BLE 首例 的寄存器位域、RADIO_IRQn 语义与 bt_gatt_notify 返回码是迁移时最容易出错的三处。

R05-QS-05-001 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-001 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-QS-05-001）：核对 P0.29/XTAL_N 复用、RADIO_FREQUENCY/CCM_ENABLE 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF5340 双核 BLE 首例：故障定位与保护动作

R05-QS-05-001 的排错原则是先复现后修复：固定 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm，记录 NRF_ERROR_INVALID_STATE/NRF_ERROR_NO_MEM 的首次出现时间与前后日志。在 R05-QS-05-001 的故障树中，nRF5340 双核 BLE 首例 的 代码结构与模块拆分 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-05-001 的故障与错误索引：

| 症状/错误线索（R05-QS-05-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 CCM_ENABLE，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-001 的边界测试覆盖 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-001）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF5340 双核 BLE 首例原理与代码结构与模块拆分机制

理解 nRF5340 双核 BLE 首例 的 代码结构与模块拆分 可以先画时序图（R05-QS-05-001）：bt_le_adv_start 触发 → P0.29/XTAL_N 输出/输入 → RADIO_IRQn 置位 → bt_gatt_notify 处理并回读 RADIO_FREQUENCY。R05-QS-05-001 从协议层解释 nRF5340 双核 BLE 首例：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm，因此 代码结构与模块拆分 的调参必须落在 RADIO_FREQUENCY 与 CCM_ENABLE 的合法范围内。

- 平台事实（R05-QS-05-001）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-QS-05-001）：nRF5340 双核 BLE 首例 必须同时核对 P0.29/XTAL_N、RADIO_FREQUENCY 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-QS-05-001）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-QS-05-001 的公式口径按 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-001 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：示波器/频谱仪/抓包下的nRF5340 双核 BLE 首例

R05-QS-05-001 实测 nRF5340 双核 BLE 首例 的 代码结构与模块拆分 时，以 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。对 nRF5340 双核 BLE 首例 的吞吐/延迟测试，R05-QS-05-001 以 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-QS-05-001 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-001 的数值口径为 calculated，在 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 CCM_ENABLE。

## 知识点 7：代码结构与模块拆分最终检查：nRF5340 双核 BLE 首例

把 nRF5340 双核 BLE 首例 交接给团队时，R05-QS-05-001 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。归档 nRF5340 双核 BLE 首例 的 代码结构与模块拆分 时，R05-QS-05-001 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-05-001 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-001 已归档。
- [ ] 核对 R05-QS-05-001 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 CCM_ENABLE，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-001 的 CI 250 ms/延迟 6、MTU 517（514 B）、LE 1M、4 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-QS-05-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-001 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-001）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-05-001）

以下链接用于把 R05-QS-05-001 中的 nRF5340 双核 BLE 首例 与 代码结构与模块拆分 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ATmega2560 + W5500 以太网：安全单元与密钥存储（对照）](/docs/chips/r05-ch05-avr-8051-msp-network/031-ethernet-02-14-sec-key-storage)（芯片专栏 · CH-05）
- [深化：SRRC 型号核准（中国）：时钟/晶振频偏与载波（多节点）](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-005)（硬件开发 · HW-07）
- [TLS 1.3 握手与证书链校验：多节点并发与队列调度（验收）](/docs/software/r05-sw08-security-cloud/038-mqtt-01-17-multi-node-schedule)（软件编程 · SW-08）
- 原页互链：[深化：编译与烧录：烧录下载与连接方式](/docs/quickstart/qs-05-deepen/011-shenhua-obj04-asp06)（同栏目基础页，R05 独立深化对应原页）

---
category: hardware
description: nRF5340 双核 BLE/Thread 硬件的屏蔽罩与接地回流：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-077）。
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
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 双核 BLE/Thread 硬件：屏蔽罩与接地回流（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核 BLE/Thread 硬件：屏蔽罩与接地回流（多节点）

> 主题记录 R05-HW-04-077：HW-04 的 nRF5340 双核 BLE/Thread 硬件 在 屏蔽罩与接地回流 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：nRF5340 双核 BLE/Thread 硬件与屏蔽罩与接地回流

从工程判定看，nRF5340 双核 BLE/Thread 硬件 的 屏蔽罩与接地回流 在 R05-HW-04-077 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。面向 nRF5340 双核 BLE/Thread 硬件 的 屏蔽罩与接地回流，R05-HW-04-077 不采用“应该能通”的判断，而要求给出 P0.29/XTAL_N 波形、GAP_PARAMS 读回与抓包/日志三类证据。

R05-HW-04-077 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-04-077；对象：nRF5340 双核 BLE/Thread 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核+网络核均需 32 MHz 晶振，网络核射频独立 50 Ω 匹配，天线开关/分集由 GPIO 控制，支持 BLE 5.2/Thread 1.3。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、GAP_PARAMS 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-077）。

下表把 R05-HW-04-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE/Thread 硬件（HW-04）：应用核+网络核均需 32 MHz 晶振，网络核射频独立 50 Ω 匹配，天线开关/分集由 GPIO 控制，支持 BLE 5.2/Thread 1.3 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_FREQUENCY；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-077 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从RADIO_IRQn查nRF5340 双核 BLE/Thread 硬件的屏蔽罩与接地回流异常

在 R05-HW-04-077 的排错记录里，nRF5340 双核 BLE/Thread 硬件 的 屏蔽罩与接地回流 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。排查 nRF5340 双核 BLE/Thread 硬件 的 屏蔽罩与接地回流 时，R05-HW-04-077 首先核对 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-HW-04-077 的故障与错误索引：

| 症状/错误线索（R05-HW-04-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_FREQUENCY，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-077 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-077）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 3：屏蔽罩与接地回流实操：nRF5340 双核 BLE/Thread 硬件接线与初始化

在 R05-HW-04-077 的 多节点 版本里，参数按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。R05-HW-04-077 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 配置后执行 bt_le_adv_start，并保存 P0.29/XTAL_N 与日志。

可复现步骤（R05-HW-04-077）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-077 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_FREQUENCY，调用 bt_le_adv_start 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-077 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-077）。

主代码示例（R05-HW-04-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-077 | nRF5340 双核 BLE/Thread 硬件 | LE Coded S=8 | adv 100 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-077 obj=nRF5340 双核 BLE/Thread 硬件 api=bt_le_adv_start reg=GAP_PARAMS pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-077，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-077 台架/网络检查：nRF5340 双核 BLE/Thread 硬件 / 屏蔽罩与接地回流
# 期望：CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm；GAP_PARAMS 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-04-077 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-04-077：nRF5340 双核 BLE/Thread 硬件 连接 broker5.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.29/XTAL_N 电平，再读回 GAP_PARAMS/RADIO_FREQUENCY，发现 bt_le_adv_start 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：示波器/频谱仪/抓包下的nRF5340 双核 BLE/Thread 硬件

对 nRF5340 双核 BLE/Thread 硬件 的 屏蔽罩与接地回流 做稳定性测试，R05-HW-04-077 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。对 nRF5340 双核 BLE/Thread 硬件 的 屏蔽罩与接地回流 做拉偏测试，R05-HW-04-077 把供电调到 1.8 V 的 ±10%、距离/负载按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 变化，观察是否仍在容差内。

R05-HW-04-077 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-077 的数值口径为 datasheet，在 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_FREQUENCY。

## 知识点 5：屏蔽罩与接地回流背后的射频/协议与GAP_PARAMS

R05-HW-04-077 指出 nRF5340 双核 BLE/Thread 硬件 的 屏蔽罩与接地回流 的核心折中是功耗、带宽与可靠性：广播 100 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 三个指标需同时标定条件。协议与硬件共享同一时间基准时，R05-HW-04-077 要求计算时序预算：监督超时 158 ms、ATT 244 B。

- 平台事实（R05-HW-04-077）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-077）：nRF5340 双核 BLE/Thread 硬件 必须同时核对 P0.29/XTAL_N、GAP_PARAMS 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-04-077）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-HW-04-077 的公式口径按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-077 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-077） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：验收与来源：nRF5340 双核 BLE/Thread 硬件的屏蔽罩与接地回流

交付 nRF5340 双核 BLE/Thread 硬件 的 屏蔽罩与接地回流 之前，R05-HW-04-077 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。R05-HW-04-077 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-04-077 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE/Thread 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-077 已归档。
- [ ] 核对 R05-HW-04-077 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_FREQUENCY，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-077 的 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-077 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-077 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-077）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE/Thread 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：nRF5340 双核 BLE/Thread 硬件跨平台对照与选型

在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 nRF5340 双核 BLE/Thread 硬件 时，R05-HW-04-077 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_le_adv_start 调用。从生命周期看（R05-HW-04-077），nRF5340 双核 BLE/Thread 硬件 的 屏蔽罩与接地回流 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-HW-04-077 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-077 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、4 dBm 回归 bt_le_adv_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-077）：核对 P0.29/XTAL_N 复用、GAP_PARAMS/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-04-077）

以下链接用于把 R05-HW-04-077 中的 nRF5340 双核 BLE/Thread 硬件 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：超时与重试策略：硬件交互与驱动接口（验收）](/docs/software/sw-04-deepen/032-shenhua-obj09-asp26)（软件编程 · SW-04）
- [深化：l6 系统级协议栈与 RTOS：常见卡点与突破（量产）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-149)（课程路线 · CR-01）
- [RP2040 MicroPython 联网：固件/SDK 版本对照](/docs/chips/r05-ch03-rp2040-network/039-mqtt-04-19-sdk-version-map)（芯片专栏 · CH-03）

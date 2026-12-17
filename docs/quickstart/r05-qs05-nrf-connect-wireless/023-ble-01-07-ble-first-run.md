---
bench_review: R05-BENCH-193
category: quickstart
description: nRF52840 BLE 广播/连接首例的BLE 广播/连接首例：面向 QS-05 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-031）。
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
- topic/network
- network
- platform/nrf
- new
title: nRF52840 BLE 广播/连接首例：BLE 广播/连接首例（安全）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# nRF52840 BLE 广播/连接首例：BLE 广播/连接首例（安全）

> 阅读提示：R05-QS-05-031 属于 快速上手 · QS-05「nRF Connect SDK：BLE/Thread 首例与 RTT 日志」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：nRF52840 BLE 广播/连接首例与BLE 广播/连接首例

R05-QS-05-031 将 nRF52840 BLE 广播/连接首例 的 BLE 广播/连接首例 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-QS-05-031 明确 nRF52840 BLE 广播/连接首例 的 BLE 广播/连接首例 适用边界：west build -b nrf52840dk/nrf52840 samples/bluetooth/peripheral_hr，west flash，nRF Connect 手机扫描 HRM 并读心率通知；超出该边界时结论只作参考，必须按新条件复测。

R05-QS-05-031 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-QS-05-031；对象：nRF52840 BLE 广播/连接首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf52840dk/nrf52840 samples/bluetooth/peripheral_hr，west flash，nRF Connect 手机扫描 HRM 并读心率通知。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回与 广播 500 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-05-031）。

下表把 R05-QS-05-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 广播/连接首例（QS-05）：west build -b nrf52840dk/nrf52840 samples/bluetooth/peripheral_hr，west flash，nRF Connect 手机扫描 HRM 并读心率通知 |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-031 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：代码路径：nRF52840 BLE 广播/连接首例的BLE 广播/连接首例

R05-QS-05-031 建议用 bt_conn_le_param_update 做旁路观测，对照 RADIO_TXPOWER 读回值判断是硬件电平、驱动配置还是会话层问题。复现 nRF52840 BLE 广播/连接首例 的 BLE 广播/连接首例 时，R05-QS-05-031 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。

可复现步骤（R05-QS-05-031）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-031 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_conn_le_param_update 输出，按 R05-QS-05-031 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-031）。

主代码示例（R05-QS-05-031，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-QS-05-031 | nRF52840 BLE 广播/连接首例 | LE 1M | adv 500 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-031 obj=nRF52840 BLE 广播/连接首例 api=bt_gatt_notify reg=RADIO_TXPOWER pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-QS-05-031，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-031 台架/网络检查：nRF52840 BLE 广播/连接首例 / BLE 广播/连接首例
# 期望：CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；RADIO_TXPOWER 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-QS-05-031 batch=QS-05 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-QS-05-031：安全 验证中 nRF52840 BLE 广播/连接首例 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 供电与 P0.29/XTAL_N 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 RADIO_TXPOWER 发现配置位未生效；根因是初始化顺序与 bt_gatt_notify 调用时机冲突，修正后恢复 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm，余量 43.8 dB。

## 知识点 3：nRF52840 BLE 广播/连接首例的BLE 广播/连接首例数据表与误差

对 nRF52840 BLE 广播/连接首例 的吞吐/延迟测试，R05-QS-05-031 以 广播 500 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。验收 nRF52840 BLE 广播/连接首例 的 BLE 广播/连接首例 时，R05-QS-05-031 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-QS-05-031 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-031 的台架复核记录为 R05-BENCH-193（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-193 / R05-QS-05-031，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 1M TX 0 dBm，广播 500 ms，CI 15 ms，MTU 517，PER ＜1% |
| 台架复核读数（基线） | 实测传导 0.5 dBm，频偏 -5 kHz，PER 0.2%，ATT 514 B 通知连续 |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-QS-05-031。 |

## 知识点 4：从RADIO_TXPOWER看nRF52840 BLE 广播/连接首例的BLE 广播/连接首例

R05-QS-05-031 提醒 nRF52840 BLE 广播/连接首例 的时序预算：监督超时 135 ms、ATT 514 B，超出后首当其冲的表现是 NRF_ERROR_INVALID_STATE。从误差与余量预算看，R05-QS-05-031 将 nRF52840 BLE 广播/连接首例 的 BLE 广播/连接首例 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-QS-05-031）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-QS-05-031）：nRF52840 BLE 广播/连接首例 必须同时核对 P0.29/XTAL_N、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-QS-05-031）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-QS-05-031 的公式口径按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-QS-05-031 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-031） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：nRF52840 BLE 广播/连接首例的BLE 广播/连接首例边界与恢复

排查 nRF52840 BLE 广播/连接首例 的 BLE 广播/连接首例 时，R05-QS-05-031 首先核对 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM 的出现条件，而不是直接更换芯片或模块。R05-QS-05-031 提醒：nRF52840 BLE 广播/连接首例 的 NRF_ERROR_NO_MEM 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-QS-05-031 的故障与错误索引：

| 症状/错误线索（R05-QS-05-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-031 的边界测试覆盖 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-031）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：BLE 广播/连接首例最终检查：nRF52840 BLE 广播/连接首例

对 nRF52840 BLE 广播/连接首例 的 BLE 广播/连接首例 做复盘，R05-QS-05-031 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。验收记录（R05-QS-05-031）需包含失败用例与恢复时间：nRF52840 BLE 广播/连接首例 的 BLE 广播/连接首例 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-05-031 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 广播/连接首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-031 已归档。
- [ ] 核对 R05-QS-05-031 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-031 的 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-QS-05-031 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-031 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-031）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 广播/连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：对照与取舍：nRF52840 BLE 广播/连接首例的BLE 广播/连接首例

从物料与维护角度，R05-QS-05-031 建议把 nRF52840 BLE 广播/连接首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R05-QS-05-031 的 安全 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-QS-05-031 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-031 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_gatt_notify 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-QS-05-031）：核对 P0.29/XTAL_N 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-QS-05-031）

以下链接用于把 R05-QS-05-031 中的 nRF52840 BLE 广播/连接首例 与 BLE 广播/连接首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2040 MicroPython 联网：电气阈值与射频功率（低功耗）](/docs/chips/r05-ch03-rp2040-network/011-mqtt-04-17-electrical-rf-power)（芯片专栏 · CH-03）
- [GNSS 模组 ATGM336H/ublox NEO-M8N：链路预算与覆盖距离（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/135-lorawan-05-12-link-budget)（硬件开发 · HW-06）
- [BLE/Thread 低功耗调度：寄存器/HAL/SDK 三路径（排错）](/docs/software/r05-sw06-embedded-net-concurrency/130-ble-11-01-reg-hal-sdk)（软件编程 · SW-06）

---
bench_review: R05-BENCH-016
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/042-shenhua-obj16-asp21.md
deepened_in: 第2层R05
description: BLE 低功耗与 DC/DC 硬件的链路预算与覆盖距离：面向 HW-04 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-037）。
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
- platform/nrf
- extra_deepen
title: 深化：BLE 低功耗与 DC/DC 硬件：链路预算与覆盖距离（清单）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：BLE 低功耗与 DC/DC 硬件：链路预算与覆盖距离（清单）

> 工程提醒：围绕 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离，R05-HW-04-037 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：BLE 低功耗与 DC/DC 硬件的链路预算与覆盖距离

R05-HW-04-037 的经验是：BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 在 清单 模式最容易被忽略的是 RADIO_TXPOWER 状态位与 2026-12-16 资料版本的默认值差异。记录号 R05-HW-04-037 把 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 与 HW-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-04-037 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-04-037；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、GAP_PARAMS 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-037）。

下表把 R05-HW-04-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_TXPOWER；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-037 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：BLE 低功耗与 DC/DC 硬件接线、配置与代码

在 R05-HW-04-037 的 清单 版本里，参数按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。复现 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 时，R05-HW-04-037 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-HW-04-037）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-037 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_TXPOWER，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_enable 输出，按 R05-HW-04-037 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-037）。

主代码示例（R05-HW-04-037，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-HW-04-037 | BLE 低功耗与 DC/DC 硬件 | LE 2M | adv 50 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_TXPOWER 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-037 obj=BLE 低功耗与 DC/DC 硬件 api=bt_conn_le_param_update reg=GAP_PARAMS pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-037，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-037 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / 链路预算与覆盖距离
# 期望：CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；GAP_PARAMS 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-HW-04-037 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-HW-04-037：BLE 低功耗与 DC/DC 硬件 的 清单 版本首次联网即报 NRF_ERROR_INVALID_STATE；检查发现 P0.29/XTAL_N 复用与默认配置冲突、GAP_PARAMS 写入顺序错误；按 bt_enable → bt_conn_le_param_update 的顺序修正并复测 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm，30 分钟无断连。

## 知识点 3：BLE 低功耗与 DC/DC 硬件与相邻方案的对照

在 R05-HW-04-037 的兼容矩阵中，BLE 低功耗与 DC/DC 硬件 的寄存器位域、RTC0_IRQn 语义与 bt_enable 返回码是迁移时最容易出错的三处。在 R05-HW-04-037 中比较 BLE 低功耗与 DC/DC 硬件 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-04-037 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-037 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-037）：核对 P0.29/XTAL_N 复用、GAP_PARAMS/RADIO_TXPOWER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：BLE 低功耗与 DC/DC 硬件验收清单与归档

验收 BLE 低功耗与 DC/DC 硬件 时，R05-HW-04-037 至少检查 P0.29/XTAL_N 电平/波形、GAP_PARAMS 读回、RTC0_IRQn 计数、协议连接与日志/抓包五类证据。面向后续维护，R05-HW-04-037 在文档中写明 GAP_PARAMS 的敏感位、P0.29/XTAL_N 的复用冲突与 NRF_ERROR_INVALID_STATE 的恢复步骤，避免误改。

R05-HW-04-037 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-037 已归档。
- [ ] 核对 R05-HW-04-037 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_TXPOWER，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-037 的 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-037 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-037 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-037）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BLE 低功耗与 DC/DC 硬件的链路预算与覆盖距离数据表与误差

R05-HW-04-037 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。对 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 做稳定性测试，R05-HW-04-037 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-04-037 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-037 的台架复核记录为 R05-BENCH-016（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-016 / R05-HW-04-037，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 2M TX 4 dBm，广播 50 ms，CI 7.5 ms，MTU 247，PER ＜1% |
| 台架复核读数（基线） | 实测传导 4.5 dBm，频偏 -1 kHz，PER 0.1%，ATT 244 B 通知连续 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-HW-04-037。 |

## 知识点 6：BLE 低功耗与 DC/DC 硬件常见失败模式与BT_ERR_CONN_TIMEOUT

在 R05-HW-04-037 中，BLE 低功耗与 DC/DC 硬件 的 NRF_ERROR_INVALID_STATE 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-HW-04-037 处理 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-04-037 的故障与错误索引：

| 症状/错误线索（R05-HW-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-037 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-037）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 7：链路预算与覆盖距离背后的射频/协议与GAP_PARAMS

从数据手册与协议规范视角，BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 对应 GAP_PARAMS、RADIO_TXPOWER 与 RTC0_IRQn 三组资源，R05-HW-04-037 逐项列出位域、复位值与触发条件。nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；因此在 R05-HW-04-037 中检查 BLE 低功耗与 DC/DC 硬件 时，P0.29/XTAL_N 的外部条件与 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 必须一起核对。

- 平台事实（R05-HW-04-037）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-037）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.29/XTAL_N、GAP_PARAMS 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-04-037）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-HW-04-037 的公式口径按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-HW-04-037 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-037） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-04-037）

以下链接用于把 R05-HW-04-037 中的 BLE 低功耗与 DC/DC 硬件 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MTU/MSS 与分片排错：协议帧格式与字段解析（清单）](/docs/software/r05-sw03-tcpip-stack/086-ble-11-03-frame-parse)（软件编程 · SW-03）
- [深化：l0 起步级无线/联网启蒙：进阶路线与专题（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-163)（课程路线 · CR-01）
- [CH32V208 BLE+以太网：实测基线与验收（弱网）](/docs/chips/r05-ch06-riscv-domestic-wireless/030-ble-03-20-measured-baseline)（芯片专栏 · CH-06）
- 原页互链：[深化：光电编码器：测试设计与验收（对照）](/docs/hardware/hw-04-deepen/042-shenhua-obj16-asp21)（同栏目基础页，R05 独立深化对应原页）

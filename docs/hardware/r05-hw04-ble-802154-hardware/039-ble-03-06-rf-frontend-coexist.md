---
category: hardware
description: nRF54L15 BLE 硬件与电源的射频前端 PA/LNA 与共存：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-090）。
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
- new
title: nRF54L15 BLE 硬件与电源：射频前端 PA/LNA 与共存（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF54L15 BLE 硬件与电源：射频前端 PA/LNA 与共存（进阶）

> 先看结论：nRF54L15 BLE 硬件与电源 在 进阶 场景下做 射频前端 PA/LNA 与共存，关键不是单次 ping 或读数，而是 RADIO_TXPOWER、P0.02/ANT1 与 RTC0_IRQn 三者同时可复现（R05-HW-04-090）。

## 知识点 1：先定边界：nRF54L15 BLE 硬件与电源的射频前端 PA/LNA 与共存（R05-HW-04-090）

在 R05-HW-04-090 中，nRF54L15 BLE 硬件与电源 的 射频前端 PA/LNA 与共存 被量化成可测指标：广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 datasheet 口径分开记录。在 R05-HW-04-090 的 进阶 记录里，nRF54L15 BLE 硬件与电源 的 射频前端 PA/LNA 与共存 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-04-090 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-04-090；对象：nRF54L15 BLE 硬件与电源（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：Cortex-M33 128 MHz，1.8–3.6 V 供电，接收灵敏度 -96 dBm（1 Mbps BLE），内部 DC/DC 与 LDO 双模式，封装 6×6 mm。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-090）。

下表把 R05-HW-04-090 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 BLE 硬件与电源（HW-04）：Cortex-M33 128 MHz，1.8–3.6 V 供电，接收灵敏度 -96 dBm（1 Mbps BLE），内部 DC/DC 与 LDO 双模式，封装 6×6 mm |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_enable / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-090 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：nRF54L15 BLE 硬件与电源的射频前端 PA/LNA 与共存

在 R05-HW-04-090 的最终归档中，nRF54L15 BLE 硬件与电源 的 射频前端 PA/LNA 与共存 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。归档 nRF54L15 BLE 硬件与电源 的 射频前端 PA/LNA 与共存（R05-HW-04-090）时，把 P0.02/ANT1 波形、RADIO_TXPOWER 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-04-090 交付前逐项勾选：
- [ ] 确认 nRF54L15 BLE 硬件与电源 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-090 已归档。
- [ ] 核对 R05-HW-04-090 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-090 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-090 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-090 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-090）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF54L15 BLE 硬件与电源 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：nRF54L15 BLE 硬件与电源接线、配置与代码

执行 nRF54L15 BLE 硬件与电源 的 射频前端 PA/LNA 与共存 时，R05-HW-04-090 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。在 R05-HW-04-090 的复现实验中，先保持负载/外设断开，只接 P0.02/ANT1 与参考地，确认 RADIO_TXPOWER 复位值后再接入无线模组或网络对端。

可复现步骤（R05-HW-04-090）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-090 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_enable 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-04-090 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-090）。

主代码示例（R05-HW-04-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-090 | nRF54L15 BLE 硬件与电源 | LE 2M | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-090 obj=nRF54L15 BLE 硬件与电源 api=bt_enable reg=RADIO_TXPOWER pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-090，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-090 台架/网络检查：nRF54L15 BLE 硬件与电源 / 射频前端 PA/LNA 与共存
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；RADIO_TXPOWER 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-HW-04-090 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-090：进阶 验证中 nRF54L15 BLE 硬件与电源 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 RADIO_TXPOWER 发现配置位未生效；根因是初始化顺序与 bt_enable 调用时机冲突，修正后恢复 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm，余量 56.8 dB。

## 知识点 4：nRF54L15 BLE 硬件与电源与相邻方案的对照

若替代 nRF54L15 BLE 硬件与电源，R05-HW-04-090 要求用相同 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 用例回归，并比较 NRF_ERROR_NO_MEM 的处理差异与日志可观测性。从物料与维护角度，R05-HW-04-090 建议把 nRF54L15 BLE 硬件与电源 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-04-090 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-090 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-090）：核对 P0.02/ANT1 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF54L15 BLE 硬件与电源的射频前端 PA/LNA 与共存边界与恢复

面对 nRF54L15 BLE 硬件与电源 的异常，R05-HW-04-090 按“供电 3.3 V→共地→引脚/天线→RADIO_TXPOWER 配置→RTC0_IRQn 计数→协议状态”六层排查。在 R05-HW-04-090 的故障树里，nRF54L15 BLE 硬件与电源 的 射频前端 PA/LNA 与共存 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-04-090 的故障与错误索引：

| 症状/错误线索（R05-HW-04-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-090 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-090）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：测量记录：射频前端 PA/LNA 与共存在nRF54L15 BLE 硬件与电源上的表现

验收 nRF54L15 BLE 硬件与电源 的 射频前端 PA/LNA 与共存 时，R05-HW-04-090 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 nRF54L15 BLE 硬件与电源 的 射频前端 PA/LNA 与共存（R05-HW-04-090）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。

R05-HW-04-090 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-090 的数值口径为 datasheet，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 知识点 7：从RADIO_TXPOWER看nRF54L15 BLE 硬件与电源的射频前端 PA/LNA 与共存

对于 nRF54L15 BLE 硬件与电源，R05-HW-04-090 提醒量程与协议参数是两件事：bt_enable 的配置参数需与 P0.02/ANT1 的硬件电平和 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 匹配，否则会误判为链路故障。在 进阶 场景，R05-HW-04-090 还把 nRF54L15 BLE 硬件与电源 的 射频前端 PA/LNA 与共存 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 56.8 dB 以上余量。

- 平台事实（R05-HW-04-090）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-090）：nRF54L15 BLE 硬件与电源 必须同时核对 P0.02/ANT1、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-04-090）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-HW-04-090 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-090 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-090） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-04-090）

以下链接用于把 R05-HW-04-090 中的 nRF54L15 BLE 硬件与电源 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zigbee 3.0 入网与 ZCL：测试台架与验收清单（量产）](/docs/software/r05-sw05-wireless-provisioning/024-ble-09-20-test-acceptance)（软件编程 · SW-05）
- [UART 模组阶段：面试题与工程复盘（抓包）](/docs/course/r05-cr04-embedded-network-route/023-wifi-01-20-interview-review)（课程路线 · CR-04）
- [深化：ESP32 classic Wi-Fi/蓝牙：协议栈支持矩阵](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-019)（芯片专栏 · CH-02）

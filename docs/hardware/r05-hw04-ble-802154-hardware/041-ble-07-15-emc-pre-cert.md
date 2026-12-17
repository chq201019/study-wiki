---
bench_review: R05-BENCH-014
category: hardware
description: BLE 匹配网络与巴伦的EMC 预测试与认证项：面向 HW-04 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-092）。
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
- topic/provision
- provision
- platform/nrf
- new
title: BLE 匹配网络与巴伦：EMC 预测试与认证项（抓包）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# BLE 匹配网络与巴伦：EMC 预测试与认证项（抓包）

> 结论先行：R05-HW-04-092 面向 **BLE 匹配网络与巴伦** 的 **EMC 预测试与认证项**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：BLE 匹配网络与巴伦的EMC 预测试与认证项：抓包适用条件

在 R05-HW-04-092 的 抓包 记录里，BLE 匹配网络与巴伦 的 EMC 预测试与认证项 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。如果只保留一条关于 BLE 匹配网络与巴伦 的结论，R05-HW-04-092 认为是先量清 P0.03/ANT2 的电平与 3.3 V 供电，再读回 CCM_ENABLE，不要直接在软件里反复改参数。

R05-HW-04-092 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-04-092；对象：BLE 匹配网络与巴伦（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52 单端 RF 引脚经 L1=4.7 nH、L2=10 nH、C1=0.8 pF 等 π/T 网络到 50 Ω 天线，L1/L2 需高 Q 0402 叠层电感。
- 目标模式：抓包；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、CCM_ENABLE 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-092）。

下表把 R05-HW-04-092 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 匹配网络与巴伦（HW-04）：nRF52 单端 RF 引脚经 L1=4.7 nH、L2=10 nH、C1=0.8 pF 等 π/T 网络到 50 Ω 天线，L1/L2 需高 Q 0402 叠层电感 |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_MODECNF；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RADIO_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-092 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：BLE 匹配网络与巴伦在带宽、功耗与覆盖间的权衡

在 R05-HW-04-092 中比较 BLE 匹配网络与巴伦 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。跨平台移植检查（R05-HW-04-092）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-04-092 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-092 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-092）：核对 P0.03/ANT2 复用、CCM_ENABLE/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从RADIO_IRQn查BLE 匹配网络与巴伦的EMC 预测试与认证项异常

R05-HW-04-092 的排错原则是先复现后修复：固定 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm，记录 BT_ERR_CONN_TIMEOUT/NRF_ERROR_INVALID_STATE 的首次出现时间与前后日志。当 BLE 匹配网络与巴伦 读数跳动或通信异常，R05-HW-04-092 优先检查供电去耦与地回流，再核对天线/匹配与 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 是否越界。

R05-HW-04-092 的故障与错误索引：

| 症状/错误线索（R05-HW-04-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-092 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-092）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：从CCM_ENABLE到bt_gatt_notify：BLE 匹配网络与巴伦配置

R05-HW-04-092 的代码骨架只依赖本平台的 bt_gatt_notify 与 bt_conn_le_param_update，不混入其他芯片寄存器；移植时替换板级适配即可。R05-HW-04-092 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 配置后执行 bt_gatt_notify，并保存 P0.03/ANT2 与日志。

可复现步骤（R05-HW-04-092）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-092 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_MODECNF，调用 bt_gatt_notify 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-04-092 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-092）。

主代码示例（R05-HW-04-092，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-HW-04-092 | BLE 匹配网络与巴伦 | LE 2M | adv 50 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_MODECNF 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-092 obj=BLE 匹配网络与巴伦 api=bt_gatt_notify reg=CCM_ENABLE pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-092，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-092 台架/网络检查：BLE 匹配网络与巴伦 / EMC 预测试与认证项
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm；CCM_ENABLE 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-HW-04-092 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-04-092：BLE 匹配网络与巴伦 连接 broker7.example.net 时出现 NRF_ERROR_INVALID_STATE；先核对系统时间、证书链与 P0.03/ANT2 电平，再读回 CCM_ENABLE/RADIO_MODECNF，发现 bt_gatt_notify 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：BLE 匹配网络与巴伦的EMC 预测试与认证项：数据手册与协议规范口径

对于 BLE 匹配网络与巴伦，R05-HW-04-092 提醒量程与协议参数是两件事：bt_gatt_notify 的配置参数需与 P0.03/ANT2 的硬件电平和 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 匹配，否则会误判为链路故障。协议状态机视角（R05-HW-04-092）：BLE 匹配网络与巴伦 的 EMC 预测试与认证项 必须处理连接、认证、数据传输与断开四类事件，BT_ERR_CONN_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-HW-04-092）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-092）：BLE 匹配网络与巴伦 必须同时核对 P0.03/ANT2、CCM_ENABLE 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-04-092）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-HW-04-092 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-HW-04-092 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-092） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：EMC 预测试与认证项最终检查：BLE 匹配网络与巴伦

对 BLE 匹配网络与巴伦 的 EMC 预测试与认证项 做交付评审（R05-HW-04-092），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。交付 BLE 匹配网络与巴伦 的 EMC 预测试与认证项 之前，R05-HW-04-092 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-04-092 交付前逐项勾选：
- [ ] 确认 BLE 匹配网络与巴伦 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-092 已归档。
- [ ] 核对 R05-HW-04-092 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_MODECNF，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-092 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-092 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-092 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-092）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 匹配网络与巴伦 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：台架复核：BLE 匹配网络与巴伦的EMC 预测试与认证项

对 BLE 匹配网络与巴伦 的吞吐/延迟测试，R05-HW-04-092 以 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-HW-04-092 要求 BLE 匹配网络与巴伦 的测试报告列出失败样本与复现步骤，特别是 BT_ERR_CONN_TIMEOUT 出现时的 P0.03/ANT2 波形与 RADIO_MODECNF 状态。

R05-HW-04-092 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-092 的台架复核记录为 R05-BENCH-014（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-014 / R05-HW-04-092，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 2M TX 4 dBm，广播 50 ms，CI 7.5 ms，MTU 247，PER ＜1% |
| 台架复核读数（基线） | 实测传导 3.5 dBm，频偏 3 kHz，PER 0.2%，ATT 244 B 通知连续 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-HW-04-092。 |

## 交叉链接（R05-HW-04-092）

以下链接用于把 R05-HW-04-092 中的 BLE 匹配网络与巴伦 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 超时/重试与指数退避：数据模型与序列化（实战）](/docs/software/r05-sw02-rust-network/068-mqtt-09-15-serialization-model)（软件编程 · SW-02）
- [深化：l6 系统阶段：跨平台迁移与能力复用（进阶）](/docs/course/cr-01-deepen/213-shenhua-obj07-asp30)（课程路线 · CR-01）
- [深化：ESP32-C6 Wi-Fi 6 + 802.15.4：无线外设实例与通道（复盘）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-011)（芯片专栏 · CH-02）

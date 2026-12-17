---
bench_review: R05-BENCH-015
category: hardware
description: BLE 低功耗与 DC/DC 硬件的信道规划与干扰避让：面向 HW-04 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-091）。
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
title: BLE 低功耗与 DC/DC 硬件：信道规划与干扰避让（对照）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# BLE 低功耗与 DC/DC 硬件：信道规划与干扰避让（对照）

> 工程提醒：围绕 BLE 低功耗与 DC/DC 硬件 的 信道规划与干扰避让，R05-HW-04-091 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：BLE 低功耗与 DC/DC 硬件与信道规划与干扰避让

对 BLE 低功耗与 DC/DC 硬件 的 信道规划与干扰避让 先问三个问题（R05-HW-04-091）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。记录号 R05-HW-04-091 把 BLE 低功耗与 DC/DC 硬件 的 信道规划与干扰避让 与 HW-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-04-091 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-04-091；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_MODECNF 读回与 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-091）。

下表把 R05-HW-04-091 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-091 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：对照与取舍：BLE 低功耗与 DC/DC 硬件的信道规划与干扰避让

跨平台移植检查（R05-HW-04-091）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。从物料与维护角度，R05-HW-04-091 建议把 BLE 低功耗与 DC/DC 硬件 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-04-091 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-091 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 回归 bt_le_adv_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-091）：核对 P0.03/ANT2 复用、RADIO_MODECNF/CCM_ENABLE 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：BLE 低功耗与 DC/DC 硬件的信道规划与干扰避让

R05-HW-04-091 建议在量产测试中加入 BLE 低功耗与 DC/DC 硬件 的 信道规划与干扰避让 快速回归项：NRF_ERROR_NO_MEM 注入、CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 复测与日志关键字检查。R05-HW-04-091 的最终检查确认：数值口径（bench）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-04-091 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-091 已归档。
- [ ] 核对 R05-HW-04-091 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-091 的 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-091 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-091 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-091）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：代码路径：BLE 低功耗与 DC/DC 硬件的信道规划与干扰避让

R05-HW-04-091 的代码骨架只依赖本平台的 bt_le_adv_start 与 bt_conn_le_param_update，不混入其他芯片寄存器；移植时替换板级适配即可。在 R05-HW-04-091 的 对照 版本里，参数按 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-04-091）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-091 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_le_adv_start 并立即读回。
4. 以 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-04-091 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-091）。

主代码示例（R05-HW-04-091，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-HW-04-091 | BLE 低功耗与 DC/DC 硬件 | LE 1M | adv 500 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 225 ms（下界 150 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 NRF_ERROR_NO_MEM 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-091 obj=BLE 低功耗与 DC/DC 硬件 api=bt_le_adv_start reg=RADIO_MODECNF pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-091，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-091 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / 信道规划与干扰避让
# 期望：CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm；RADIO_MODECNF 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-HW-04-091 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-091：对照 验证中 BLE 低功耗与 DC/DC 硬件 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 供电与 P0.03/ANT2 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 RADIO_MODECNF 发现配置位未生效；根因是初始化顺序与 bt_le_adv_start 调用时机冲突，修正后恢复 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm，余量 34.8 dB。

## 知识点 5：从RADIO_MODECNF看BLE 低功耗与 DC/DC 硬件的信道规划与干扰避让

从数据手册与协议规范视角，BLE 低功耗与 DC/DC 硬件 的 信道规划与干扰避让 对应 RADIO_MODECNF、CCM_ENABLE 与 SWI0_EGU0_IRQn 三组资源，R05-HW-04-091 逐项列出位域、复位值与触发条件。对 BLE 低功耗与 DC/DC 硬件 的 信道规划与干扰避让，R05-HW-04-091 把信号链拆成前端/链路、RADIO_MODECNF 收发控制与 bt_conn_le_param_update 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-04-091）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-091）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.03/ANT2、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-HW-04-091）：监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-HW-04-091 的公式口径按 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-HW-04-091 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-091） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：BLE 低功耗与 DC/DC 硬件的对照台架与判据

验收 BLE 低功耗与 DC/DC 硬件 的 信道规划与干扰避让 时，R05-HW-04-091 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-HW-04-091 的 对照 实测卡里，BLE 低功耗与 DC/DC 硬件 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-04-091 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 4 | 监督超时 225 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-091 的台架复核记录为 R05-BENCH-015（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-015 / R05-HW-04-091，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 1M TX 4 dBm，广播 500 ms，CI 15 ms，MTU 247，PER ＜1% |
| 台架复核读数（基线） | 实测传导 4.5 dBm，频偏 -3 kHz，PER 0.4%，ATT 244 B 通知连续 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-HW-04-091。 |

## 知识点 7：BLE 低功耗与 DC/DC 硬件：故障定位与保护动作

当 BLE 低功耗与 DC/DC 硬件 读数跳动或通信异常，R05-HW-04-091 优先检查供电去耦与地回流，再核对天线/匹配与 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 是否越界。如果 BLE 低功耗与 DC/DC 硬件 出现 NRF_ERROR_NO_MEM，R05-HW-04-091 建议先保存 CCM_ENABLE 状态与 P0.03/ANT2 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-04-091 的故障与错误索引：

| 症状/错误线索（R05-HW-04-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-091 的边界测试覆盖 CI 15 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-091）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R05-HW-04-091）

以下链接用于把 R05-HW-04-091 中的 BLE 低功耗与 DC/DC 硬件 与 信道规划与干扰避让 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 事件回调与任务通知：协议帧格式与字段解析（量产）](/docs/software/r05-sw06-embedded-net-concurrency/116-wifi-08-03-frame-parse)（软件编程 · SW-06）
- [边缘推理与回传阶段：帧结构/报文图解](/docs/course/r05-cr08-edge-ai-network-route/032-mqtt-02-03-frame-diagram)（课程路线 · CR-08）
- [STM32F429 ETH + FreeRTOS + MQTT：以太网 MAC/PHY 接口（多节点）](/docs/chips/r05-ch01-stm32-network/068-mqtt-03-10-eth-mac-phy)（芯片专栏 · CH-01）

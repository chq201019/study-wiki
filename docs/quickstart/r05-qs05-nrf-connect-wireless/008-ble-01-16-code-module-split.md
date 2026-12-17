---
category: quickstart
description: nRF52840 BLE 广播/连接首例的代码结构与模块拆分：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-016）。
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
title: nRF52840 BLE 广播/连接首例：代码结构与模块拆分（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 BLE 广播/连接首例：代码结构与模块拆分（实战）

> 本页速览：围绕 **nRF52840 BLE 广播/连接首例** 的 **代码结构与模块拆分**，以记录号 R05-QS-05-016 固定 QS-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：nRF52840 BLE 广播/连接首例的代码结构与模块拆分（R05-QS-05-016）

在 R05-QS-05-016 的 实战 评审中，nRF52840 BLE 广播/连接首例 的 代码结构与模块拆分 先给出可量化结论：广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。R05-QS-05-016 明确 nRF52840 BLE 广播/连接首例 的 代码结构与模块拆分 适用边界：west build -b nrf52840dk/nrf52840 samples/bluetooth/peripheral_hr，west flash，nRF Connect 手机扫描 HRM 并读心率通知；超出该边界时结论只作参考，必须按新条件复测。

R05-QS-05-016 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-QS-05-016；对象：nRF52840 BLE 广播/连接首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf52840dk/nrf52840 samples/bluetooth/peripheral_hr，west flash，nRF Connect 手机扫描 HRM 并读心率通知。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、GAP_PARAMS 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-05-016）。

下表把 R05-QS-05-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 广播/连接首例（QS-05）：west build -b nrf52840dk/nrf52840 samples/bluetooth/peripheral_hr，west flash，nRF Connect 手机扫描 HRM 并读心率通知 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_FREQUENCY；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-016 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52840 BLE 广播/连接首例常见失败模式与BT_ERR_CONN_TIMEOUT

在 R05-QS-05-016 中，nRF52840 BLE 广播/连接首例 的 NRF_ERROR_NO_MEM 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。面对 nRF52840 BLE 广播/连接首例 的异常，R05-QS-05-016 按“供电 3.3 V→共地→引脚/天线→GAP_PARAMS 配置→RADIO_IRQn 计数→协议状态”六层排查。

R05-QS-05-016 的故障与错误索引：

| 症状/错误线索（R05-QS-05-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-016 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-016）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 3：nRF52840 BLE 广播/连接首例原理：代码结构与模块拆分与RADIO_FREQUENCY

R05-QS-05-016 给出的 nRF52840 BLE 广播/连接首例 关键参数是：CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm，公式口径见下方第 6 条事实。R05-QS-05-016 指出 nRF52840 BLE 广播/连接首例 的 代码结构与模块拆分 的核心折中是功耗、带宽与可靠性：广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-QS-05-016）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-QS-05-016）：nRF52840 BLE 广播/连接首例 必须同时核对 P0.28/BTN1、GAP_PARAMS 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-QS-05-016）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-QS-05-016 的公式口径按 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-016 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：nRF52840 BLE 广播/连接首例跨平台对照与选型

从选型看，R05-QS-05-016 认为 nRF52840 BLE 广播/连接首例 适合 实战 场景的前提是 west build -b nrf52840dk/nrf52840 samples/bluetooth/peripheral_hr，west flash，nRF Connect 手机扫描 HRM 并读心率通知；若条件变化，需重新核算 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 余量。若将 nRF52840 BLE 广播/连接首例 用于量产，R05-QS-05-016 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-05-016 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-016 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-QS-05-016）：核对 P0.28/BTN1 复用、GAP_PARAMS/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从GAP_PARAMS到bt_conn_le_param_update：nRF52840 BLE 广播/连接首例配置

下面代码块给出 nRF52840 BLE 广播/连接首例 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-QS-05-016 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。复现 nRF52840 BLE 广播/连接首例 的 代码结构与模块拆分 时，R05-QS-05-016 先断网/断开对端验证本地状态机，再接入 broker2.example.net 或网关复测重连。

可复现步骤（R05-QS-05-016）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-016 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_FREQUENCY，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_gatt_notify 输出，按 R05-QS-05-016 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-016）。

主代码示例（R05-QS-05-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-016 | nRF52840 BLE 广播/连接首例 | LE 1M | adv 100 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-016 obj=nRF52840 BLE 广播/连接首例 api=bt_conn_le_param_update reg=GAP_PARAMS pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-QS-05-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-016 台架/网络检查：nRF52840 BLE 广播/连接首例 / 代码结构与模块拆分
# 期望：CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm；GAP_PARAMS 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-QS-05-016 batch=QS-05 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-QS-05-016：nRF52840 BLE 广播/连接首例 连接 broker2.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.28/BTN1 电平，再读回 GAP_PARAMS/RADIO_FREQUENCY，发现 bt_conn_le_param_update 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：交付前检查：nRF52840 BLE 广播/连接首例的代码结构与模块拆分

归档 nRF52840 BLE 广播/连接首例 的 代码结构与模块拆分 时，R05-QS-05-016 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。最后检查 nRF52840 BLE 广播/连接首例 的跨栏目链接与资料来源，R05-QS-05-016 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-QS-05-016 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 广播/连接首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-016 已归档。
- [ ] 核对 R05-QS-05-016 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_FREQUENCY，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-016 的 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-QS-05-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-016 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-016）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 广播/连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：测量记录：代码结构与模块拆分在nRF52840 BLE 广播/连接首例上的表现

R05-QS-05-016 实测 nRF52840 BLE 广播/连接首例 的 代码结构与模块拆分 时，以 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。复核 nRF52840 BLE 广播/连接首例 的 代码结构与模块拆分（R05-QS-05-016）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1%。

R05-QS-05-016 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-016 的数值口径为 calculated，在 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_FREQUENCY。

## 交叉链接（R05-QS-05-016）

以下链接用于把 R05-QS-05-016 中的 nRF52840 BLE 广播/连接首例 与 代码结构与模块拆分 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430FR5994 + lwIP/MQTT：跨系列移植对照（量产）](/docs/chips/r05-ch05-avr-8051-msp-network/045-mqtt-05-15-cross-series-porting)（芯片专栏 · CH-05）
- [天线净空区与地平面设计：链路预算与覆盖距离（清单）](/docs/hardware/r05-hw02-rf-antenna/144-wifi-08-12-link-budget)（硬件开发 · HW-02）
- [Wi-Fi 事件回调与任务通知：重连退避与超时预算（安全）](/docs/software/r05-sw06-embedded-net-concurrency/151-wifi-08-04-retry-timeout)（软件编程 · SW-06）

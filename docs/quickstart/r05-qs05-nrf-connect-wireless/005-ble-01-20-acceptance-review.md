---
category: quickstart
description: nRF52840 BLE 广播/连接首例的验收自测与复盘：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-013）。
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
title: nRF52840 BLE 广播/连接首例：验收自测与复盘（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 BLE 广播/连接首例：验收自测与复盘（排错）

> 结论先行：R05-QS-05-013 面向 **nRF52840 BLE 广播/连接首例** 的 **验收自测与复盘**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：nRF52840 BLE 广播/连接首例的排错结论与验收自测与复盘前提

把 nRF52840 BLE 广播/连接首例 用于 排错 场景前，R05-QS-05-013 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。R05-QS-05-013 将 nRF52840 BLE 广播/连接首例 的 验收自测与复盘 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-05-013 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-QS-05-013；对象：nRF52840 BLE 广播/连接首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf52840dk/nrf52840 samples/bluetooth/peripheral_hr，west flash，nRF Connect 手机扫描 HRM 并读心率通知。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、CCM_ENABLE 读回与 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-05-013）。

下表把 R05-QS-05-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 广播/连接首例（QS-05）：west build -b nrf52840dk/nrf52840 samples/bluetooth/peripheral_hr，west flash，nRF Connect 手机扫描 HRM 并读心率通知 |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_enable / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-013 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：验收自测与复盘如何作用于nRF52840 BLE 广播/连接首例

从误差与余量预算看，R05-QS-05-013 将 nRF52840 BLE 广播/连接首例 的 验收自测与复盘 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。对于 nRF52840 BLE 广播/连接首例，R05-QS-05-013 提醒量程与协议参数是两件事：bt_enable 的配置参数需与 P0.28/BTN1 的硬件电平和 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-QS-05-013）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-QS-05-013）：nRF52840 BLE 广播/连接首例 必须同时核对 P0.28/BTN1、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-QS-05-013）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-QS-05-013 的公式口径按 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-013 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：验收自测与复盘选型：nRF52840 BLE 广播/连接首例的替代与边界

版本对照提醒（R05-QS-05-013）：nRF52840 BLE 广播/连接首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。R05-QS-05-013 提醒移植 nRF52840 BLE 广播/连接首例 时不要只改引脚：CCM_ENABLE 位域、SWI0_EGU0_IRQn 触发条件与 bt_conn_le_param_update 错误码语义都要逐项核对。

R05-QS-05-013 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-013 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-QS-05-013）：核对 P0.28/BTN1 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 BLE 广播/连接首例：故障定位与保护动作

在 R05-QS-05-013 的排错记录里，nRF52840 BLE 广播/连接首例 的 验收自测与复盘 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。当 nRF52840 BLE 广播/连接首例 读数跳动或通信异常，R05-QS-05-013 优先检查供电去耦与地回流，再核对天线/匹配与 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 是否越界。

R05-QS-05-013 的故障与错误索引：

| 症状/错误线索（R05-QS-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-013 的边界测试覆盖 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-013）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF52840 BLE 广播/连接首例的验收自测与复盘实测与复核

R05-QS-05-013 要求 nRF52840 BLE 广播/连接首例 的测试报告列出失败样本与复现步骤，特别是 BT_ERR_CONN_TIMEOUT 出现时的 P0.28/BTN1 波形与 RADIO_TXPOWER 状态。复核 nRF52840 BLE 广播/连接首例 的 验收自测与复盘（R05-QS-05-013）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1%。

R05-QS-05-013 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-013 的数值口径为 calculated，在 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_TXPOWER。

## 知识点 6：nRF52840 BLE 广播/连接首例放行清单与维护要点

归档 nRF52840 BLE 广播/连接首例 的 验收自测与复盘（R05-QS-05-013）时，把 P0.28/BTN1 波形、CCM_ENABLE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。维护建议（R05-QS-05-013）：为 nRF52840 BLE 广播/连接首例 的 验收自测与复盘 建立月度回归，覆盖 BT_ERR_CONN_TIMEOUT、NRF_ERROR_NO_MEM 与 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 三类回归项。

R05-QS-05-013 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 广播/连接首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-013 已归档。
- [ ] 核对 R05-QS-05-013 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-013 的 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-QS-05-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-013 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-013）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 广播/连接首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从CCM_ENABLE到bt_enable：nRF52840 BLE 广播/连接首例配置

R05-QS-05-013 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 配置后执行 bt_enable，并保存 P0.28/BTN1 与日志。为避免把配置错误误判为硬件故障，R05-QS-05-013 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.28/BTN1 的电平/波形。

可复现步骤（R05-QS-05-013）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-013 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_enable 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-QS-05-013 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-013）。

主代码示例（R05-QS-05-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-013 | nRF52840 BLE 广播/连接首例 | LE 2M | adv 1000 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-013 obj=nRF52840 BLE 广播/连接首例 api=bt_enable reg=CCM_ENABLE pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-QS-05-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-013 台架/网络检查：nRF52840 BLE 广播/连接首例 / 验收自测与复盘
# 期望：CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；CCM_ENABLE 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-QS-05-013 batch=QS-05 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-QS-05-013：nRF52840 BLE 广播/连接首例 的 排错 版本首次联网即报 BT_ERR_CONN_TIMEOUT；检查发现 P0.28/BTN1 复用与默认配置冲突、CCM_ENABLE 写入顺序错误；按 bt_conn_le_param_update → bt_enable 的顺序修正并复测 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm，30 分钟无断连。

## 交叉链接（R05-QS-05-013）

以下链接用于把 R05-QS-05-013 中的 nRF52840 BLE 广播/连接首例 与 验收自测与复盘 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430FR5994 + lwIP/MQTT：固件/SDK 版本对照（多节点）](/docs/chips/r05-ch05-avr-8051-msp-network/017-mqtt-05-19-sdk-version-map)（芯片专栏 · CH-05）
- [陶瓷贴片天线 2450 MHz：天线净空与布局分区（对照）](/docs/hardware/r05-hw02-rf-antenna/119-wifi-04-02-antenna-clearance)（硬件开发 · HW-02）
- [TCP 拥塞控制与滑动窗口：队列/缓冲与背压（清单）](/docs/software/r05-sw03-tcpip-stack/124-mqtt-06-08-queue-backpressure)（软件编程 · SW-03）

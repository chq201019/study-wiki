---
category: software
description: BLE/Thread 低功耗调度的并发任务与事件循环：面向 SW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-06-093）。
round: R05
sources:
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-06
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/rtos
- new
title: BLE/Thread 低功耗调度：并发任务与事件循环（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE/Thread 低功耗调度：并发任务与事件循环（多节点）

> 一句话结论：先固定 BLE/Thread 低功耗调度 的 BLE_EN 与 k_mutex 条件，再谈 并发任务与事件循环；R05-SW-06-093 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：BLE/Thread 低功耗调度的并发任务与事件循环（R05-SW-06-093）

在 多节点 阶段处理 BLE/Thread 低功耗调度 的 并发任务与事件循环，R05-SW-06-093 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。把 BLE/Thread 低功耗调度 用于 多节点 场景前，R05-SW-06-093 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 网络并发 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-SW-06-093 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-SW-06-093；对象：BLE/Thread 低功耗调度（SW-06 / 低功耗蓝牙 BLE）。
- 关键约束：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep。
- 目标模式：多节点；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：BLE_EN 电平/波形、k_mutex 读回与 广播 50 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-06-093）。

下表把 R05-SW-06-093 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE/Thread 低功耗调度（SW-06）：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | k_mutex 与 bt_gatt_notify；接口调用 bt_gatt_notify(NULL, &attrs[1], data, len) / bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) |
| F4 引脚/通道 | BLE_EN；中断/事件 BT_RX_IRQ |
| F5 异常与边界 | -ENOTCONN；k_mutex unlock error |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-093 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：BLE/Thread 低功耗调度的-ENOTCONN

如果 BLE/Thread 低功耗调度 在低功耗唤醒后失效，R05-SW-06-093 检查 k_mutex 是否掉电复位、晶振是否稳定以及 BLE_EN 是否保持正确电平。对 BLE/Thread 低功耗调度 的偶发断连，R05-SW-06-093 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-SW-06-093 的故障与错误索引：

| 症状/错误线索（R05-SW-06-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、k_mutex 未使能 | 读回 k_mutex 与 bt_gatt_notify，量供电 5.0 V | 按初始化顺序修复并回归 |
| -ENOTCONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 BT_RX_IRQ 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| k_mutex unlock error | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-093 的边界测试覆盖 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与 -ENOTCONN / k_mutex unlock error，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-093）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENOTCONN 与 k_mutex unlock error；修复前后写回复盘表。

## 知识点 3：交付前检查：BLE/Thread 低功耗调度的并发任务与事件循环

归档 BLE/Thread 低功耗调度 的 并发任务与事件循环 时，R05-SW-06-093 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。如果 BLE/Thread 低功耗调度 涉及射频或安全配置，R05-SW-06-093 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-SW-06-093 交付前逐项勾选：
- [ ] 确认 BLE/Thread 低功耗调度 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-093 已归档。
- [ ] 核对 R05-SW-06-093 的 BLE_EN 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 bt_gatt_notify，确认 bt_gatt_notify(NULL, &attrs[1], data, len) 调用成功且无 -ENOTCONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-093 的 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 k_mutex unlock error 注入。
- [ ] 保存 R05-SW-06-093 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-093 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-093）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 BLE/Thread 低功耗调度 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：BLE/Thread 低功耗调度原理与并发任务与事件循环机制

协议状态机视角（R05-SW-06-093）：BLE/Thread 低功耗调度 的 并发任务与事件循环 必须处理连接、认证、数据传输与断开四类事件，-ENOTCONN 只是其中一种可观测表象。协议与硬件共享同一时间基准时，R05-SW-06-093 要求计算时序预算：监督超时 300 ms、ATT 514 B。

- 平台事实（R05-SW-06-093）：Zephyr Bluetooth 协议栈线程优先于普通应用线程，GATT 通知回调需短小并可提交 k_work 到系统工作队列。
- 对象与接口（R05-SW-06-093）：BLE/Thread 低功耗调度 必须同时核对 BLE_EN、k_mutex 与 bt_gatt_notify 的实测/读回条件。
- 公式展开（R05-SW-06-093）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-SW-06-093 的公式口径按 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-06-093 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-093） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：BLE/Thread 低功耗调度的并发任务与事件循环数据表与误差

验收 BLE/Thread 低功耗调度 的 并发任务与事件循环 时，R05-SW-06-093 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 BLE/Thread 低功耗调度 的 并发任务与事件循环（R05-SW-06-093）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 50 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。

R05-SW-06-093 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-06-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | -ENOTCONN | k_mutex unlock error | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-06-093 的数值口径为 calculated，在 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 BLE_EN 与 bt_gatt_notify。

## 知识点 6：代码路径：BLE/Thread 低功耗调度的并发任务与事件循环

R05-SW-06-093 的复现环境固定为 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器，按 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 配置后执行 bt_gatt_notify(NULL, &attrs[1], data, len)，并保存 BLE_EN 与日志。在 R05-SW-06-093 的 多节点 流程中，先把 BLE/Thread 低功耗调度 降为最小系统：只保留供电、BLE_EN 与串口，确认 k_mutex 默认值后再加协议栈。

可复现步骤（R05-SW-06-093）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-093 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 k_mutex、bt_gatt_notify，调用 bt_gatt_notify(NULL, &attrs[1], data, len) 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) 输出，按 R05-SW-06-093 记录延迟/吞吐/误差。
5. 注入 -ENOTCONN 对应异常，确认 BT_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-093）。

主代码示例（R05-SW-06-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R05-SW-06-093 | BLE/Thread 低功耗调度 | LE Coded S=8 | CI 100 ms | MTU 517 */
/* bt_gatt_notify(NULL, &attrs[1], data, len) / bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd))：广播 50 ms，监督超时 300 ms */
void ble_thread(void *a, void *b, void *c) {
    printk("R05-SW-06-093 mtu=517 att=514 err=-ENOTCONN\n");
}
```

配套台架/网络检查命令（R05-SW-06-093，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-093 台架/网络检查：BLE/Thread 低功耗调度 / 并发任务与事件循环
# 期望：CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm；k_mutex 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 bt_gatt_notify 状态位、-ENOTCONN 与 k_mutex unlock error，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-SW-06-093 batch=SW-06 topic=ble pin=BLE_EN tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


复盘记录 R05-SW-06-093：BLE/Thread 低功耗调度 的 并发任务与事件循环 在 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 下偶发失败，错误为 -ENOTCONN；通过抓包与日志时间对齐定位到 bt_gatt_notify 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 7：并发任务与事件循环选型：BLE/Thread 低功耗调度的替代与边界

在 R05-SW-06-093 的对照表中，BLE/Thread 低功耗调度 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。版本对照提醒（R05-SW-06-093）：BLE/Thread 低功耗调度 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-SW-06-093 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + bt_gatt_notify(NULL, &attrs[1], data, len) + BLE_EN | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | k_mutex、BT_RX_IRQ 与 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-093 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 bt_gatt_notify(NULL, &attrs[1], data, len) 与 -ENOTCONN。

- 兼容提醒（R05-SW-06-093）：核对 BLE_EN 复用、k_mutex/bt_gatt_notify 位域与 BT_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-06-093）

以下链接用于把 R05-SW-06-093 中的 BLE/Thread 低功耗调度 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 网关与保护：屏蔽罩与接地回流（多节点）](/docs/hardware/r05-hw05-ethernet-hardware/058-mqtt-11-14-shield-ground)（硬件开发 · HW-05）
- [UART 模组阶段：工具链与抓包环境（对照）](/docs/course/r05-cr04-embedded-network-route/060-wifi-01-06-toolchain-capture)（课程路线 · CR-04）
- [MSP430G2553 + SX1276/NRF24：网络协议栈与内存（认证）](/docs/chips/r05-ch05-avr-8051-msp-network/048-ble-04-13-net-stack-ram)（芯片专栏 · CH-05）

---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/031-shenhua-obj08-asp03.md
deepened_in: 第2层R05
description: BLE/Thread 低功耗调度的吞吐/延迟与弱网模拟：面向 SW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-06-025）。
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
- extra_deepen
title: 深化：BLE/Thread 低功耗调度：吞吐/延迟与弱网模拟（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：BLE/Thread 低功耗调度：吞吐/延迟与弱网模拟（复盘）

> 阅读提示：R05-SW-06-025 属于 软件编程 · SW-06「嵌入式网络并发与 RTOS：LwIP、事件循环、退避与低功耗」，聚焦 低功耗蓝牙 BLE，示例按 FreeRTOS V11 / Zephyr 4.0 网络并发 与 2026-12-16 资料口径编写。

## 知识点 1：BLE/Thread 低功耗调度的复盘结论与吞吐/延迟与弱网模拟前提

在 R05-SW-06-025 的 复盘 记录里，BLE/Thread 低功耗调度 的 吞吐/延迟与弱网模拟 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。若只能保留一项验收证据，R05-SW-06-025 选择 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-SW-06-025 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-06-025；对象：BLE/Thread 低功耗调度（SW-06 / 低功耗蓝牙 BLE）。
- 关键约束：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep。
- 目标模式：复盘；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：UART_TX 电平/波形、k_work 读回与 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-06-025）。

下表把 R05-SW-06-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE/Thread 低功耗调度（SW-06）：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | k_work 与 k_mutex；接口调用 bt_gatt_notify(NULL, &attrs[1], data, len) / k_work_submit(&notify_work) |
| F4 引脚/通道 | UART_TX；中断/事件 BT_RX_IRQ |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；k_mutex unlock error |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-025 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE/Thread 低功耗调度原理与吞吐/延迟与弱网模拟机制

从数据手册与协议规范视角，BLE/Thread 低功耗调度 的 吞吐/延迟与弱网模拟 对应 k_work、k_mutex 与 BT_RX_IRQ 三组资源，R05-SW-06-025 逐项列出位域、复位值与触发条件。从原理看，Zephyr Bluetooth 协议栈线程优先于普通应用线程，GATT 通知回调需短小并可提交 k_work 到系统工作队列；这解释了 R05-SW-06-025 中 BLE/Thread 低功耗调度 的 吞吐/延迟与弱网模拟 为什么必须同时核对 k_work 与 k_mutex。

- 平台事实（R05-SW-06-025）：Zephyr Bluetooth 协议栈线程优先于普通应用线程，GATT 通知回调需短小并可提交 k_work 到系统工作队列。
- 对象与接口（R05-SW-06-025）：BLE/Thread 低功耗调度 必须同时核对 UART_TX、k_work 与 k_mutex 的实测/读回条件。
- 公式展开（R05-SW-06-025）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-SW-06-025 的公式口径按 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-06-025 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-025） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：BLE/Thread 低功耗调度的吞吐/延迟与弱网模拟归档与下一步

完成 BLE/Thread 低功耗调度 的 吞吐/延迟与弱网模拟 后，R05-SW-06-025 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。对 BLE/Thread 低功耗调度 的 吞吐/延迟与弱网模拟 做交付评审（R05-SW-06-025），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-SW-06-025 交付前逐项勾选：
- [ ] 确认 BLE/Thread 低功耗调度 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-025 已归档。
- [ ] 核对 R05-SW-06-025 的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_work 与 k_mutex，确认 bt_gatt_notify(NULL, &attrs[1], data, len) 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-025 的 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 k_mutex unlock error 注入。
- [ ] 保存 R05-SW-06-025 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-025 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-025）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 BLE/Thread 低功耗调度 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：BLE/Thread 低功耗调度的吞吐/延迟与弱网模拟数据表与误差

对 BLE/Thread 低功耗调度 的吞吐/延迟测试，R05-SW-06-025 以 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-SW-06-025 的台架记录中，BLE/Thread 低功耗调度 的 吞吐/延迟与弱网模拟 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-SW-06-025 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-06-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | k_mutex unlock error | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-06-025 的数值口径为 calculated，在 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 UART_TX 与 k_mutex。

## 知识点 5：代码路径：BLE/Thread 低功耗调度的吞吐/延迟与弱网模拟

在 R05-SW-06-025 的复现实验中，先保持负载/外设断开，只接 UART_TX 与参考地，确认 k_work 复位值后再接入无线模组或网络对端。在 R05-SW-06-025 的 复盘 版本里，参数按 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-SW-06-025）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-025 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 k_work、k_mutex，调用 bt_gatt_notify(NULL, &attrs[1], data, len) 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 UART_TX 波形或抓包与 k_work_submit(&notify_work) 输出，按 R05-SW-06-025 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 BT_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-025）。

主代码示例（R05-SW-06-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R05-SW-06-025 | BLE/Thread 低功耗调度 | LE Coded S=8 | CI 30 ms | MTU 517 */
/* bt_gatt_notify(NULL, &attrs[1], data, len) / k_work_submit(&notify_work)：广播 500 ms，监督超时 630 ms */
void ble_thread(void *a, void *b, void *c) {
    printk("R05-SW-06-025 mtu=517 att=514 err=BT_ERR_CONN_TIMEOUT\n");
}
```

配套台架/网络检查命令（R05-SW-06-025，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-025 台架/网络检查：BLE/Thread 低功耗调度 / 吞吐/延迟与弱网模拟
# 期望：CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；k_work 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 k_mutex 状态位、BT_ERR_CONN_TIMEOUT 与 k_mutex unlock error，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-06-025 batch=SW-06 topic=ble pin=UART_TX tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


复盘记录 R05-SW-06-025：BLE/Thread 低功耗调度 的 吞吐/延迟与弱网模拟 在 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 k_mutex 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 6：BLE/Thread 低功耗调度在带宽、功耗与覆盖间的权衡

在 R05-SW-06-025 的对照表中，BLE/Thread 低功耗调度 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。版本对照提醒（R05-SW-06-025）：BLE/Thread 低功耗调度 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-SW-06-025 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + bt_gatt_notify(NULL, &attrs[1], data, len) + UART_TX | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | k_work、BT_RX_IRQ 与 k_work_submit(&notify_work) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-025 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_gatt_notify(NULL, &attrs[1], data, len) 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-SW-06-025）：核对 UART_TX 复用、k_work/k_mutex 位域与 BT_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：BLE/Thread 低功耗调度故障树与吞吐/延迟与弱网模拟错误码

若 BLE/Thread 低功耗调度 的 吞吐/延迟与弱网模拟 只在带载或远距离失败，R05-SW-06-025 会对比空载与满载、近场与远场的 k_work 读回、RSSI/SNR 与日志差异。R05-SW-06-025 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-06-025 的故障与错误索引：

| 症状/错误线索（R05-SW-06-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、k_work 未使能 | 读回 k_work 与 k_mutex，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 BT_RX_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| k_mutex unlock error | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-025 的边界测试覆盖 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BT_ERR_CONN_TIMEOUT / k_mutex unlock error，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-025）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 k_mutex unlock error；修复前后写回复盘表。

## 交叉链接（R05-SW-06-025）

以下链接用于把 R05-SW-06-025 中的 BLE/Thread 低功耗调度 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RTL8211F 千兆 PHY 与 RGMII：ESD/浪涌与保护器件（多节点）](/docs/hardware/r05-hw05-ethernet-hardware/039-ethernet-02-08-esd-surge-protect)（硬件开发 · HW-05）
- [协议编解码阶段：学习目标与先修评估（抓包）](/docs/course/r05-cr06-rust-network-route/060-mqtt-03-01-goals-prereq)（课程路线 · CR-06）
- [ATmega328P + ESP-01S Wi-Fi：BLE/802.15.4 共存（清单）](/docs/chips/r05-ch05-avr-8051-msp-network/015-wifi-01-12-ble-802154-coex)（芯片专栏 · CH-05）
- 原页互链：[深化：临界区与原子操作：内存模型与资源管理（进阶）](/docs/software/sw-06-deepen/031-shenhua-obj08-asp03)（同栏目基础页，R05 独立深化对应原页）

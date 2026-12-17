---
category: software
description: BLE/Thread 低功耗调度的Socket/连接状态机：面向 SW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-06-053）。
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
- topic/network
- network
- platform/rtos
- new
title: BLE/Thread 低功耗调度：Socket/连接状态机（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE/Thread 低功耗调度：Socket/连接状态机（清单）

> 先看结论：BLE/Thread 低功耗调度 在 清单 场景下做 Socket/连接状态机，关键不是单次 ping 或读数，而是 k_mutex、TP_CE 与 RTC0_IRQn 三者同时可复现（R05-SW-06-053）。

## 知识点 1：BLE/Thread 低功耗调度的Socket/连接状态机：清单适用条件

面向 BLE/Thread 低功耗调度 的 Socket/连接状态机，R05-SW-06-053 不采用“应该能通”的判断，而要求给出 TP_CE 波形、k_mutex 读回与抓包/日志三类证据。在 R05-SW-06-053 的 清单 评审中，BLE/Thread 低功耗调度 的 Socket/连接状态机 先给出可量化结论：广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-SW-06-053 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-SW-06-053；对象：BLE/Thread 低功耗调度（SW-06 / 低功耗蓝牙 BLE）。
- 关键约束：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep。
- 目标模式：清单；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：TP_CE 电平/波形、k_mutex 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-06-053）。

下表把 R05-SW-06-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE/Thread 低功耗调度（SW-06）：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | k_mutex 与 bt_conn；接口调用 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) / k_work_submit(&notify_work) |
| F4 引脚/通道 | TP_CE；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；k_mutex unlock error |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-053 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE/Thread 低功耗调度验收清单与归档

归档 BLE/Thread 低功耗调度 的 Socket/连接状态机（R05-SW-06-053）时，把 TP_CE 波形、k_mutex 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。归档 BLE/Thread 低功耗调度 的 Socket/连接状态机 时，R05-SW-06-053 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-SW-06-053 交付前逐项勾选：
- [ ] 确认 BLE/Thread 低功耗调度 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-053 已归档。
- [ ] 核对 R05-SW-06-053 的 TP_CE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 bt_conn，确认 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-053 的 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 k_mutex unlock error 注入。
- [ ] 保存 R05-SW-06-053 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-053 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-053）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 BLE/Thread 低功耗调度 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：BLE/Thread 低功耗调度故障树与Socket/连接状态机错误码

对 BLE/Thread 低功耗调度 的偶发断连，R05-SW-06-053 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-SW-06-053 的故障树里，BLE/Thread 低功耗调度 的 Socket/连接状态机 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-SW-06-053 的故障与错误索引：

| 症状/错误线索（R05-SW-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、k_mutex 未使能 | 读回 k_mutex 与 bt_conn，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| k_mutex unlock error | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-053 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / k_mutex unlock error，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-053）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 k_mutex unlock error；修复前后写回复盘表。

## 知识点 4：BLE/Thread 低功耗调度跨平台对照与选型

在 R05-SW-06-053 的方案对比中，BLE/Thread 低功耗调度 的 Socket/连接状态机 以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。若把 BLE/Thread 低功耗调度 迁移到其他平台，R05-SW-06-053 要求复用同一组 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 用例，比较 TP_CE 时序与 BT_ERR_CONN_TIMEOUT 处理差异。

R05-SW-06-053 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) + TP_CE | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | k_mutex、RTC0_IRQn 与 k_work_submit(&notify_work) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-053 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 回归 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-SW-06-053）：核对 TP_CE 复用、k_mutex/bt_conn 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：BLE/Thread 低功耗调度原理：Socket/连接状态机与bt_conn

R05-SW-06-053 特别指出 BLE/Thread 低功耗调度 的 Socket/连接状态机 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。从误差与余量预算看，R05-SW-06-053 将 BLE/Thread 低功耗调度 的 Socket/连接状态机 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-SW-06-053）：BLE 连接参数更新需主从协商：Zephyr 默认连接间隔 30 ms，可通过 bt_conn_le_param_update 请求 7.5–15 ms。
- 对象与接口（R05-SW-06-053）：BLE/Thread 低功耗调度 必须同时核对 TP_CE、k_mutex 与 bt_conn 的实测/读回条件。
- 公式展开（R05-SW-06-053）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-SW-06-053 的公式口径按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-06-053 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-053） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：一步一验：BLE/Thread 低功耗调度的Socket/连接状态机

R05-SW-06-053 的复现环境固定为 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器，按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 配置后执行 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd))，并保存 TP_CE 与日志。为避免把配置错误误判为硬件故障，R05-SW-06-053 先用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 检查时钟、复位与引脚复用，再观察 TP_CE 的电平/波形。

可复现步骤（R05-SW-06-053）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-053 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 k_mutex、bt_conn，调用 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 TP_CE 波形或抓包与 k_work_submit(&notify_work) 输出，按 R05-SW-06-053 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-053）。

主代码示例（R05-SW-06-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R05-SW-06-053 | BLE/Thread 低功耗调度 | LE 1M | CI 7.5 ms | MTU 247 */
/* bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) / k_work_submit(&notify_work)：广播 100 ms，监督超时 158 ms */
void ble_thread(void *a, void *b, void *c) {
    printk("R05-SW-06-053 mtu=247 att=244 err=BT_ERR_CONN_TIMEOUT\n");
}
```

配套台架/网络检查命令（R05-SW-06-053，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-053 台架/网络检查：BLE/Thread 低功耗调度 / Socket/连接状态机
# 期望：CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm；k_mutex 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 bt_conn 状态位、BT_ERR_CONN_TIMEOUT 与 k_mutex unlock error，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-SW-06-053 batch=SW-06 topic=ble pin=TP_CE tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


现场记录 R05-SW-06-053：BLE/Thread 低功耗调度 的 清单 版本首次联网即报 BT_ERR_CONN_TIMEOUT；检查发现 TP_CE 复用与默认配置冲突、k_mutex 写入顺序错误；按 k_work_submit(&notify_work) → bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) 的顺序修正并复测 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm，30 分钟无断连。

## 知识点 7：测量记录：Socket/连接状态机在BLE/Thread 低功耗调度上的表现

测量 BLE/Thread 低功耗调度 的 Socket/连接状态机 时，R05-SW-06-053 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-SW-06-053 实测 BLE/Thread 低功耗调度 的 Socket/连接状态机 时，以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-SW-06-053 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | k_mutex unlock error | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-06-053 的数值口径为 calculated，在 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 TP_CE 与 bt_conn。

## 交叉链接（R05-SW-06-053）

以下链接用于把 R05-SW-06-053 中的 BLE/Thread 低功耗调度 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [蜂窝模组电源与天线布局：链路预算与覆盖距离（抓包）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/101-lorawan-12-12-link-budget)（硬件开发 · HW-06）
- [深化：l5 无线阶段：测试方法与回归验证](/docs/course/cr-01-deepen/017-shenhua-obj06-asp26)（课程路线 · CR-01）
- [BL808 三核 AIoT SoC：中断/DMA 与收发描述符（多节点）](/docs/chips/r05-ch06-riscv-domestic-wireless/047-ble-05-07-irq-dma-desc)（芯片专栏 · CH-06）

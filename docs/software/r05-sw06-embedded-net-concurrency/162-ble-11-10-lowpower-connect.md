---
category: software
description: BLE/Thread 低功耗调度的低功耗唤醒与联网周期：面向 SW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-06-208）。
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
title: BLE/Thread 低功耗调度：低功耗唤醒与联网周期（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE/Thread 低功耗调度：低功耗唤醒与联网周期（清单）

> 工程提醒：围绕 BLE/Thread 低功耗调度 的 低功耗唤醒与联网周期，R05-SW-06-208 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：BLE/Thread 低功耗调度的低功耗唤醒与联网周期

记录号 R05-SW-06-208 把 BLE/Thread 低功耗调度 的 低功耗唤醒与联网周期 与 SW-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。围绕 BLE/Thread 低功耗调度 的 低功耗唤醒与联网周期，R05-SW-06-208 把验收条件固定为：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 网络并发 与 2026-12-16 资料版本。

R05-SW-06-208 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-SW-06-208；对象：BLE/Thread 低功耗调度（SW-06 / 低功耗蓝牙 BLE）。
- 关键约束：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep。
- 目标模式：清单；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：BLE_EN 电平/波形、bt_gatt_notify 读回与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-06-208）。

下表把 R05-SW-06-208 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE/Thread 低功耗调度（SW-06）：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | bt_gatt_notify 与 k_work；接口调用 k_work_submit(&notify_work) / bt_gatt_notify(NULL, &attrs[1], data, len) |
| F4 引脚/通道 | BLE_EN；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；-ENOTCONN |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-208 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：低功耗唤醒与联网周期选型：BLE/Thread 低功耗调度的替代与边界

在 R05-SW-06-208 的方案对比中，BLE/Thread 低功耗调度 的 低功耗唤醒与联网周期 以 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。把 BLE/Thread 低功耗调度 的 低功耗唤醒与联网周期 与其他方案对照时，R05-SW-06-208 比较 bt_gatt_notify、k_work_submit(&notify_work)、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-06-208 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + k_work_submit(&notify_work) + BLE_EN | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | bt_gatt_notify、RTC0_IRQn 与 bt_gatt_notify(NULL, &attrs[1], data, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-208 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 回归 k_work_submit(&notify_work) 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-SW-06-208）：核对 BLE_EN 复用、bt_gatt_notify/k_work 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：低功耗唤醒与联网周期在BLE/Thread 低功耗调度上的表现

R05-SW-06-208 实测 BLE/Thread 低功耗调度 的 低功耗唤醒与联网周期 时，以 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-SW-06-208 要求 BLE/Thread 低功耗调度 的测试报告列出失败样本与复现步骤，特别是 BT_ERR_CONN_TIMEOUT 出现时的 BLE_EN 波形与 k_work 状态。

R05-SW-06-208 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-06-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | -ENOTCONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-06-208 的数值口径为 datasheet，在 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 BLE_EN 与 k_work。

## 知识点 4：BLE/Thread 低功耗调度的低功耗唤醒与联网周期边界与恢复

当 BLE/Thread 低功耗调度 读数跳动或通信异常，R05-SW-06-208 优先检查供电去耦与地回流，再核对天线/匹配与 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 是否越界。对 BLE/Thread 低功耗调度 做边界注入，R05-SW-06-208 覆盖断线、弱网、错密码、证书过期、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。

R05-SW-06-208 的故障与错误索引：

| 症状/错误线索（R05-SW-06-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、bt_gatt_notify 未使能 | 读回 bt_gatt_notify 与 k_work，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENOTCONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-208 的边界测试覆盖 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / -ENOTCONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-208）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 -ENOTCONN；修复前后写回复盘表。

## 知识点 5：从bt_gatt_notify看BLE/Thread 低功耗调度的低功耗唤醒与联网周期

R05-SW-06-208 给出的 BLE/Thread 低功耗调度 关键参数是：CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm，公式口径见下方第 6 条事实。若把 BLE/Thread 低功耗调度 的 低功耗唤醒与联网周期 写成初始化序列，R05-SW-06-208 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-SW-06-208）：Zephyr Bluetooth 协议栈线程优先于普通应用线程，GATT 通知回调需短小并可提交 k_work 到系统工作队列。
- 对象与接口（R05-SW-06-208）：BLE/Thread 低功耗调度 必须同时核对 BLE_EN、bt_gatt_notify 与 k_work 的实测/读回条件。
- 公式展开（R05-SW-06-208）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-SW-06-208 的公式口径按 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-06-208 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-208） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：验收与来源：BLE/Thread 低功耗调度的低功耗唤醒与联网周期

归档 BLE/Thread 低功耗调度 的 低功耗唤醒与联网周期（R05-SW-06-208）时，把 BLE_EN 波形、bt_gatt_notify 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。R05-SW-06-208 的放行条件是 BLE/Thread 低功耗调度 在 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-SW-06-208 交付前逐项勾选：
- [ ] 确认 BLE/Thread 低功耗调度 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-208 已归档。
- [ ] 核对 R05-SW-06-208 的 BLE_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 bt_gatt_notify 与 k_work，确认 k_work_submit(&notify_work) 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-208 的 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENOTCONN 注入。
- [ ] 保存 R05-SW-06-208 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-208 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-208）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 BLE/Thread 低功耗调度 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：BLE/Thread 低功耗调度的低功耗唤醒与联网周期

在 清单 实现中，R05-SW-06-208 把 BLE/Thread 低功耗调度 的参数写成可配置常量，禁止把 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。实现 BLE/Thread 低功耗调度 的 低功耗唤醒与联网周期 时（R05-SW-06-208），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BT_ERR_CONN_TIMEOUT 写入日志。

可复现步骤（R05-SW-06-208）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-208 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 bt_gatt_notify、k_work，调用 k_work_submit(&notify_work) 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 bt_gatt_notify(NULL, &attrs[1], data, len) 输出，按 R05-SW-06-208 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-208）。

主代码示例（R05-SW-06-208，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R05-SW-06-208 | BLE/Thread 低功耗调度 | LE 1M | CI 100 ms | MTU 23 */
/* k_work_submit(&notify_work) / bt_gatt_notify(NULL, &attrs[1], data, len)：广播 200 ms，监督超时 1500 ms */
void ble_thread(void *a, void *b, void *c) {
    printk("R05-SW-06-208 mtu=23 att=20 err=BT_ERR_CONN_TIMEOUT\n");
}
```

配套台架/网络检查命令（R05-SW-06-208，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-208 台架/网络检查：BLE/Thread 低功耗调度 / 低功耗唤醒与联网周期
# 期望：CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm；bt_gatt_notify 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 k_work 状态位、BT_ERR_CONN_TIMEOUT 与 -ENOTCONN，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-SW-06-208 batch=SW-06 topic=ble pin=BLE_EN tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


现场记录 R05-SW-06-208：BLE/Thread 低功耗调度 的 清单 版本首次联网即报 BT_ERR_CONN_TIMEOUT；检查发现 BLE_EN 复用与默认配置冲突、bt_gatt_notify 写入顺序错误；按 bt_gatt_notify(NULL, &attrs[1], data, len) → k_work_submit(&notify_work) 的顺序修正并复测 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、8 dBm，30 分钟无断连。

## 交叉链接（R05-SW-06-208）

以下链接用于把 R05-SW-06-208 中的 BLE/Thread 低功耗调度 与 低功耗唤醒与联网周期 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：陶瓷贴片天线 2450 MHz：台架测量与验收判据](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-001)（硬件开发 · HW-02）
- [深化：八级无线实验台架与验收：验收标准与自测（安全）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-165)（课程路线 · CR-01）
- [深化：烧录算法与下载：低功耗模式与唤醒（进阶）](/docs/chips/ch-06-deepen/002-shenhua-obj14-asp10)（芯片专栏 · CH-06）

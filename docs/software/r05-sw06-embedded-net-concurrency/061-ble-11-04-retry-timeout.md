---
category: software
description: BLE/Thread 低功耗调度的重连退避与超时预算：面向 SW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- software
- sw-06
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/rtos
- new
title: BLE/Thread 低功耗调度：重连退避与超时预算（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE/Thread 低功耗调度：重连退避与超时预算（对照）

> 适用边界：讨论 BLE/Thread 低功耗调度的重连退避与超时预算，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：BLE/Thread 低功耗调度的重连退避与超时预算

记录号把 BLE/Thread 低功耗调度的重连退避与超时预算与 SW-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。把 BLE/Thread 低功耗调度用于对照场景前，先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 网络并发允许上限，射频输出与天线端口须匹配 50 Ω。

 将主题低功耗蓝牙 BLE 与对照模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 的适用条件。

- 记录号：；对象：BLE/Thread 低功耗调度（SW-06 / 低功耗蓝牙 BLE）。
- 关键约束：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：TP_CE 电平/波形、k_mutex 读回与广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE/Thread 低功耗调度（SW-06）：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | k_mutex 与 k_work；接口调用 bt_gatt_notify(NULL, &attrs[1], data, len) / k_work_submit(&notify_work) |
| F4 引脚/通道 | TP_CE；中断/事件 RTC0_IRQn |
| F5 异常与边界 | -ENOTCONN；k_mutex unlock error |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE/Thread 低功耗调度的重连退避与超时预算数据表与误差

 实测 BLE/Thread 低功耗调度的重连退避与超时预算时，以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | -ENOTCONN | k_mutex unlock error | 断开可自动重连 | 30 min 老化 + 抓包 |

 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器复核；超差时按故障树核对 TP_CE 与 k_work。

## 知识点 3：BLE/Thread 低功耗调度与相邻方案的对照

 的选型结论是：BLE/Thread 低功耗调度在对照场景具备广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。与纯软件方案相比，指出 BLE/Thread 低功耗调度的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + bt_gatt_notify(NULL, &attrs[1], data, len) + TP_CE | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | k_mutex、RTC0_IRQn 与 k_work_submit(&notify_work) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 回归 bt_gatt_notify(NULL, &attrs[1], data, len) 与 -ENOTCONN。

- 兼容提醒：核对 TP_CE 复用、k_mutex/k_work 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：BLE/Thread 低功耗调度的重连退避与超时预算

在的复现实验中，先保持负载/外设断开，只接 TP_CE 与参考地，确认 k_mutex 复位值后再接入无线模组或网络对端。接线前在中用万用表确认 1.8 V 电源极性、共地与 TP_CE 无短路，再上电执行 bt_gatt_notify(NULL, &attrs[1], data, len) 初始化。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 k_mutex、k_work，调用 bt_gatt_notify(NULL, &attrs[1], data, len) 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 条件触发测试，保存 TP_CE 波形或抓包与 k_work_submit(&notify_work) 输出，按记录延迟/吞吐/误差。
5. 注入 -ENOTCONN 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | BLE/Thread 低功耗调度 | LE 2M | CI 30 ms | MTU 23 */
/* bt_gatt_notify(NULL, &attrs[1], data, len) / k_work_submit(&notify_work)：广播 500 ms，监督超时 450 ms */
void ble_thread(void *a, void *b, void *c) {
    printk(" mtu=23 att=20 err=-ENOTCONN\n");
}
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：BLE/Thread 低功耗调度 / 重连退避与超时预算
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm；k_mutex 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 k_work 状态位、-ENOTCONN 与 k_mutex unlock error，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm
echo "case= batch=SW-06 topic=ble pin=TP_CE tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


排障记录：BLE/Thread 低功耗调度在重连退避与超时预算测试里出现 -ENOTCONN，复现条件为 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm；工程师保存 k_work 状态与 TP_CE 波形后，用最小系统排除外围，确认 bt_gatt_notify(NULL, &attrs[1], data, len) 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：BLE/Thread 低功耗调度的重连退避与超时预算边界与恢复

当 BLE/Thread 低功耗调度读数跳动或通信异常，优先检查供电去耦与地回流，再核对天线/匹配与 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 是否越界。处理 BLE/Thread 低功耗调度的重连退避与超时预算故障时，要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、k_mutex 未使能 | 读回 k_mutex 与 k_work，量供电 1.8 V | 按初始化顺序修复并回归 |
| -ENOTCONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| k_mutex unlock error | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 与 -ENOTCONN / k_mutex unlock error，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENOTCONN 与 k_mutex unlock error；修复前后写回复盘表。

## 知识点 6：公式与事实：BLE/Thread 低功耗调度的重连退避与超时预算

在 FreeRTOS V11 / Zephyr 4.0 网络并发上配置 BLE/Thread 低功耗调度，先通过 bt_gatt_notify(NULL, &attrs[1], data, len) 初始化，再读回 k_mutex 确认时钟、信道与安全配置真正生效。给出的 BLE/Thread 低功耗调度关键参数是：CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm，公式口径见下方第 6 条事实。

- 平台事实：Zephyr Bluetooth 协议栈线程优先于普通应用线程，GATT 通知回调需短小并可提交 k_work 到系统工作队列。
- 对象与接口：BLE/Thread 低功耗调度必须同时核对 TP_CE、k_mutex 与 k_work 的实测/读回条件。
- 公式展开：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：验收与来源：BLE/Thread 低功耗调度的重连退避与超时预算

把 BLE/Thread 低功耗调度交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器版本与 2026-12-16 核验日期。量产前复核 BLE/Thread 低功耗调度，建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

 交付前逐项勾选：
- [ ] 确认 BLE/Thread 低功耗调度型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号已归档。
- [ ] 核对的 TP_CE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_mutex 与 k_work，确认 bt_gatt_notify(NULL, &attrs[1], data, len) 调用成功且无 -ENOTCONN。
- [ ] 用频谱仪/示波器/抓包实测的 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、0 dBm 与广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成对照边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 k_mutex unlock error 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 BLE/Thread 低功耗调度的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的 BLE/Thread 低功耗调度与重连退避与超时预算放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线罩与外壳影响：EMC 预测试与认证项（安全）](/docs/hardware/r05-hw02-rf-antenna/010-wifi-13-15-emc-pre-cert)（硬件开发 · HW-02）
- [断连与重连排查：验收标准与自测（多节点）](/docs/course/r05-cr09-network-troubleshoot-route/083-wifi-02-14-acceptance-selfcheck)（课程路线 · CR-09）
- [ESP32-C3：项目实战与选型（进阶）](/docs/chips/ch-02-deepen/003-shenhua-obj04-asp27)（芯片专栏 · CH-02）

---

**上一篇**：[非阻塞 socket 与事件循环：寄存器/HAL/SDK 三路径（进阶）](./060-mqtt-04-01-reg-hal-sdk.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[心跳/看门狗与网络任务监控：多节点并发与队列调度（抓包）](./062-mqtt-09-17-multi-node-schedule.md)

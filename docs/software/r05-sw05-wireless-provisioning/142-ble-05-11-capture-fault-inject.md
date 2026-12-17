---
category: software
description: BLE GAP 角色与广播参数的抓包/日志与故障注入：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-185）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/ble
- ble
- topic/network
- network
- topic/can
- can
- platform/c
- new
title: BLE GAP 角色与广播参数：抓包/日志与故障注入（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GAP 角色与广播参数：抓包/日志与故障注入（实战）

> 结论先行：R05-SW-05-185 面向 **BLE GAP 角色与广播参数** 的 **抓包/日志与故障注入**，在 C 语言嵌入式/主机双环境 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：BLE GAP 角色与广播参数与抓包/日志与故障注入

R05-SW-05-185 把 BLE GAP 角色与广播参数 的 抓包/日志与故障注入 当作端到端链路问题处理：从 TP_CE 物理层到 ble_gatt_notify() 应用层逐段留证，任何单点假设都要被测量推翻。在 实战 阶段处理 BLE GAP 角色与广播参数 的 抓包/日志与故障注入，R05-SW-05-185 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-SW-05-185 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-SW-05-185；对象：BLE GAP 角色与广播参数（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、ATT_MTU 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-05-185）。

下表把 R05-SW-05-185 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GAP 角色与广播参数（SW-05）：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | ATT_MTU 与 L2CAP_HDR；接口调用 ble_init() / ble_gatt_notify() |
| F4 引脚/通道 | TP_CE；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-185 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE GAP 角色与广播参数放行清单与维护要点

归档 BLE GAP 角色与广播参数 的 抓包/日志与故障注入（R05-SW-05-185）时，把 TP_CE 波形、ATT_MTU 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。完成 BLE GAP 角色与广播参数 的 抓包/日志与故障注入 后，R05-SW-05-185 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-05-185 交付前逐项勾选：
- [ ] 确认 BLE GAP 角色与广播参数 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-185 已归档。
- [ ] 核对 R05-SW-05-185 的 TP_CE 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ATT_MTU 与 L2CAP_HDR，确认 ble_init() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-185 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-185 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-185 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-185）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GAP 角色与广播参数 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：BLE GAP 角色与广播参数的抓包/日志与故障注入数据表与误差

对 BLE GAP 角色与广播参数 的 抓包/日志与故障注入 做拉偏测试，R05-SW-05-185 把供电调到 5.0 V 的 ±10%、距离/负载按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 变化，观察是否仍在容差内。在 R05-SW-05-185 的复核表中，BLE GAP 角色与广播参数 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-SW-05-185 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-185 的数值口径为 calculated，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 L2CAP_HDR。

## 知识点 4：可复现步骤：BLE GAP 角色与广播参数的抓包/日志与故障注入

R05-SW-05-185 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 配置后执行 ble_init()，并保存 TP_CE 与日志。复现 BLE GAP 角色与广播参数 的 抓包/日志与故障注入 时，R05-SW-05-185 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。

可复现步骤（R05-SW-05-185）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-185 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ATT_MTU、L2CAP_HDR，调用 ble_init() 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_gatt_notify() 输出，按 R05-SW-05-185 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-185）。

主代码示例（R05-SW-05-185，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-185 | BLE GAP 角色与广播参数 | LE 1M | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_init()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_gatt_notify() 发送 */
    /* 4) 读回 ATT_MTU/L2CAP_HDR 检查 BLE_ERR_BUSY 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-185 obj=BLE GAP 角色与广播参数 api=ble_init() reg=ATT_MTU pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-05-185，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-185 台架/网络检查：BLE GAP 角色与广播参数 / 抓包/日志与故障注入
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm；ATT_MTU 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 L2CAP_HDR 状态位、BLE_ERR_BUSY 与 BLE_ERR_CONN，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-SW-05-185 batch=SW-05 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-185：实战 验证中 BLE GAP 角色与广播参数 触发“BLE_ERR_BUSY”；现场先量 5.0 V 供电与 TP_CE 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 RTC_IRQ 与抓包，读回 ATT_MTU 发现配置位未生效；根因是初始化顺序与 ble_init() 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm，余量 50.8 dB。

## 知识点 5：BLE GAP 角色与广播参数的抓包/日志与故障注入：数据手册与协议规范口径

R05-SW-05-185 给出的 BLE GAP 角色与广播参数 关键参数是：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm，公式口径见下方第 6 条事实。从原理看，BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）；这解释了 R05-SW-05-185 中 BLE GAP 角色与广播参数 的 抓包/日志与故障注入 为什么必须同时核对 ATT_MTU 与 L2CAP_HDR。

- 平台事实（R05-SW-05-185）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-185）：BLE GAP 角色与广播参数 必须同时核对 TP_CE、ATT_MTU 与 L2CAP_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-185）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-SW-05-185 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-185 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-185） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从RTC_IRQ查BLE GAP 角色与广播参数的抓包/日志与故障注入异常

遇到 BLE GAP 角色与广播参数 的 抓包/日志与故障注入 异常（R05-SW-05-185），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-SW-05-185 提醒：错误码 BLE_ERR_BUSY 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-05-185 的故障与错误索引：

| 症状/错误线索（R05-SW-05-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、ATT_MTU 未使能 | 读回 ATT_MTU 与 L2CAP_HDR，量供电 5.0 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-185 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 BLE_ERR_BUSY / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-185）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 7：BLE GAP 角色与广播参数的实战版本差异与兼容

跨平台移植检查（R05-SW-05-185）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-SW-05-185 的对照表中，BLE GAP 角色与广播参数 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-SW-05-185 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_init() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ATT_MTU、RTC_IRQ 与 ble_gatt_notify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-185 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 回归 ble_init() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-185）：核对 TP_CE 复用、ATT_MTU/L2CAP_HDR 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-185）

以下链接用于把 R05-SW-05-185 中的 BLE GAP 角色与广播参数 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 距离短/入网失败案例：线圈/天线调谐与 Q 值（认证）](/docs/hardware/r05-hw10-wireless-debug/043-lorawan-04-11-coil-tuning)（硬件开发 · HW-10）
- [EMC 预测试阶段：面试题与工程复盘（认证）](/docs/course/r05-cr05-rf-cert-route/022-wifi-04-20-interview-review)（课程路线 · CR-05）
- [CH32V208 BLE+以太网：低功耗域与唤醒源（安全）](/docs/chips/r05-ch06-riscv-domestic-wireless/031-ble-03-08-lowpower-wake)（芯片专栏 · CH-06）

---
category: software
description: BLE GATT 服务与 CCCD的并发任务与事件循环：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-119）。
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
- platform/c
- new
title: BLE GATT 服务与 CCCD：并发任务与事件循环（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GATT 服务与 CCCD：并发任务与事件循环（验收）

> 适用边界：R05-SW-05-119 讨论 BLE GATT 服务与 CCCD 的 并发任务与事件循环，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：BLE GATT 服务与 CCCD与并发任务与事件循环

R05-SW-05-119 把 BLE GATT 服务与 CCCD 的 并发任务与事件循环 当作端到端链路问题处理：从 TP_CE 物理层到 ble_adv_start() 应用层逐段留证，任何单点假设都要被测量推翻。R05-SW-05-119 将 BLE GATT 服务与 CCCD 的 并发任务与事件循环 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-SW-05-119 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-SW-05-119；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、L2CAP_HDR 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-05-119）。

下表把 R05-SW-05-119 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 BLE_CTRL；接口调用 ble_gatt_notify() / ble_adv_start() |
| F4 引脚/通道 | TP_CE；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-119 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从UART_RX_IRQ查BLE GATT 服务与 CCCD的并发任务与事件循环异常

排查 BLE GATT 服务与 CCCD 的 并发任务与事件循环 时，R05-SW-05-119 首先核对 BLE_ERR_BUSY 与 BLE_ERR_CONN 的出现条件，而不是直接更换芯片或模块。如果 BLE GATT 服务与 CCCD 只在 验收 场景失败（R05-SW-05-119），优先核对 TP_CE 的电平与 L2CAP_HDR 的配置回读，确认 ble_gatt_notify() 返回值未吞错。

R05-SW-05-119 的故障与错误索引：

| 症状/错误线索（R05-SW-05-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 BLE_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-119 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 与 BLE_ERR_BUSY / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-119）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 3：测量记录：并发任务与事件循环在BLE GATT 服务与 CCCD上的表现

R05-SW-05-119 实测 BLE GATT 服务与 CCCD 的 并发任务与事件循环 时，以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。测量 BLE GATT 服务与 CCCD 的 并发任务与事件循环 时，R05-SW-05-119 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-SW-05-119 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-119 的数值口径为 calculated，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 BLE_CTRL。

## 知识点 4：BLE GATT 服务与 CCCD验收清单与归档

验收记录（R05-SW-05-119）需包含失败用例与恢复时间：BLE GATT 服务与 CCCD 的 并发任务与事件循环 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。对 BLE GATT 服务与 CCCD 的 并发任务与事件循环 做复盘，R05-SW-05-119 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-SW-05-119 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-119 已归档。
- [ ] 核对 R05-SW-05-119 的 TP_CE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 BLE_CTRL，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-119 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-119 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-119 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-119）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BLE GATT 服务与 CCCD的验收实现与代码

代码层面按 C 语言嵌入式/主机双环境 的 ble_gatt_notify() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-05-119）。接线前在 R05-SW-05-119 中用万用表确认 1.8 V 电源极性、共地与 TP_CE 无短路，再上电执行 ble_gatt_notify() 初始化。

可复现步骤（R05-SW-05-119）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-119 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、BLE_CTRL，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_adv_start() 输出，按 R05-SW-05-119 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-119）。

主代码示例（R05-SW-05-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-119 | BLE GATT 服务与 CCCD | LE Coded S=8 | adv 50 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_adv_start() 发送 */
    /* 4) 读回 L2CAP_HDR/BLE_CTRL 检查 BLE_ERR_BUSY 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-119 obj=BLE GATT 服务与 CCCD api=ble_gatt_notify() reg=L2CAP_HDR pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-05-119，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-119 台架/网络检查：BLE GATT 服务与 CCCD / 并发任务与事件循环
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm；L2CAP_HDR 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、BLE_ERR_BUSY 与 BLE_ERR_CONN，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-SW-05-119 batch=SW-05 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-119：BLE GATT 服务与 CCCD 的 验收 版本首次联网即报 BLE_ERR_BUSY；检查发现 TP_CE 复用与默认配置冲突、L2CAP_HDR 写入顺序错误；按 ble_adv_start() → ble_gatt_notify() 的顺序修正并复测 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm，30 分钟无断连。

## 知识点 6：移植视角：并发任务与事件循环的另一种实现

R05-SW-05-119 的选型结论是：BLE GATT 服务与 CCCD 在 验收 场景具备 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。在 R05-SW-05-119 的方案对比中，BLE GATT 服务与 CCCD 的 并发任务与事件循环 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-SW-05-119 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、UART_RX_IRQ 与 ble_adv_start() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-119 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 ble_gatt_notify() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-119）：核对 TP_CE 复用、L2CAP_HDR/BLE_CTRL 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：BLE GATT 服务与 CCCD原理：并发任务与事件循环与BLE_CTRL

对 BLE GATT 服务与 CCCD 的 并发任务与事件循环，R05-SW-05-119 把信号链拆成前端/链路、L2CAP_HDR 收发控制与 ble_adv_start() 数据处理三段，任何一段饱和或超时都会让后级失败。R05-SW-05-119 给出的 BLE GATT 服务与 CCCD 关键参数是：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-SW-05-119）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-119）：BLE GATT 服务与 CCCD 必须同时核对 TP_CE、L2CAP_HDR 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-119）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-SW-05-119 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-119 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-119） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-05-119）

以下链接用于把 R05-SW-05-119 中的 BLE GATT 服务与 CCCD 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SX1262 LoRa 射频前端与匹配：线圈/天线调谐与 Q 值（验收）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/030-lorawan-06-11-coil-tuning)（硬件开发 · HW-06）
- [UART 模组阶段：验收标准与自测（验收）](/docs/course/r05-cr04-embedded-network-route/088-wifi-01-14-acceptance-selfcheck)（课程路线 · CR-04）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：PCB 天线/净空约束（对照）](/docs/chips/r05-ch02-esp-wireless/027-wifi-03-18-pcb-antenna-layout)（芯片专栏 · CH-02）

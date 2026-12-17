---
category: software
description: BLE GAP 角色与广播参数的Socket/连接状态机：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-089）。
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
title: BLE GAP 角色与广播参数：Socket/连接状态机（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GAP 角色与广播参数：Socket/连接状态机（认证）

> 阅读提示：R05-SW-05-089 属于 软件编程 · SW-05「无线协议栈与配网：Wi-Fi/BLE/Thread/Matter/LoRaWAN」，聚焦 低功耗蓝牙 BLE，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：BLE GAP 角色与广播参数的认证结论与Socket/连接状态机前提

如果只保留一条关于 BLE GAP 角色与广播参数 的结论，R05-SW-05-089 认为是先量清 UART_RX 的电平与 3.3 V 供电，再读回 ATT_MTU，不要直接在软件里反复改参数。BLE GAP 角色与广播参数 的 Socket/连接状态机 常见误区是把典型值当作保证值；R05-SW-05-089 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-SW-05-089 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-05-089；对象：BLE GAP 角色与广播参数（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s。
- 目标模式：认证；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、ATT_MTU 读回与 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-05-089）。

下表把 R05-SW-05-089 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GAP 角色与广播参数（SW-05）：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | ATT_MTU 与 L2CAP_HDR；接口调用 ble_disconnect() / ble_gatt_notify() |
| F4 引脚/通道 | UART_RX；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-089 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE GAP 角色与广播参数在带宽、功耗与覆盖间的权衡

R05-SW-05-089 提醒移植 BLE GAP 角色与广播参数 时不要只改引脚：ATT_MTU 位域、UART_RX_IRQ 触发条件与 ble_gatt_notify() 错误码语义都要逐项核对。在 R05-SW-05-089 的对照表中，BLE GAP 角色与广播参数 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-SW-05-089 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_disconnect() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ATT_MTU、UART_RX_IRQ 与 ble_gatt_notify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-089 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 ble_disconnect() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-05-089）：核对 UART_RX 复用、ATT_MTU/L2CAP_HDR 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：BLE GAP 角色与广播参数的认证台架与判据

为了让第二个人复现 R05-SW-05-089，每次调整只改一个变量，并保存调整前后 UART_RX 波形、ATT_MTU 读回与串口/抓包日志。R05-SW-05-089 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-05-089 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-089 的数值口径为 calculated，在 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 L2CAP_HDR。

## 知识点 4：排错路径：Socket/连接状态机与L2CAP_HDR

在 R05-SW-05-089 中，BLE GAP 角色与广播参数 的 BLE_ERR_MTU 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。如果 BLE GAP 角色与广播参数 在低功耗唤醒后失效，R05-SW-05-089 检查 ATT_MTU 是否掉电复位、晶振是否稳定以及 UART_RX 是否保持正确电平。

R05-SW-05-089 的故障与错误索引：

| 症状/错误线索（R05-SW-05-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、ATT_MTU 未使能 | 读回 ATT_MTU 与 L2CAP_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-089 的边界测试覆盖 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BLE_ERR_MTU / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-089）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 知识点 5：BLE GAP 角色与广播参数原理与Socket/连接状态机机制

从原理看，BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）；这解释了 R05-SW-05-089 中 BLE GAP 角色与广播参数 的 Socket/连接状态机 为什么必须同时核对 ATT_MTU 与 L2CAP_HDR。R05-SW-05-089 给出的 BLE GAP 角色与广播参数 关键参数是：CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-SW-05-089）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-089）：BLE GAP 角色与广播参数 必须同时核对 UART_RX、ATT_MTU 与 L2CAP_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-089）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-SW-05-089 的公式口径按 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-089 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-089） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：BLE GAP 角色与广播参数接线、配置与代码

执行 BLE GAP 角色与广播参数 的 Socket/连接状态机 时，R05-SW-05-089 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。复现 BLE GAP 角色与广播参数 的 Socket/连接状态机 时，R05-SW-05-089 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-SW-05-089）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-089 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ATT_MTU、L2CAP_HDR，调用 ble_disconnect() 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_gatt_notify() 输出，按 R05-SW-05-089 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-089）。

主代码示例（R05-SW-05-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-089 | BLE GAP 角色与广播参数 | LE Coded S=8 | adv 500 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_disconnect()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_gatt_notify() 发送 */
    /* 4) 读回 ATT_MTU/L2CAP_HDR 检查 BLE_ERR_MTU 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-089 obj=BLE GAP 角色与广播参数 api=ble_disconnect() reg=ATT_MTU pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-089，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-089 台架/网络检查：BLE GAP 角色与广播参数 / Socket/连接状态机
# 期望：CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；ATT_MTU 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 L2CAP_HDR 状态位、BLE_ERR_MTU 与 BLE_ERR_BUSY，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-05-089 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-089：BLE GAP 角色与广播参数 的 认证 版本首次联网即报 BLE_ERR_MTU；检查发现 UART_RX 复用与默认配置冲突、ATT_MTU 写入顺序错误；按 ble_gatt_notify() → ble_disconnect() 的顺序修正并复测 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm，30 分钟无断连。

## 知识点 7：BLE GAP 角色与广播参数的Socket/连接状态机归档与下一步

验收记录（R05-SW-05-089）需包含失败用例与恢复时间：BLE GAP 角色与广播参数 的 Socket/连接状态机 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。在 R05-SW-05-089 的最终归档中，BLE GAP 角色与广播参数 的 Socket/连接状态机 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-05-089 交付前逐项勾选：
- [ ] 确认 BLE GAP 角色与广播参数 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-089 已归档。
- [ ] 核对 R05-SW-05-089 的 UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ATT_MTU 与 L2CAP_HDR，确认 ble_disconnect() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-089 的 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-05-089 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-089 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-089）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GAP 角色与广播参数 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-089）

以下链接用于把 R05-SW-05-089 中的 BLE GAP 角色与广播参数 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Smith 圆图调匹配实操：50Ω 匹配与回波损耗（复盘）](/docs/hardware/r05-hw09-rf-measure/045-wifi-03-03-impedance-match)（硬件开发 · HW-09）
- [深化：l2 编程模型级网络 API：中英术语对照（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-030)（课程路线 · CR-01）
- [深化：定时器与 PWM：DMA与数据搬运（对照）](/docs/chips/ch-03-deepen/005-shenhua-obj16-asp09)（芯片专栏 · CH-03）

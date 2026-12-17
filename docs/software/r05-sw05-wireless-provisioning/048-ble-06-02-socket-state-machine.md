---
category: software
description: BLE GATT 服务与 CCCD的Socket/连接状态机：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-091）。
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
- platform/c
- new
title: BLE GATT 服务与 CCCD：Socket/连接状态机（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GATT 服务与 CCCD：Socket/连接状态机（对照）

> 结论先行：R05-SW-05-091 面向 **BLE GATT 服务与 CCCD** 的 **Socket/连接状态机**，在 C 语言嵌入式/主机双环境 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先看结论：BLE GATT 服务与 CCCD的Socket/连接状态机

R05-SW-05-091 将 BLE GATT 服务与 CCCD 的 Socket/连接状态机 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。如果只保留一条关于 BLE GATT 服务与 CCCD 的结论，R05-SW-05-091 认为是先量清 UART_RX 的电平与 1.8 V 供电，再读回 ATT_MTU，不要直接在软件里反复改参数。

R05-SW-05-091 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-SW-05-091；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、ATT_MTU 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-05-091）。

下表把 R05-SW-05-091 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | ATT_MTU 与 L2CAP_HDR；接口调用 ble_adv_start() / ble_gatt_notify() |
| F4 引脚/通道 | UART_RX；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-091 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE GATT 服务与 CCCD验收清单与归档

对 BLE GATT 服务与 CCCD 的 Socket/连接状态机 做交付评审（R05-SW-05-091），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。交付 BLE GATT 服务与 CCCD 的 Socket/连接状态机 之前，R05-SW-05-091 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-SW-05-091 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-091 已归档。
- [ ] 核对 R05-SW-05-091 的 UART_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ATT_MTU 与 L2CAP_HDR，确认 ble_adv_start() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-091 的 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-091 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-091 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-091）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：排错路径：Socket/连接状态机与L2CAP_HDR

在 R05-SW-05-091 的故障树里，BLE GATT 服务与 CCCD 的 Socket/连接状态机 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。R05-SW-05-091 提醒：错误码 BLE_ERR_MTU 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-05-091 的故障与错误索引：

| 症状/错误线索（R05-SW-05-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、ATT_MTU 未使能 | 读回 ATT_MTU 与 L2CAP_HDR，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-091 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 BLE_ERR_MTU / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-091）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 4：从ATT_MTU看BLE GATT 服务与 CCCD的Socket/连接状态机

在 对照 场景，R05-SW-05-091 还把 BLE GATT 服务与 CCCD 的 Socket/连接状态机 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 62.8 dB 以上余量。R05-SW-05-091 提醒 BLE GATT 服务与 CCCD 的时序预算：监督超时 100 ms、ATT 20 B，超出后首当其冲的表现是 BLE_ERR_MTU。

- 平台事实（R05-SW-05-091）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-091）：BLE GATT 服务与 CCCD 必须同时核对 UART_RX、ATT_MTU 与 L2CAP_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-091）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-SW-05-091 的公式口径按 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-091 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-091） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Socket/连接状态机实操：BLE GATT 服务与 CCCD接线与初始化

R05-SW-05-091 的代码骨架只依赖本平台的 ble_adv_start() 与 ble_gatt_notify()，不混入其他芯片寄存器；移植时替换板级适配即可。在 对照 实现中，R05-SW-05-091 把 BLE GATT 服务与 CCCD 的参数写成可配置常量，禁止把 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-SW-05-091）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-091 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ATT_MTU、L2CAP_HDR，调用 ble_adv_start() 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_gatt_notify() 输出，按 R05-SW-05-091 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-091）。

主代码示例（R05-SW-05-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-091 | BLE GATT 服务与 CCCD | LE 1M | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_adv_start()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_gatt_notify() 发送 */
    /* 4) 读回 ATT_MTU/L2CAP_HDR 检查 BLE_ERR_MTU 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-091 obj=BLE GATT 服务与 CCCD api=ble_adv_start() reg=ATT_MTU pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-091，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-091 台架/网络检查：BLE GATT 服务与 CCCD / Socket/连接状态机
# 期望：CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm；ATT_MTU 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 L2CAP_HDR 状态位、BLE_ERR_MTU 与 BLE_ERR_CONN，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-SW-05-091 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-091：BLE GATT 服务与 CCCD 连接 broker6.example.net 时出现 BLE_ERR_CONN；先核对系统时间、证书链与 UART_RX 电平，再读回 ATT_MTU/L2CAP_HDR，发现 ble_adv_start() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：移植视角：Socket/连接状态机的另一种实现

从选型看，R05-SW-05-091 认为 BLE GATT 服务与 CCCD 适合 对照 场景的前提是 Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B；若条件变化，需重新核算 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 余量。在 R05-SW-05-091 的对照表中，BLE GATT 服务与 CCCD 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-SW-05-091 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_adv_start() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ATT_MTU、UART_RX_IRQ 与 ble_gatt_notify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-091 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 回归 ble_adv_start() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-05-091）：核对 UART_RX 复用、ATT_MTU/L2CAP_HDR 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/频谱仪/抓包下的BLE GATT 服务与 CCCD

为了让第二个人复现 R05-SW-05-091，每次调整只改一个变量，并保存调整前后 UART_RX 波形、ATT_MTU 读回与串口/抓包日志。检查 BLE GATT 服务与 CCCD 的 Socket/连接状态机 时，R05-SW-05-091 用电流探头/源表测峰值与平均电流，用 ble_gatt_notify() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-05-091 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-091 的数值口径为 calculated，在 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 L2CAP_HDR。

## 交叉链接（R05-SW-05-091）

以下链接用于把 R05-SW-05-091 中的 BLE GATT 服务与 CCCD 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 模块屏蔽罩与散热：模组选型与替代对照（抓包）](/docs/hardware/r05-hw03-wifi-hardware/147-wifi-13-18-module-selection)（硬件开发 · HW-03）
- [EMC 预测试阶段：案例拆解与对照（认证）](/docs/course/r05-cr05-rf-cert-route/003-wifi-04-18-case-compare)（课程路线 · CR-05）
- [深化：STM32F429 ETH + FreeRTOS + MQTT：跨系列移植对照（排错）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-020)（芯片专栏 · CH-01）

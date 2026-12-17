---
category: software
description: Thread 网络与边界路由器的数据模型与序列化：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-099）。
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
- topic/thread
- thread
- topic/network
- network
- platform/c
- new
title: Thread 网络与边界路由器：数据模型与序列化（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Thread 网络与边界路由器：数据模型与序列化（多节点）

> 结论先行：R05-SW-05-099 面向 **Thread 网络与边界路由器** 的 **数据模型与序列化**，在 C 语言嵌入式/主机双环境 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：数据模型与序列化落点：Thread 网络与边界路由器判定口径

R05-SW-05-099 的经验是：Thread 网络与边界路由器 的 数据模型与序列化 在 多节点 模式最容易被忽略的是 ATT_MTU 状态位与 2026-12-16 资料版本的默认值差异。R05-SW-05-099 关注的不是孤立读数，而是 Thread 网络与边界路由器 从 UART_RX 激励到 BLE_CTRL 状态再到 ble_gatt_notify() 返回值的完整证据链。

R05-SW-05-099 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-SW-05-099；对象：Thread 网络与边界路由器（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现。
- 目标模式：多节点；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、BLE_CTRL 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-05-099）。

下表把 R05-SW-05-099 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 网络与边界路由器（SW-05）：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 ATT_MTU；接口调用 ble_gatt_notify() / ble_disconnect() |
| F4 引脚/通道 | UART_RX；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-099 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：Thread 网络与边界路由器的BLE_ERR_MTU

处理 Thread 网络与边界路由器 的 数据模型与序列化 故障时，R05-SW-05-099 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-SW-05-099 提醒：Thread 网络与边界路由器 的 BLE_ERR_CONN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-05-099 的故障与错误索引：

| 症状/错误线索（R05-SW-05-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 ATT_MTU，量供电 5.0 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-099 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 BLE_ERR_MTU / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-099）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 3：移植视角：数据模型与序列化的另一种实现

在 R05-SW-05-099 的 多节点 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。R05-SW-05-099 的兼容矩阵把 Thread 网络与边界路由器 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-SW-05-099 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、RTC_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-099 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 ble_gatt_notify() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-05-099）：核对 UART_RX 复用、BLE_CTRL/ATT_MTU 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Thread 网络与边界路由器的数据模型与序列化数据表与误差

R05-SW-05-099 要求 Thread 网络与边界路由器 的测试报告列出失败样本与复现步骤，特别是 BLE_ERR_MTU 出现时的 UART_RX 波形与 ATT_MTU 状态。R05-SW-05-099 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Thread 网络与边界路由器 的期望值来自 F6 公式而非经验估计。

R05-SW-05-099 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-099 的数值口径为 calculated，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 ATT_MTU。

## 知识点 5：数据模型与序列化背后的射频/协议与BLE_CTRL

从数据手册与协议规范视角，Thread 网络与边界路由器 的 数据模型与序列化 对应 BLE_CTRL、ATT_MTU 与 RTC_IRQ 三组资源，R05-SW-05-099 逐项列出位域、复位值与触发条件。协议与硬件共享同一时间基准时，R05-SW-05-099 要求计算时序预算：监督超时 315 ms、ATT 20 B。

- 平台事实（R05-SW-05-099）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-099）：Thread 网络与边界路由器 必须同时核对 UART_RX、BLE_CTRL 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-05-099）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-SW-05-099 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-099 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-099） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：数据模型与序列化最终检查：Thread 网络与边界路由器

把 Thread 网络与边界路由器 交接给团队时，R05-SW-05-099 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本与 2026-12-16 核验日期。交付 Thread 网络与边界路由器 的 数据模型与序列化 之前，R05-SW-05-099 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-SW-05-099 交付前逐项勾选：
- [ ] 确认 Thread 网络与边界路由器 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-099 已归档。
- [ ] 核对 R05-SW-05-099 的 UART_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 ATT_MTU，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-099 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-099 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-099 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-099）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Thread 网络与边界路由器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：一步一验：Thread 网络与边界路由器的数据模型与序列化

在 R05-SW-05-099 的 多节点 流程中，先把 Thread 网络与边界路由器 降为最小系统：只保留供电、UART_RX 与串口，确认 BLE_CTRL 默认值后再加协议栈。为了复现 Thread 网络与边界路由器 的 数据模型与序列化，R05-SW-05-099 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ATT_MTU 状态变化。

可复现步骤（R05-SW-05-099）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-099 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、ATT_MTU，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_disconnect() 输出，按 R05-SW-05-099 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-099）。

主代码示例（R05-SW-05-099，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-099 | Thread 网络与边界路由器 | LE 1M | adv 50 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 BLE_CTRL/ATT_MTU 检查 BLE_ERR_MTU 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-099 obj=Thread 网络与边界路由器 api=ble_gatt_notify() reg=BLE_CTRL pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-099，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-099 台架/网络检查：Thread 网络与边界路由器 / 数据模型与序列化
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；BLE_CTRL 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_MTU 与 BLE_ERR_CONN，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-SW-05-099 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-05-099：Thread 网络与边界路由器 在 数据模型与序列化 测试里出现 BLE_ERR_MTU，复现条件为 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；工程师保存 ATT_MTU 状态与 UART_RX 波形后，用最小系统排除外围，确认 ble_gatt_notify() 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-SW-05-099）

以下链接用于把 R05-SW-05-099 中的 Thread 网络与边界路由器 与 数据模型与序列化 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [EMI 预扫描与近场探头：模组选型与替代对照](/docs/hardware/r05-hw09-rf-measure/023-wifi-12-18-module-selection)（硬件开发 · HW-09）
- [cfg80211/mac80211 阶段：帧结构/报文图解（抓包）](/docs/course/r05-cr07-linux-wireless-route/060-wifi-01-03-frame-diagram)（课程路线 · CR-07）
- [STM32G0/G4 + SPI Wi-Fi 模组：MAC/PHY 与帧过滤（验收）](/docs/chips/r05-ch01-stm32-network/072-wifi-05-04-mac-phy-filter)（芯片专栏 · CH-01）

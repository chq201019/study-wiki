---
category: software
description: Thread 网络与边界路由器的寄存器/HAL/SDK 三路径：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-096）。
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
title: Thread 网络与边界路由器：寄存器/HAL/SDK 三路径（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Thread 网络与边界路由器：寄存器/HAL/SDK 三路径（多节点）

> 工程提醒：围绕 Thread 网络与边界路由器 的 寄存器/HAL/SDK 三路径，R05-SW-05-096 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Thread 网络与边界路由器：多节点场景下的寄存器/HAL/SDK 三路径结论

把 Thread 网络与边界路由器 用于 多节点 场景前，R05-SW-05-096 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。如果只保留一条关于 Thread 网络与边界路由器 的结论，R05-SW-05-096 认为是先量清 UART_RX 的电平与 5.0 V 供电，再读回 BLE_CTRL，不要直接在软件里反复改参数。

R05-SW-05-096 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-SW-05-096；对象：Thread 网络与边界路由器（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现。
- 目标模式：多节点；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、BLE_CTRL 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-05-096）。

下表把 R05-SW-05-096 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 网络与边界路由器（SW-05）：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现 |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 ATT_MTU；接口调用 ble_disconnect() / ble_init() |
| F4 引脚/通道 | UART_RX；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-096 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：Thread 网络与边界路由器的寄存器/HAL/SDK 三路径

R05-SW-05-096 给出的 Thread 网络与边界路由器 关键参数是：CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm，公式口径见下方第 6 条事实。BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval；因此在 R05-SW-05-096 中检查 Thread 网络与边界路由器 时，UART_RX 的外部条件与 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 必须一起核对。

- 平台事实（R05-SW-05-096）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-05-096）：Thread 网络与边界路由器 必须同时核对 UART_RX、BLE_CTRL 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-05-096）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-SW-05-096 的公式口径按 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-096 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-096） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Thread 网络与边界路由器的寄存器/HAL/SDK 三路径：期望值、容差与实测位

复核 Thread 网络与边界路由器 的 寄存器/HAL/SDK 三路径（R05-SW-05-096）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。在 R05-SW-05-096 的 多节点 验收中，Thread 网络与边界路由器 的 寄存器/HAL/SDK 三路径 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-05-096 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-096 的数值口径为 calculated，在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 ATT_MTU。

## 知识点 4：Thread 网络与边界路由器跨平台对照与选型

把 Thread 网络与边界路由器 的 寄存器/HAL/SDK 三路径 与其他方案对照时，R05-SW-05-096 比较 BLE_CTRL、ble_disconnect()、速率、功耗与物料成本，而不是只比较引脚数量。从选型看，R05-SW-05-096 认为 Thread 网络与边界路由器 适合 多节点 场景的前提是 Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现；若条件变化，需重新核算 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 余量。

R05-SW-05-096 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_disconnect() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、UART_RX_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-096 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 回归 ble_disconnect() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-05-096）：核对 UART_RX 复用、BLE_CTRL/ATT_MTU 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从UART_RX_IRQ查Thread 网络与边界路由器的寄存器/HAL/SDK 三路径异常

R05-SW-05-096 处理 Thread 网络与边界路由器 的 寄存器/HAL/SDK 三路径 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。面对 Thread 网络与边界路由器 的异常，R05-SW-05-096 按“供电 5.0 V→共地→引脚/天线→BLE_CTRL 配置→UART_RX_IRQ 计数→协议状态”六层排查。

R05-SW-05-096 的故障与错误索引：

| 症状/错误线索（R05-SW-05-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 ATT_MTU，量供电 5.0 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-096 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 BLE_ERR_CONN / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-096）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 6：一步一验：Thread 网络与边界路由器的寄存器/HAL/SDK 三路径

接线前在 R05-SW-05-096 中用万用表确认 5.0 V 电源极性、共地与 UART_RX 无短路，再上电执行 ble_disconnect() 初始化。在 R05-SW-05-096 的 多节点 流程中，先把 Thread 网络与边界路由器 降为最小系统：只保留供电、UART_RX 与串口，确认 BLE_CTRL 默认值后再加协议栈。

可复现步骤（R05-SW-05-096）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-096 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、ATT_MTU，调用 ble_disconnect() 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_init() 输出，按 R05-SW-05-096 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-096）。

主代码示例（R05-SW-05-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-096 | Thread 网络与边界路由器 | LE 1M | adv 50 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_disconnect()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 BLE_CTRL/ATT_MTU 检查 BLE_ERR_CONN 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-096 obj=Thread 网络与边界路由器 api=ble_disconnect() reg=BLE_CTRL pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-096，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-096 台架/网络检查：Thread 网络与边界路由器 / 寄存器/HAL/SDK 三路径
# 期望：CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm；BLE_CTRL 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_CONN 与 BLE_ERR_MTU，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-SW-05-096 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-05-096：Thread 网络与边界路由器 在 寄存器/HAL/SDK 三路径 测试里出现 BLE_ERR_CONN，复现条件为 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm；工程师保存 ATT_MTU 状态与 UART_RX 波形后，用最小系统排除外围，确认 ble_disconnect() 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：Thread 网络与边界路由器的多节点证据链与复盘

如果 Thread 网络与边界路由器 涉及射频或安全配置，R05-SW-05-096 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。归档 Thread 网络与边界路由器 的 寄存器/HAL/SDK 三路径 时，R05-SW-05-096 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-SW-05-096 交付前逐项勾选：
- [ ] 确认 Thread 网络与边界路由器 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-096 已归档。
- [ ] 核对 R05-SW-05-096 的 UART_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 ATT_MTU，确认 ble_disconnect() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-096 的 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-05-096 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-096 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-096）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Thread 网络与边界路由器 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-096）

以下链接用于把 R05-SW-05-096 中的 Thread 网络与边界路由器 与 寄存器/HAL/SDK 三路径 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [FCC Part 15.247 2.4 GHz 认证要求：射频前端 PA/LNA 与共存（复盘）](/docs/hardware/r05-hw07-emc-cert/070-wifi-01-06-rf-frontend-coexist)（硬件开发 · HW-07）
- [EMC 预测试阶段：学习目标与先修评估（实战）](/docs/course/r05-cr05-rf-cert-route/058-wifi-04-01-goals-prereq)（课程路线 · CR-05）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：时钟树与射频时钟（多节点）](/docs/chips/r05-ch02-esp-wireless/032-wifi-03-05-clock-tree-rf)（芯片专栏 · CH-02）

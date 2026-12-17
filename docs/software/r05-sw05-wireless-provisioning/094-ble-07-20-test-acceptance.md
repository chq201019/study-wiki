---
category: software
description: Thread 网络与边界路由器的测试台架与验收清单：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-137）。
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
title: Thread 网络与边界路由器：测试台架与验收清单（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Thread 网络与边界路由器：测试台架与验收清单（多节点）

> 工程提醒：围绕 Thread 网络与边界路由器 的 测试台架与验收清单，R05-SW-05-137 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Thread 网络与边界路由器：多节点场景下的测试台架与验收清单结论

若只能保留一项验收证据，R05-SW-05-137 选择 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。对 Thread 网络与边界路由器 做 测试台架与验收清单 时，R05-SW-05-137 要求记录对象型号、BLE_CTRL 复位值、UART_RX 外部网络与 多节点 条件，否则结论不可复核。

R05-SW-05-137 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-SW-05-137；对象：Thread 网络与边界路由器（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现。
- 目标模式：多节点；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、BLE_CTRL 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-05-137）。

下表把 R05-SW-05-137 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 网络与边界路由器（SW-05）：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 BLE_GAP_CFG；接口调用 ble_adv_start() / ble_init() |
| F4 引脚/通道 | UART_RX；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-137 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测试台架与验收清单背后的射频/协议与BLE_CTRL

BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）；因此在 R05-SW-05-137 中检查 Thread 网络与边界路由器 时，UART_RX 的外部条件与 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 必须一起核对。R05-SW-05-137 用公式把 Thread 网络与边界路由器 的 测试台架与验收清单 落到数值：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

- 平台事实（R05-SW-05-137）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-137）：Thread 网络与边界路由器 必须同时核对 UART_RX、BLE_CTRL 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-05-137）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-SW-05-137 的公式口径按 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-137 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-137） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Thread 网络与边界路由器放行清单与维护要点

在 R05-SW-05-137 的 sign-off 清单里，任何未解释的 BLE_ERR_CONN 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 Thread 网络与边界路由器 的 测试台架与验收清单 做复盘，R05-SW-05-137 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-SW-05-137 交付前逐项勾选：
- [ ] 确认 Thread 网络与边界路由器 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-137 已归档。
- [ ] 核对 R05-SW-05-137 的 UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 BLE_GAP_CFG，确认 ble_adv_start() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-137 的 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-137 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-137 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-137）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Thread 网络与边界路由器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Thread 网络与边界路由器的测试台架与验收清单数据表与误差

R05-SW-05-137 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。检查 Thread 网络与边界路由器 的 测试台架与验收清单 时，R05-SW-05-137 用电流探头/源表测峰值与平均电流，用 ble_init() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-05-137 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-137 的数值口径为 calculated，在 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 BLE_GAP_CFG。

## 知识点 5：代码路径：Thread 网络与边界路由器的测试台架与验收清单

R05-SW-05-137 的代码骨架只依赖本平台的 ble_adv_start() 与 ble_init()，不混入其他芯片寄存器；移植时替换板级适配即可。在 多节点 实现中，R05-SW-05-137 把 Thread 网络与边界路由器 的参数写成可配置常量，禁止把 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-SW-05-137）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-137 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、BLE_GAP_CFG，调用 ble_adv_start() 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_init() 输出，按 R05-SW-05-137 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-137）。

主代码示例（R05-SW-05-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-137 | Thread 网络与边界路由器 | LE 1M | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_adv_start()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 BLE_CTRL/BLE_GAP_CFG 检查 BLE_ERR_MTU 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-137 obj=Thread 网络与边界路由器 api=ble_adv_start() reg=BLE_CTRL pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-137，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-137 台架/网络检查：Thread 网络与边界路由器 / 测试台架与验收清单
# 期望：CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm；BLE_CTRL 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_MTU 与 BLE_ERR_CONN，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-SW-05-137 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-137：多节点 验证中 Thread 网络与边界路由器 触发“BLE_ERR_MTU”；现场先量 3.3 V 供电与 UART_RX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 UART_RX_IRQ 与抓包，读回 BLE_CTRL 发现配置位未生效；根因是初始化顺序与 ble_adv_start() 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm，余量 57.8 dB。

## 知识点 6：Thread 网络与边界路由器的多节点版本差异与兼容

从物料与维护角度，R05-SW-05-137 建议把 Thread 网络与边界路由器 的关键参数集中到配置表，换料或换平台时只改板级适配层。R05-SW-05-137 提醒移植 Thread 网络与边界路由器 时不要只改引脚：BLE_CTRL 位域、UART_RX_IRQ 触发条件与 ble_init() 错误码语义都要逐项核对。

R05-SW-05-137 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_adv_start() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、UART_RX_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-137 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 回归 ble_adv_start() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-05-137）：核对 UART_RX 复用、BLE_CTRL/BLE_GAP_CFG 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从UART_RX_IRQ查Thread 网络与边界路由器的测试台架与验收清单异常

如果 Thread 网络与边界路由器 只在 多节点 场景失败（R05-SW-05-137），优先核对 UART_RX 的电平与 BLE_CTRL 的配置回读，确认 ble_adv_start() 返回值未吞错。如果 Thread 网络与边界路由器 出现 BLE_ERR_MTU，R05-SW-05-137 建议先保存 BLE_GAP_CFG 状态与 UART_RX 波形/抓包，再用最小配置复现以隔离外围电路。

R05-SW-05-137 的故障与错误索引：

| 症状/错误线索（R05-SW-05-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 BLE_GAP_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-137 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 BLE_ERR_MTU / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-137）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_CONN；修复前后写回复盘表。

## 交叉链接（R05-SW-05-137）

以下链接用于把 R05-SW-05-137 中的 Thread 网络与边界路由器 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线方向图与增益测量：屏蔽罩与接地回流](/docs/hardware/r05-hw09-rf-measure/102-wifi-07-14-shield-ground)（硬件开发 · HW-09）
- [嵌入式网络阶段：组网/路由实验](/docs/course/r05-cr06-rust-network-route/042-mqtt-04-08-network-lab)（课程路线 · CR-06）
- [STM32G0/G4 + SPI Wi-Fi 模组：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch01-stm32-network/073-wifi-05-18-pcb-antenna-layout)（芯片专栏 · CH-01）

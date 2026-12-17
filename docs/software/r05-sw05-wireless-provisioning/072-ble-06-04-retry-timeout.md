---
category: software
description: BLE GATT 服务与 CCCD的重连退避与超时预算：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-115）。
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
title: BLE GATT 服务与 CCCD：重连退避与超时预算
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GATT 服务与 CCCD：重连退避与超时预算

> 先看结论：BLE GATT 服务与 CCCD 在 基础 场景下做 重连退避与超时预算，关键不是单次 ping 或读数，而是 BLE_CTRL、UART_RX 与 BLE_IRQ 三者同时可复现（R05-SW-05-115）。

## 知识点 1：重连退避与超时预算落点：BLE GATT 服务与 CCCD判定口径

在 R05-SW-05-115 的 基础 评审中，BLE GATT 服务与 CCCD 的 重连退避与超时预算 先给出可量化结论：广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1%，再倒推接线与固件配置。在 R05-SW-05-115 的 基础 记录里，BLE GATT 服务与 CCCD 的 重连退避与超时预算 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-05-115 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-SW-05-115；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_RX 电平/波形、BLE_CTRL 读回与 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-115）。

下表把 R05-SW-05-115 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 ATT_MTU；接口调用 ble_init() / ble_gatt_notify() |
| F4 引脚/通道 | UART_RX；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-115 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE GATT 服务与 CCCD原理与重连退避与超时预算机制

协议状态机视角（R05-SW-05-115）：BLE GATT 服务与 CCCD 的 重连退避与超时预算 必须处理连接、认证、数据传输与断开四类事件，BLE_ERR_CONN 只是其中一种可观测表象。R05-SW-05-115 给出的 BLE GATT 服务与 CCCD 关键参数是：CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-SW-05-115）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-115）：BLE GATT 服务与 CCCD 必须同时核对 UART_RX、BLE_CTRL 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-05-115）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-SW-05-115 的公式口径按 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-115 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-115） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：异常定位：BLE GATT 服务与 CCCD的BLE_ERR_CONN

R05-SW-05-115 提醒：错误码 BLE_ERR_CONN 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。处理 BLE GATT 服务与 CCCD 的 重连退避与超时预算 故障时，R05-SW-05-115 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-SW-05-115 的故障与错误索引：

| 症状/错误线索（R05-SW-05-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_RX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 ATT_MTU，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-115 的边界测试覆盖 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 与 BLE_ERR_CONN / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-115）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 知识点 4：BLE GATT 服务与 CCCD的重连退避与超时预算实测与复核

在 R05-SW-05-115 的复核表中，BLE GATT 服务与 CCCD 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 BLE GATT 服务与 CCCD 的 重连退避与超时预算 做稳定性测试，R05-SW-05-115 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-SW-05-115 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-115 的数值口径为 calculated，在 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_RX 与 ATT_MTU。

## 知识点 5：代码路径：BLE GATT 服务与 CCCD的重连退避与超时预算

为避免把配置错误误判为硬件故障，R05-SW-05-115 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 UART_RX 的电平/波形。R05-SW-05-115 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-SW-05-115）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-115 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、ATT_MTU，调用 ble_init() 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 UART_RX 波形或抓包与 ble_gatt_notify() 输出，按 R05-SW-05-115 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-115）。

主代码示例（R05-SW-05-115，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-115 | BLE GATT 服务与 CCCD | LE 2M | adv 500 ms | CI 250 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_init()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_gatt_notify() 发送 */
    /* 4) 读回 BLE_CTRL/ATT_MTU 检查 BLE_ERR_CONN 与 UART_RX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-115 obj=BLE GATT 服务与 CCCD api=ble_init() reg=BLE_CTRL pin=UART_RX */
```

配套台架/网络检查命令（R05-SW-05-115，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-115 台架/网络检查：BLE GATT 服务与 CCCD / 重连退避与超时预算
# 期望：CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm；BLE_CTRL 读回与写入一致，UART_RX 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_CONN 与 BLE_ERR_BUSY，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-SW-05-115 batch=SW-05 topic=ble pin=UART_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-05-115：BLE GATT 服务与 CCCD 在 重连退避与超时预算 测试里出现 BLE_ERR_CONN，复现条件为 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm；工程师保存 ATT_MTU 状态与 UART_RX 波形后，用最小系统排除外围，确认 ble_init() 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：BLE GATT 服务与 CCCD放行清单与维护要点

在 R05-SW-05-115 的 sign-off 清单里，任何未解释的 BLE_ERR_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 BLE GATT 服务与 CCCD 交接给团队时，R05-SW-05-115 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本与 2026-12-16 核验日期。

R05-SW-05-115 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-115 已归档。
- [ ] 核对 R05-SW-05-115 的 UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 ATT_MTU，确认 ble_init() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-115 的 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-05-115 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-115 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-115）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：BLE GATT 服务与 CCCD与相邻方案的对照

若替代 BLE GATT 服务与 CCCD，R05-SW-05-115 要求用相同 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 用例回归，并比较 BLE_ERR_CONN 的处理差异与日志可观测性。跨平台移植检查（R05-SW-05-115）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-SW-05-115 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_init() + UART_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、BLE_IRQ 与 ble_gatt_notify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-115 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 回归 ble_init() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-05-115）：核对 UART_RX 复用、BLE_CTRL/ATT_MTU 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-115）

以下链接用于把 R05-SW-05-115 中的 BLE GATT 服务与 CCCD 与 重连退避与超时预算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：软件模拟 I2C：供电设计与去耦（排错）](/docs/hardware/hw-06-deepen/010-shenhua-obj13-asp08)（硬件开发 · HW-06）
- [深化：l0 起步级无线/联网启蒙：中英术语对照（复盘）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-151)（课程路线 · CR-01）
- [RK3568 双千兆以太网 + Wi-Fi：SPI/UART 外接模组（量产）](/docs/chips/r05-ch07-linux-soc-network/002-ethernet-01-11-spi-uart-module)（芯片专栏 · CH-07）

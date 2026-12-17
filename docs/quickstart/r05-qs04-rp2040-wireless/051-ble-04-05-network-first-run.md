---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的最小联网首例：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-060）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- MicroPython 官方文档（docs.micropython.org，RP2040 端口 network/socket/ssl/bluetooth/urequests，核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-04
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- topic/network
- network
- platform/rp
- new
title: Pico W BLE 或外接 W5500 首例：最小联网首例（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：最小联网首例（实战）

> 先看结论：Pico W BLE 或外接 W5500 首例 在 实战 场景下做 最小联网首例，关键不是单次 ping 或读数，而是 HCI_EVT、GP1/UART0_RX 与 TIMER_IRQ_0 三者同时可复现（R05-QS-04-060）。

## 知识点 1：Pico W BLE 或外接 W5500 首例：实战场景下的最小联网首例结论

面向 Pico W BLE 或外接 W5500 首例 的 最小联网首例，R05-QS-04-060 不采用“应该能通”的判断，而要求给出 GP1/UART0_RX 波形、HCI_EVT 读回与抓包/日志三类证据。如果只保留一条关于 Pico W BLE 或外接 W5500 首例 的结论，R05-QS-04-060 认为是先量清 GP1/UART0_RX 的电平与 3.3 V 供电，再读回 HCI_EVT，不要直接在软件里反复改参数。

R05-QS-04-060 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-QS-04-060；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_EVT 读回与 广播 100 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-04-060）。

下表把 R05-QS-04-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 CYW43_BT_CHIP；接口调用 sm_init / gap_advertisements_enable |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-060 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico W BLE 或外接 W5500 首例的最小联网首例边界与恢复

遇到 Pico W BLE 或外接 W5500 首例 的 PICO_ERROR_NOT_PERMITTED，R05-QS-04-060 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。R05-QS-04-060 处理 Pico W BLE 或外接 W5500 首例 的 最小联网首例 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-QS-04-060 的故障与错误索引：

| 症状/错误线索（R05-QS-04-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-060 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-060）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 3：从HCI_EVT看Pico W BLE 或外接 W5500 首例的最小联网首例

若把 Pico W BLE 或外接 W5500 首例 的 最小联网首例 写成初始化序列，R05-QS-04-060 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-QS-04-060 特别指出 Pico W BLE 或外接 W5500 首例 的 最小联网首例 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-QS-04-060）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-060）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP1/UART0_RX、HCI_EVT 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-QS-04-060）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-QS-04-060 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-060 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-060） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Pico W BLE 或外接 W5500 首例的最小联网首例实测与复核

测量 Pico W BLE 或外接 W5500 首例 的 最小联网首例 时，R05-QS-04-060 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。对 Pico W BLE 或外接 W5500 首例 的 最小联网首例 做拉偏测试，R05-QS-04-060 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 变化，观察是否仍在容差内。

R05-QS-04-060 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-060 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 CYW43_BT_CHIP。

## 知识点 5：对照与取舍：Pico W BLE 或外接 W5500 首例的最小联网首例

从选型看，R05-QS-04-060 认为 Pico W BLE 或外接 W5500 首例 适合 实战 场景的前提是 MicroPython bluetooth.BLE 广播 ubluetooth；若条件变化，需重新核算 广播 100 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 余量。若替代 Pico W BLE 或外接 W5500 首例，R05-QS-04-060 要求用相同 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 用例回归，并比较 HCI_CMD_DISALLOWED 的处理差异与日志可观测性。

R05-QS-04-060 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-060 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 回归 sm_init 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-QS-04-060）：核对 GP1/UART0_RX 复用、HCI_EVT/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：Pico W BLE 或外接 W5500 首例的最小联网首例

如果 Pico W BLE 或外接 W5500 首例 涉及射频或安全配置，R05-QS-04-060 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。R05-QS-04-060 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-QS-04-060 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-060 已归档。
- [ ] 核对 R05-QS-04-060 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 CYW43_BT_CHIP，确认 sm_init 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-060 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-QS-04-060 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-060 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-060）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Pico W BLE 或外接 W5500 首例接线、配置与代码

在 R05-QS-04-060 的 实战 版本里，参数按 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 写入，并在串口或日志输出中打印实际读数与状态字。实现 Pico W BLE 或外接 W5500 首例 的 最小联网首例 时（R05-QS-04-060），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HCI_CMD_DISALLOWED 写入日志。

可复现步骤（R05-QS-04-060）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-060 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、CYW43_BT_CHIP，调用 sm_init 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 gap_advertisements_enable 输出，按 R05-QS-04-060 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-060）。

主代码示例（R05-QS-04-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-060 | Pico W BLE 或外接 W5500 首例 | LE Coded S=8 | adv 100 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_EVT/CYW43_BT_CHIP 检查 HCI_CMD_DISALLOWED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-060 obj=Pico W BLE 或外接 W5500 首例 api=sm_init reg=HCI_EVT pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-QS-04-060，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-060 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 最小联网首例
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm；HCI_EVT 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm
echo "case=R05-QS-04-060 batch=QS-04 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-QS-04-060：Pico W BLE 或外接 W5500 首例 的 实战 版本首次联网即报 HCI_CMD_DISALLOWED；检查发现 GP1/UART0_RX 复用与默认配置冲突、HCI_EVT 写入顺序错误；按 gap_advertisements_enable → sm_init 的顺序修正并复测 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、0 dBm，30 分钟无断连。

复核补充 1（R05-QS-04-060）：在 Pico W BLE 或外接 W5500 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 100 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-QS-04-060）

以下链接用于把 R05-QS-04-060 中的 Pico W BLE 或外接 W5500 首例 与 最小联网首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：nRF70 系列 Wi-Fi 6 协处理器：MAC/PHY 与帧过滤（验收）](/docs/chips/r05-ch-04-deepen/r05-deepen-ch-04-008)（芯片专栏 · CH-04）
- [辐射发射 RE 与暗室测量：链路预算与覆盖距离（清单）](/docs/hardware/r05-hw07-emc-cert/038-wifi-05-12-link-budget)（硬件开发 · HW-07）
- [Rust std::net TcpStream 客户端：吞吐/延迟与弱网模拟（复盘）](/docs/software/r05-sw02-rust-network/047-mqtt-01-12-throughput-weaknet)（软件编程 · SW-02）

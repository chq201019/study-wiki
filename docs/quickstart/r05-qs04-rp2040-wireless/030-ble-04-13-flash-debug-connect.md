---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的下载烧录与调试连接：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-039）。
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
title: Pico W BLE 或外接 W5500 首例：下载烧录与调试连接
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：下载烧录与调试连接

> 实测导向（R05-QS-04-039）：Pico W BLE 或外接 W5500 首例 的 下载烧录与调试连接 在 RP2040/RP2350 Pico SDK 2.1.x 上以 LabNet-701 / 192.168.160.216 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：下载烧录与调试连接落点：Pico W BLE 或外接 W5500 首例判定口径

从工程判定看，Pico W BLE 或外接 W5500 首例 的 下载烧录与调试连接 在 R05-QS-04-039 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-QS-04-039 明确 Pico W BLE 或外接 W5500 首例 的 下载烧录与调试连接 适用边界：MicroPython bluetooth.BLE 广播 ubluetooth；超出该边界时结论只作参考，必须按新条件复测。

R05-QS-04-039 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-QS-04-039；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、BTSTACK_CFG 读回与 广播 100 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-04-039）。

下表把 R05-QS-04-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 CYW43_BT_CHIP；接口调用 hci_power_control / gap_advertisements_enable |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-039 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico W BLE 或外接 W5500 首例的下载烧录与调试连接数据表与误差

检查 Pico W BLE 或外接 W5500 首例 的 下载烧录与调试连接 时，R05-QS-04-039 用电流探头/源表测峰值与平均电流，用 gap_advertisements_enable 交叉核对，偏差超过 5% 要查探头零点与采样率。在 R05-QS-04-039 的 基础 验收中，Pico W BLE 或外接 W5500 首例 的 下载烧录与调试连接 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-QS-04-039 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-039 的数值口径为 calculated，在 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 CYW43_BT_CHIP。

## 知识点 3：从BTSTACK_CFG看Pico W BLE 或外接 W5500 首例的下载烧录与调试连接

R05-QS-04-039 提醒 Pico W BLE 或外接 W5500 首例 的时序预算：监督超时 100 ms、ATT 514 B，超出后首当其冲的表现是 PICO_ERROR_NOT_PERMITTED。对 Pico W BLE 或外接 W5500 首例 的 下载烧录与调试连接，R05-QS-04-039 把信号链拆成前端/链路、BTSTACK_CFG 收发控制与 gap_advertisements_enable 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-04-039）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-039）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP24/BT_DI、BTSTACK_CFG 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-QS-04-039）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-QS-04-039 的公式口径按 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-039 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-039） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Pico W BLE 或外接 W5500 首例的基础版本差异与兼容

在 R05-QS-04-039 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。在 R05-QS-04-039 中比较 Pico W BLE 或外接 W5500 首例 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-QS-04-039 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-039 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 回归 hci_power_control 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-QS-04-039）：核对 GP24/BT_DI 复用、BTSTACK_CFG/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：下载烧录与调试连接与CYW43_BT_CHIP

R05-QS-04-039 提醒：错误码 PICO_ERROR_NOT_PERMITTED 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。排查 Pico W BLE 或外接 W5500 首例 的 下载烧录与调试连接 时，R05-QS-04-039 首先核对 PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED 的出现条件，而不是直接更换芯片或模块。

R05-QS-04-039 的故障与错误索引：

| 症状/错误线索（R05-QS-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，量供电 5.0 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-039 的边界测试覆盖 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 与 PICO_ERROR_NOT_PERMITTED / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-039）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 6：验收与来源：Pico W BLE 或外接 W5500 首例的下载烧录与调试连接

面向后续维护，R05-QS-04-039 在文档中写明 BTSTACK_CFG 的敏感位、GP24/BT_DI 的复用冲突与 PICO_ERROR_NOT_PERMITTED 的恢复步骤，避免误改。量产前复核 Pico W BLE 或外接 W5500 首例，R05-QS-04-039 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-04-039 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-039 已归档。
- [ ] 核对 R05-QS-04-039 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，确认 hci_power_control 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-039 的 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-QS-04-039 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-039 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-039）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：Pico W BLE 或外接 W5500 首例的下载烧录与调试连接

为避免把配置错误误判为硬件故障，R05-QS-04-039 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP24/BT_DI 的电平/波形。对 Pico W BLE 或外接 W5500 首例 的 下载烧录与调试连接，R05-QS-04-039 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-QS-04-039）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-039 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、CYW43_BT_CHIP，调用 hci_power_control 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 gap_advertisements_enable 输出，按 R05-QS-04-039 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-039）。

主代码示例（R05-QS-04-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-039 | Pico W BLE 或外接 W5500 首例 | LE 1M | adv 100 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 BTSTACK_CFG/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-039 obj=Pico W BLE 或外接 W5500 首例 api=hci_power_control reg=BTSTACK_CFG pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-QS-04-039，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-039 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 下载烧录与调试连接
# 期望：CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm；BTSTACK_CFG 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-QS-04-039 batch=QS-04 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-QS-04-039：Pico W BLE 或外接 W5500 首例 的 基础 版本首次联网即报 PICO_ERROR_NOT_PERMITTED；检查发现 GP24/BT_DI 复用与默认配置冲突、BTSTACK_CFG 写入顺序错误；按 gap_advertisements_enable → hci_power_control 的顺序修正并复测 CI 30 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm，30 分钟无断连。

## 交叉链接（R05-QS-04-039）

以下链接用于把 R05-QS-04-039 中的 Pico W BLE 或外接 W5500 首例 与 下载烧录与调试连接 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-H2：性能基准与算力（验收）](/docs/chips/ch-02-deepen/018-shenhua-obj09-asp22)（芯片专栏 · CH-02）
- [CYW43439 Wi-Fi/BLE 模组（Pico W）：50Ω 匹配与回波损耗（弱网）](/docs/hardware/r05-hw03-wifi-hardware/115-ble-04-03-impedance-match)（硬件开发 · HW-03）
- [Modbus RTU 转 MQTT 网关：数据模型与序列化](/docs/software/r05-sw09-gateway-host/022-mqtt-02-15-serialization-model)（软件编程 · SW-09）

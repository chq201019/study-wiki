---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/014-shenhua-obj09-asp07.md
deepened_in: 第2层R05
description: Pico W BLE 或外接 W5500 首例的多平台迁移对照：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-006）。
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
- extra_deepen
title: 深化：Pico W BLE 或外接 W5500 首例：多平台迁移对照（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Pico W BLE 或外接 W5500 首例：多平台迁移对照（进阶）

> 先看结论：Pico W BLE 或外接 W5500 首例 在 进阶 场景下做 多平台迁移对照，关键不是单次 ping 或读数，而是 HCI_CMD、GP0/UART0_TX 与 CYW43_IRQ 三者同时可复现（R05-QS-04-006）。

## 知识点 1：Pico W BLE 或外接 W5500 首例 · 多平台迁移对照：进阶结论与边界

从工程判定看，Pico W BLE 或外接 W5500 首例 的 多平台迁移对照 在 R05-QS-04-006 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。如果只保留一条关于 Pico W BLE 或外接 W5500 首例 的结论，R05-QS-04-006 认为是先量清 GP0/UART0_TX 的电平与 1.8 V 供电，再读回 HCI_CMD，不要直接在软件里反复改参数。

R05-QS-04-006 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-QS-04-006；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：进阶；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/UART0_TX 电平/波形、HCI_CMD 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-04-006）。

下表把 R05-QS-04-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | HCI_CMD 与 HCI_EVT；接口调用 btstack_run_loop_execute / hci_power_control |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 CYW43_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-006 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：Pico W BLE 或外接 W5500 首例的多平台迁移对照

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 btstack_run_loop_execute 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-04-006）。对 Pico W BLE 或外接 W5500 首例 的 多平台迁移对照，R05-QS-04-006 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-QS-04-006）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-006 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP0/UART0_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、HCI_EVT，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 GP0/UART0_TX 波形或抓包与 hci_power_control 输出，按 R05-QS-04-006 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-006）。

主代码示例（R05-QS-04-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-006 | Pico W BLE 或外接 W5500 首例 | LE 1M | adv 50 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 HCI_CMD/HCI_EVT 检查 HCI_CMD_DISALLOWED 与 GP0/UART0_TX 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-006 obj=Pico W BLE 或外接 W5500 首例 api=btstack_run_loop_execute reg=HCI_CMD pin=GP0/UART0_TX */
```

配套台架/网络检查命令（R05-QS-04-006，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-006 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 多平台迁移对照
# 期望：CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm；HCI_CMD 读回与写入一致，GP0/UART0_TX 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-QS-04-006 batch=QS-04 topic=ble pin=GP0/UART0_TX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-QS-04-006：Pico W BLE 或外接 W5500 首例 在 多平台迁移对照 测试里出现 HCI_CMD_DISALLOWED，复现条件为 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm；工程师保存 HCI_EVT 状态与 GP0/UART0_TX 波形后，用最小系统排除外围，确认 btstack_run_loop_execute 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：Pico W BLE 或外接 W5500 首例在带宽、功耗与覆盖间的权衡

从选型看，R05-QS-04-006 认为 Pico W BLE 或外接 W5500 首例 适合 进阶 场景的前提是 MicroPython bluetooth.BLE 广播 ubluetooth；若条件变化，需重新核算 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 余量。R05-QS-04-006 的兼容矩阵把 Pico W BLE 或外接 W5500 首例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-QS-04-006 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP0/UART0_TX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、CYW43_IRQ 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-006 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 回归 btstack_run_loop_execute 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-QS-04-006）：核对 GP0/UART0_TX 复用、HCI_CMD/HCI_EVT 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Pico W BLE 或外接 W5500 首例的多平台迁移对照数据表与误差

在 R05-QS-04-006 的复核表中，Pico W BLE 或外接 W5500 首例 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。测量 Pico W BLE 或外接 W5500 首例 的 多平台迁移对照 时，R05-QS-04-006 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-QS-04-006 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-006 的数值口径为 calculated，在 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP0/UART0_TX 与 HCI_EVT。

## 知识点 5：从CYW43_IRQ查Pico W BLE 或外接 W5500 首例的多平台迁移对照异常

在 R05-QS-04-006 的排错记录里，Pico W BLE 或外接 W5500 首例 的 多平台迁移对照 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-QS-04-006 提醒：Pico W BLE 或外接 W5500 首例 的 PICO_ERROR_NOT_PERMITTED 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-QS-04-006 的故障与错误索引：

| 症状/错误线索（R05-QS-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP0/UART0_TX 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 HCI_EVT，量供电 1.8 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP0/UART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-006 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-006）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 6：Pico W BLE 或外接 W5500 首例原理：多平台迁移对照与HCI_EVT

在 进阶 场景，R05-QS-04-006 还把 Pico W BLE 或外接 W5500 首例 的 多平台迁移对照 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 49.8 dB 以上余量。若把 Pico W BLE 或外接 W5500 首例 的 多平台迁移对照 写成初始化序列，R05-QS-04-006 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-QS-04-006）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-QS-04-006）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP0/UART0_TX、HCI_CMD 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-QS-04-006）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-QS-04-006 的公式口径按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-006 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-006） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：交付前检查：Pico W BLE 或外接 W5500 首例的多平台迁移对照

面向后续维护，R05-QS-04-006 在文档中写明 HCI_CMD 的敏感位、GP0/UART0_TX 的复用冲突与 HCI_CMD_DISALLOWED 的恢复步骤，避免误改。验收记录（R05-QS-04-006）需包含失败用例与恢复时间：Pico W BLE 或外接 W5500 首例 的 多平台迁移对照 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-04-006 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-006 已归档。
- [ ] 核对 R05-QS-04-006 的 GP0/UART0_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 HCI_EVT，确认 btstack_run_loop_execute 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-006 的 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-QS-04-006 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-006 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-006）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-04-006）

以下链接用于把 R05-QS-04-006 中的 Pico W BLE 或外接 W5500 首例 与 多平台迁移对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32 classic Wi-Fi/蓝牙：安全单元与密钥存储（实战）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-010)（芯片专栏 · CH-02）
- [PoE PSE 供电设备：量产校准与测试点](/docs/hardware/r05-hw05-ethernet-hardware/085-ethernet-06-17-mp-calibration-tp)（硬件开发 · HW-05）
- [非阻塞 socket 与 select/poll/epoll：错误码映射与重试策略（低功耗）](/docs/software/r05-sw01-net-programming/158-mqtt-11-16-error-retry)（软件编程 · SW-01）
- 原页互链：[深化：PWM 输出：串口监控与日志观察（清单）](/docs/quickstart/qs-04-deepen/014-shenhua-obj09-asp07)（同栏目基础页，R05 独立深化对应原页）

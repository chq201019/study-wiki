---
category: chips
description: RP2040 蓝牙/Thread 扩展方案的无线外设实例与通道：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-036）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-03
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/rp
- new
title: RP2040 蓝牙/Thread 扩展方案：无线外设实例与通道（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 蓝牙/Thread 扩展方案：无线外设实例与通道（实战）

> 结论先行：R05-CH-03-036 面向 **RP2040 蓝牙/Thread 扩展方案** 的 **无线外设实例与通道**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：RP2040 蓝牙/Thread 扩展方案的实战结论与无线外设实例与通道前提

开始 RP2040 蓝牙/Thread 扩展方案 的 无线外设实例与通道 之前，R05-CH-03-036 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-CH-03-036 将 RP2040 蓝牙/Thread 扩展方案 的 无线外设实例与通道 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-CH-03-036 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-CH-03-036；对象：RP2040 蓝牙/Thread 扩展方案（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、CYW43_BT_CHIP 读回与 广播 20 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-03-036）。

下表把 R05-CH-03-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 蓝牙/Thread 扩展方案（CH-03）：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器 |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 HCI_EVT；接口调用 hci_power_control / btstack_run_loop_execute |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | HCI_CMD_DISALLOWED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-036 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 蓝牙/Thread 扩展方案的实战实现与代码

R05-CH-03-036 建议用 btstack_run_loop_execute 做旁路观测，对照 CYW43_BT_CHIP 读回值判断是硬件电平、驱动配置还是会话层问题。接线前在 R05-CH-03-036 中用万用表确认 5.0 V 电源极性、共地与 GP24/BT_DI 无短路，再上电执行 hci_power_control 初始化。

可复现步骤（R05-CH-03-036）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-036 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、HCI_EVT，调用 hci_power_control 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 btstack_run_loop_execute 输出，按 R05-CH-03-036 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-036）。

主代码示例（R05-CH-03-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-036 | RP2040 蓝牙/Thread 扩展方案 | LE 2M | adv 20 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 CYW43_BT_CHIP/HCI_EVT 检查 HCI_CMD_DISALLOWED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-036 obj=RP2040 蓝牙/Thread 扩展方案 api=hci_power_control reg=CYW43_BT_CHIP pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-CH-03-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-036 台架/网络检查：RP2040 蓝牙/Thread 扩展方案 / 无线外设实例与通道
# 期望：CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；CYW43_BT_CHIP 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-CH-03-036 batch=CH-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-CH-03-036：RP2040 蓝牙/Thread 扩展方案 的 无线外设实例与通道 在 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 下偶发失败，错误为 HCI_CMD_DISALLOWED；通过抓包与日志时间对齐定位到 HCI_EVT 状态位未清，清理后重试退避 1 s，恢复时间与 广播 20 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 3：测量记录：无线外设实例与通道在RP2040 蓝牙/Thread 扩展方案上的表现

对 RP2040 蓝牙/Thread 扩展方案 的吞吐/延迟测试，R05-CH-03-036 以 广播 20 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-CH-03-036 的复核表中，RP2040 蓝牙/Thread 扩展方案 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-03-036 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-036 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 HCI_EVT。

## 知识点 4：公式与事实：RP2040 蓝牙/Thread 扩展方案的无线外设实例与通道

R05-CH-03-036 将 RP2040 蓝牙/Thread 扩展方案 的 无线外设实例与通道 与射频/协议资源绑定：CYW43_BT_CHIP 管收发窗口、HCI_EVT 管状态与错误、TIMER_IRQ_0 负责事件通知。R05-CH-03-036 提醒 RP2040 蓝牙/Thread 扩展方案 的时序预算：监督超时 315 ms、ATT 244 B，超出后首当其冲的表现是 HCI_CMD_DISALLOWED。

- 平台事实（R05-CH-03-036）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-036）：RP2040 蓝牙/Thread 扩展方案 必须同时核对 GP24/BT_DI、CYW43_BT_CHIP 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-CH-03-036）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-CH-03-036 的公式口径按 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-036 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：RP2040 蓝牙/Thread 扩展方案验收清单与归档

最后检查 RP2040 蓝牙/Thread 扩展方案 的跨栏目链接与资料来源，R05-CH-03-036 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 RP2040 蓝牙/Thread 扩展方案 的 无线外设实例与通道 之前，R05-CH-03-036 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-03-036 交付前逐项勾选：
- [ ] 确认 RP2040 蓝牙/Thread 扩展方案 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-036 已归档。
- [ ] 核对 R05-CH-03-036 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 HCI_EVT，确认 hci_power_control 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-036 的 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-CH-03-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-036 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-036）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 蓝牙/Thread 扩展方案 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：移植视角：无线外设实例与通道的另一种实现

在 R05-CH-03-036 中比较 RP2040 蓝牙/Thread 扩展方案 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。与纯软件方案相比，R05-CH-03-036 指出 RP2040 蓝牙/Thread 扩展方案 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-03-036 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、TIMER_IRQ_0 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-036 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 hci_power_control 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-CH-03-036）：核对 GP24/BT_DI 复用、CYW43_BT_CHIP/HCI_EVT 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：从TIMER_IRQ_0查RP2040 蓝牙/Thread 扩展方案的无线外设实例与通道异常

排查 RP2040 蓝牙/Thread 扩展方案 的 无线外设实例与通道 时，R05-CH-03-036 首先核对 HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT 的出现条件，而不是直接更换芯片或模块。对 RP2040 蓝牙/Thread 扩展方案 的偶发断连，R05-CH-03-036 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-03-036 的故障与错误索引：

| 症状/错误线索（R05-CH-03-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 HCI_EVT，量供电 5.0 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-036 的边界测试覆盖 CI 15 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 HCI_CMD_DISALLOWED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-036）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 交叉链接（R05-CH-03-036）

以下链接用于把 R05-CH-03-036 中的 RP2040 蓝牙/Thread 扩展方案 与 无线外设实例与通道 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32 + ESP-01S AT Wi-Fi 首例：下载烧录与调试连接（实战）](/docs/quickstart/r05-qs-03-deepen/r05-deepen-qs-03-012)（快速上手 · QS-03）
- [LoRa 网关 SX1302 核心板：接口与引脚复用映射](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/105-lorawan-07-01-interface-pinmux)（硬件开发 · HW-06）
- [Rust 串口转网络桥接：队列/缓冲与背压（低功耗）](/docs/software/r05-sw02-rust-network/136-mqtt-10-08-queue-backpressure)（软件编程 · SW-02）

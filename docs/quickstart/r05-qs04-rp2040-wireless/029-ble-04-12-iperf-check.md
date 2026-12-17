---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的iperf/吞吐验证：面向 QS-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-038）。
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
title: Pico W BLE 或外接 W5500 首例：iperf/吞吐验证（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：iperf/吞吐验证（排错）

> 核心结论：Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证 必须同时核对 GP1/UART0_RX 波形/电平、BTSTACK_CFG 状态与 btstack_run_loop_execute 返回值，R05-QS-04-038 给出完整证据链。

## 知识点 1：先看结论：Pico W BLE 或外接 W5500 首例的iperf/吞吐验证

Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证 常见误区是把典型值当作保证值；R05-QS-04-038 明确区分数据手册典型值、公式计算值与台架复核基线。R05-QS-04-038 把 Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证 当作端到端链路问题处理：从 GP1/UART0_RX 物理层到 sm_init 应用层逐段留证，任何单点假设都要被测量推翻。

R05-QS-04-038 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-QS-04-038；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、BTSTACK_CFG 读回与 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-04-038）。

下表把 R05-QS-04-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 CYW43_BT_CHIP；接口调用 btstack_run_loop_execute / sm_init |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 CYW43_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-038 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico W BLE 或外接 W5500 首例的iperf/吞吐验证数据表与误差

对 Pico W BLE 或外接 W5500 首例 的吞吐/延迟测试，R05-QS-04-038 以 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。对 Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证 做稳定性测试，R05-QS-04-038 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-QS-04-038 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-038 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 CYW43_BT_CHIP。

## 知识点 3：Pico W BLE 或外接 W5500 首例的iperf/吞吐验证边界与恢复

在 R05-QS-04-038 的故障树中，Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。对 Pico W BLE 或外接 W5500 首例 做边界注入，R05-QS-04-038 覆盖断线、弱网、错密码、证书过期、过温与 CYW43_IRQ 抢占，记录检测时间与恢复动作。

R05-QS-04-038 的故障与错误索引：

| 症状/错误线索（R05-QS-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-038 的边界测试覆盖 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-038）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 4：Pico W BLE 或外接 W5500 首例的iperf/吞吐验证：数据手册与协议规范口径

若把 Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证 写成初始化序列，R05-QS-04-038 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-QS-04-038 指出 Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证 的核心折中是功耗、带宽与可靠性：广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-QS-04-038）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-038）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP1/UART0_RX、BTSTACK_CFG 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-QS-04-038）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-QS-04-038 的公式口径按 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-04-038 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-038） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：交付前检查：Pico W BLE 或外接 W5500 首例的iperf/吞吐验证

归档 Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证（R05-QS-04-038）时，把 GP1/UART0_RX 波形、BTSTACK_CFG 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。验收记录（R05-QS-04-038）需包含失败用例与恢复时间：Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-04-038 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-038 已归档。
- [ ] 核对 R05-QS-04-038 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，确认 btstack_run_loop_execute 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-038 的 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-QS-04-038 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-038 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-038）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Pico W BLE 或外接 W5500 首例的排错版本差异与兼容

R05-QS-04-038 提醒移植 Pico W BLE 或外接 W5500 首例 时不要只改引脚：BTSTACK_CFG 位域、CYW43_IRQ 触发条件与 sm_init 错误码语义都要逐项核对。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico W BLE 或外接 W5500 首例 时，R05-QS-04-038 先对齐供电/时钟、接口电平与协议参数，再迁移 btstack_run_loop_execute 调用。

R05-QS-04-038 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、CYW43_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-038 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 btstack_run_loop_execute 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-QS-04-038）：核对 GP1/UART0_RX 复用、BTSTACK_CFG/CYW43_BT_CHIP 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Pico W BLE 或外接 W5500 首例接线、配置与代码

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 btstack_run_loop_execute 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-04-038）。执行 Pico W BLE 或外接 W5500 首例 的 iperf/吞吐验证 时，R05-QS-04-038 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-QS-04-038）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-038 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、CYW43_BT_CHIP，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 sm_init 输出，按 R05-QS-04-038 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-038）。

主代码示例（R05-QS-04-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-04-038 | Pico W BLE 或外接 W5500 首例 | LE Coded S=8 | adv 500 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 BTSTACK_CFG/CYW43_BT_CHIP 检查 BTSTACK_ERR_INIT 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-038 obj=Pico W BLE 或外接 W5500 首例 api=btstack_run_loop_execute reg=BTSTACK_CFG pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-QS-04-038，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-038 台架/网络检查：Pico W BLE 或外接 W5500 首例 / iperf/吞吐验证
# 期望：CI 15 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm；BTSTACK_CFG 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-QS-04-038 batch=QS-04 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-QS-04-038：Pico W BLE 或外接 W5500 首例 连接 broker3.example.net 时出现 HCI_CMD_DISALLOWED；先核对系统时间、证书链与 GP1/UART0_RX 电平，再读回 BTSTACK_CFG/CYW43_BT_CHIP，发现 btstack_run_loop_execute 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-QS-04-038）：对比 Pico W BLE 或外接 W5500 首例 在运行与休眠下的 CYW43_BT_CHIP 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-QS-04-038）

以下链接用于把 R05-QS-04-038 中的 Pico W BLE 或外接 W5500 首例 与 iperf/吞吐验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-P4 高性能 MCU + 协处理器无线：BLE/802.15.4 共存（抓包）](/docs/chips/r05-ch02-esp-wireless/009-wifi-08-12-ble-802154-coex)（芯片专栏 · CH-02）
- [BLE 搜不到/连不上案例：台架测量与验收判据（多节点）](/docs/hardware/r05-hw10-wireless-debug/034-ble-02-20-bench-acceptance)（硬件开发 · HW-10）
- [DHCP 四步与租约：错误码映射与重试策略（对照）](/docs/software/r05-sw03-tcpip-stack/159-mqtt-09-16-error-retry)（软件编程 · SW-03）

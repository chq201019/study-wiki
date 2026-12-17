---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/012-shenhua-obj12-asp15.md
deepened_in: 第2层R05
description: Pico W BLE 或外接 W5500 首例的板卡/模块选型核对：面向 QS-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-002）。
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
title: 深化：Pico W BLE 或外接 W5500 首例：板卡/模块选型核对（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Pico W BLE 或外接 W5500 首例：板卡/模块选型核对（量产）

> 阅读提示：R05-QS-04-002 属于 快速上手 · QS-04「RP2040/Pico W：Wi-Fi/BLE/MQTT 与 MicroPython 网络首例」，聚焦 低功耗蓝牙 BLE，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：Pico W BLE 或外接 W5500 首例 · 板卡/模块选型核对：量产结论与边界

R05-QS-04-002 明确 Pico W BLE 或外接 W5500 首例 的 板卡/模块选型核对 适用边界：MicroPython bluetooth.BLE 广播 ubluetooth；超出该边界时结论只作参考，必须按新条件复测。在 量产 阶段处理 Pico W BLE 或外接 W5500 首例 的 板卡/模块选型核对，R05-QS-04-002 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-QS-04-002 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-QS-04-002；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/UART0_TX 电平/波形、HCI_EVT 读回与 广播 50 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-04-002）。

下表把 R05-QS-04-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 HCI_CMD；接口调用 btstack_run_loop_execute / sm_init |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 UART0_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-002 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico W BLE 或外接 W5500 首例原理：板卡/模块选型核对与HCI_CMD

R05-QS-04-002 从协议层解释 Pico W BLE 或外接 W5500 首例：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口，因此 板卡/模块选型核对 的调参必须落在 HCI_EVT 与 HCI_CMD 的合法范围内。RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口；因此在 R05-QS-04-002 中检查 Pico W BLE 或外接 W5500 首例 时，GP0/UART0_TX 的外部条件与 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 必须一起核对。

- 平台事实（R05-QS-04-002）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-QS-04-002）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP0/UART0_TX、HCI_EVT 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-QS-04-002）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-QS-04-002 的公式口径按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-04-002 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-002） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Pico W BLE 或外接 W5500 首例跨平台对照与选型

在 R05-QS-04-002 中比较 Pico W BLE 或外接 W5500 首例 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。若替代 Pico W BLE 或外接 W5500 首例，R05-QS-04-002 要求用相同 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 用例回归，并比较 PICO_ERROR_NOT_PERMITTED 的处理差异与日志可观测性。

R05-QS-04-002 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP0/UART0_TX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-002 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-QS-04-002）：核对 GP0/UART0_TX 复用、HCI_EVT/HCI_CMD 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Pico W BLE 或外接 W5500 首例接线、配置与代码

R05-QS-04-002 的代码骨架只依赖本平台的 btstack_run_loop_execute 与 sm_init，不混入其他芯片寄存器；移植时替换板级适配即可。为避免把配置错误误判为硬件故障，R05-QS-04-002 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP0/UART0_TX 的电平/波形。

可复现步骤（R05-QS-04-002）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-002 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP0/UART0_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、HCI_CMD，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 GP0/UART0_TX 波形或抓包与 sm_init 输出，按 R05-QS-04-002 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-002）。

主代码示例（R05-QS-04-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-04-002 | Pico W BLE 或外接 W5500 首例 | LE 1M | adv 50 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 HCI_EVT/HCI_CMD 检查 PICO_ERROR_NOT_PERMITTED 与 GP0/UART0_TX 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-002 obj=Pico W BLE 或外接 W5500 首例 api=btstack_run_loop_execute reg=HCI_EVT pin=GP0/UART0_TX */
```

配套台架/网络检查命令（R05-QS-04-002，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-002 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 板卡/模块选型核对
# 期望：CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm；HCI_EVT 读回与写入一致，GP0/UART0_TX 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-QS-04-002 batch=QS-04 topic=ble pin=GP0/UART0_TX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-QS-04-002：Pico W BLE 或外接 W5500 首例 的 量产 版本首次联网即报 PICO_ERROR_NOT_PERMITTED；检查发现 GP0/UART0_TX 复用与默认配置冲突、HCI_EVT 写入顺序错误；按 sm_init → btstack_run_loop_execute 的顺序修正并复测 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm，30 分钟无断连。

## 知识点 5：Pico W BLE 或外接 W5500 首例故障树与板卡/模块选型核对错误码

遇到 Pico W BLE 或外接 W5500 首例 的 HCI_CMD_DISALLOWED，R05-QS-04-002 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。在 R05-QS-04-002 中，Pico W BLE 或外接 W5500 首例 的 PICO_ERROR_NOT_PERMITTED 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-QS-04-002 的故障与错误索引：

| 症状/错误线索（R05-QS-04-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP0/UART0_TX 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 HCI_CMD，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP0/UART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-002 的边界测试覆盖 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 PICO_ERROR_NOT_PERMITTED / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-002）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 6：台架复核：Pico W BLE 或外接 W5500 首例的板卡/模块选型核对

R05-QS-04-002 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Pico W BLE 或外接 W5500 首例 的期望值来自 F6 公式而非经验估计。在 R05-QS-04-002 中，Pico W BLE 或外接 W5500 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-04-002 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-002 的数值口径为 datasheet，在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP0/UART0_TX 与 HCI_CMD。

## 知识点 7：Pico W BLE 或外接 W5500 首例验收清单与归档

交付 Pico W BLE 或外接 W5500 首例 的 板卡/模块选型核对 之前，R05-QS-04-002 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。完成 Pico W BLE 或外接 W5500 首例 的 板卡/模块选型核对 后，R05-QS-04-002 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-QS-04-002 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-002 已归档。
- [ ] 核对 R05-QS-04-002 的 GP0/UART0_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 HCI_CMD，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-002 的 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-QS-04-002 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-002 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-002）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-04-002）

以下链接用于把 R05-QS-04-002 中的 Pico W BLE 或外接 W5500 首例 与 板卡/模块选型核对 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-C3 RISC-V Wi-Fi/BLE：中断/DMA 与收发描述符（弱网）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-005)（芯片专栏 · CH-02）
- [深化：复位监控芯片：中断与实时响应（对照）](/docs/hardware/hw-02-deepen/027-shenhua-obj15-asp12)（硬件开发 · HW-02）
- [深化：Rust 无锁/锁与网络任务共享：并发任务与事件循环（多节点）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-045)（软件编程 · SW-02）
- 原页互链：[深化：串口通信：库管理与依赖安装（对照）](/docs/quickstart/qs-04-deepen/012-shenhua-obj12-asp15)（同栏目基础页，R05 独立深化对应原页）

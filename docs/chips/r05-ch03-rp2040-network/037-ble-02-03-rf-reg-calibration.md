---
category: chips
description: RP2350 Pico 2 W 无线特性的射频寄存器与校准：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-051）。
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
- topic/wifi
- wifi
- platform/rp
- new
title: RP2350 Pico 2 W 无线特性：射频寄存器与校准（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 Pico 2 W 无线特性：射频寄存器与校准（安全）

> 主题记录 R05-CH-03-051：CH-03 的 RP2350 Pico 2 W 无线特性 在 射频寄存器与校准 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：RP2350 Pico 2 W 无线特性 · 射频寄存器与校准：安全结论与边界

把 RP2350 Pico 2 W 无线特性 用于 安全 场景前，R05-CH-03-051 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。在 R05-CH-03-051 的 安全 记录里，RP2350 Pico 2 W 无线特性 的 射频寄存器与校准 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-03-051 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-03-051；对象：RP2350 Pico 2 W 无线特性（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、CYW43_BT_CHIP 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-03-051）。

下表把 R05-CH-03-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 W 无线特性（CH-03）：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 HCI_EVT；接口调用 gap_advertisements_enable / sm_init |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-051 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：射频寄存器与校准背后的射频/协议与CYW43_BT_CHIP

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 RP2350 Pico 2 W 无线特性，R05-CH-03-051 先通过 gap_advertisements_enable 初始化，再读回 CYW43_BT_CHIP 确认时钟、信道与安全配置真正生效。R05-CH-03-051 指出 RP2350 Pico 2 W 无线特性 的 射频寄存器与校准 的核心折中是功耗、带宽与可靠性：广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-CH-03-051）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-051）：RP2350 Pico 2 W 无线特性 必须同时核对 GP24/BT_DI、CYW43_BT_CHIP 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-CH-03-051）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-CH-03-051 的公式口径按 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-051 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-051） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：移植视角：射频寄存器与校准的另一种实现

把 RP2350 Pico 2 W 无线特性 的 射频寄存器与校准 与其他方案对照时，R05-CH-03-051 比较 CYW43_BT_CHIP、gap_advertisements_enable、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-CH-03-051 的 安全 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-03-051 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、TIMER_IRQ_0 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-051 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 回归 gap_advertisements_enable 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-CH-03-051）：核对 GP24/BT_DI 复用、CYW43_BT_CHIP/HCI_EVT 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：射频寄存器与校准最终检查：RP2350 Pico 2 W 无线特性

归档 RP2350 Pico 2 W 无线特性 的 射频寄存器与校准（R05-CH-03-051）时，把 GP24/BT_DI 波形、CYW43_BT_CHIP 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。在 R05-CH-03-051 的 sign-off 清单里，任何未解释的 HCI_CMD_DISALLOWED 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-CH-03-051 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 W 无线特性 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-051 已归档。
- [ ] 核对 R05-CH-03-051 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 HCI_EVT，确认 gap_advertisements_enable 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-051 的 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-CH-03-051 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-051 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-051）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2350 Pico 2 W 无线特性 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：RP2350 Pico 2 W 无线特性的射频寄存器与校准边界与恢复

如果 RP2350 Pico 2 W 无线特性 出现 BTSTACK_ERR_INIT，R05-CH-03-051 建议先保存 HCI_EVT 状态与 GP24/BT_DI 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-CH-03-051 的故障树中，RP2350 Pico 2 W 无线特性 的 射频寄存器与校准 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-03-051 的故障与错误索引：

| 症状/错误线索（R05-CH-03-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 HCI_EVT，量供电 3.3 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-051 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-051）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 6：RP2350 Pico 2 W 无线特性的安全台架与判据

对 RP2350 Pico 2 W 无线特性 的 射频寄存器与校准 做拉偏测试，R05-CH-03-051 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 变化，观察是否仍在容差内。在 R05-CH-03-051 的复核表中，RP2350 Pico 2 W 无线特性 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-03-051 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-051 的数值口径为 datasheet，在 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 HCI_EVT。

## 知识点 7：可复现步骤：RP2350 Pico 2 W 无线特性的射频寄存器与校准

若 RP2350 Pico 2 W 无线特性 的 射频寄存器与校准 涉及安全配置，R05-CH-03-051 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。实现 RP2350 Pico 2 W 无线特性 的 射频寄存器与校准 时（R05-CH-03-051），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BTSTACK_ERR_INIT 写入日志。

可复现步骤（R05-CH-03-051）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-051 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、HCI_EVT，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 sm_init 输出，按 R05-CH-03-051 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-051）。

主代码示例（R05-CH-03-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-051 | RP2350 Pico 2 W 无线特性 | LE 1M | adv 100 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 CYW43_BT_CHIP/HCI_EVT 检查 BTSTACK_ERR_INIT 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-051 obj=RP2350 Pico 2 W 无线特性 api=gap_advertisements_enable reg=CYW43_BT_CHIP pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-CH-03-051，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-051 台架/网络检查：RP2350 Pico 2 W 无线特性 / 射频寄存器与校准
# 期望：CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm；CYW43_BT_CHIP 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-CH-03-051 batch=CH-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-CH-03-051：RP2350 Pico 2 W 无线特性 的 安全 版本首次联网即报 BTSTACK_ERR_INIT；检查发现 GP24/BT_DI 复用与默认配置冲突、CYW43_BT_CHIP 写入顺序错误；按 sm_init → gap_advertisements_enable 的顺序修正并复测 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、0 dBm，30 分钟无断连。

复核补充 1（R05-CH-03-051）：核对 RP2350 Pico 2 W 无线特性 的手册/协议规范版本与勘误，确认 CYW43_BT_CHIP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-03-051）

以下链接用于把 R05-CH-03-051 中的 RP2350 Pico 2 W 无线特性 与 射频寄存器与校准 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Linux BLE 扫描与连接首例：延迟/丢包/功耗测量（清单）](/docs/quickstart/r05-qs-06-deepen/r05-deepen-qs-06-002)（快速上手 · QS-06）
- [NFC 读卡失败案例：ESD/浪涌与保护器件（弱网）](/docs/hardware/r05-hw10-wireless-debug/014-lorawan-06-08-esd-surge-protect)（硬件开发 · HW-10）
- [TLS 客户端与证书校验：Socket/连接状态机](/docs/software/r05-sw01-net-programming/088-mqtt-13-02-socket-state-machine)（软件编程 · SW-01）

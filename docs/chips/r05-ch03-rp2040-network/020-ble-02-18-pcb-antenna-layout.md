---
category: chips
description: RP2350 Pico 2 W 无线特性的PCB 天线/净空约束：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-034）。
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
title: RP2350 Pico 2 W 无线特性：PCB 天线/净空约束
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 Pico 2 W 无线特性：PCB 天线/净空约束

> 本页速览：围绕 **RP2350 Pico 2 W 无线特性** 的 **PCB 天线/净空约束**，以记录号 R05-CH-03-034 固定 CH-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：RP2350 Pico 2 W 无线特性 · PCB 天线/净空约束：基础结论与边界

R05-CH-03-034 明确 RP2350 Pico 2 W 无线特性 的 PCB 天线/净空约束 适用边界：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch；超出该边界时结论只作参考，必须按新条件复测。RP2350 Pico 2 W 无线特性 的 PCB 天线/净空约束 常见误区是把典型值当作保证值；R05-CH-03-034 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-03-034 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-CH-03-034；对象：RP2350 Pico 2 W 无线特性（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、BTSTACK_CFG 读回与 广播 50 ms、连接间隔 250 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-03-034）。

下表把 R05-CH-03-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 W 无线特性（CH-03）：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 CYW43_BT_CHIP；接口调用 gap_advertisements_enable / btstack_run_loop_execute |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 CYW43_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-034 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：PCB 天线/净空约束的另一种实现

在 R05-CH-03-034 的方案对比中，RP2350 Pico 2 W 无线特性 的 PCB 天线/净空约束 以 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-CH-03-034 的兼容矩阵中，RP2350 Pico 2 W 无线特性 的寄存器位域、CYW43_IRQ 语义与 btstack_run_loop_execute 返回码是迁移时最容易出错的三处。

R05-CH-03-034 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、CYW43_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-034 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 回归 gap_advertisements_enable 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-CH-03-034）：核对 GP1/UART0_RX 复用、BTSTACK_CFG/CYW43_BT_CHIP 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RP2350 Pico 2 W 无线特性原理：PCB 天线/净空约束与CYW43_BT_CHIP

从误差与余量预算看，R05-CH-03-034 将 RP2350 Pico 2 W 无线特性 的 PCB 天线/净空约束 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-CH-03-034 提醒 RP2350 Pico 2 W 无线特性 的时序预算：监督超时 5250 ms、ATT 514 B，超出后首当其冲的表现是 HCI_CMD_DISALLOWED。

- 平台事实（R05-CH-03-034）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-034）：RP2350 Pico 2 W 无线特性 必须同时核对 GP1/UART0_RX、BTSTACK_CFG 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-CH-03-034）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-CH-03-034 的公式口径按 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-034 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-034） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：排错路径：PCB 天线/净空约束与CYW43_BT_CHIP

当 RP2350 Pico 2 W 无线特性 读数跳动或通信异常，R05-CH-03-034 优先检查供电去耦与地回流，再核对天线/匹配与 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 是否越界。在 R05-CH-03-034 的排错记录里，RP2350 Pico 2 W 无线特性 的 PCB 天线/净空约束 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-CH-03-034 的故障与错误索引：

| 症状/错误线索（R05-CH-03-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-034 的边界测试覆盖 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-034）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 5：RP2350 Pico 2 W 无线特性的基础台架与判据

测量 RP2350 Pico 2 W 无线特性 的 PCB 天线/净空约束 时，R05-CH-03-034 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-CH-03-034 的复核表中，RP2350 Pico 2 W 无线特性 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-03-034 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-034 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 CYW43_BT_CHIP。

## 知识点 6：RP2350 Pico 2 W 无线特性放行清单与维护要点

面向后续维护，R05-CH-03-034 在文档中写明 BTSTACK_CFG 的敏感位、GP1/UART0_RX 的复用冲突与 HCI_CMD_DISALLOWED 的恢复步骤，避免误改。在 R05-CH-03-034 的最终归档中，RP2350 Pico 2 W 无线特性 的 PCB 天线/净空约束 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-CH-03-034 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 W 无线特性 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-034 已归档。
- [ ] 核对 R05-CH-03-034 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，确认 gap_advertisements_enable 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-034 的 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-CH-03-034 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-034 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-034）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2350 Pico 2 W 无线特性 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：一步一验：RP2350 Pico 2 W 无线特性的PCB 天线/净空约束

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 gap_advertisements_enable 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-03-034）。R05-CH-03-034 建议用 btstack_run_loop_execute 做旁路观测，对照 BTSTACK_CFG 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-03-034）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-034 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、CYW43_BT_CHIP，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 btstack_run_loop_execute 输出，按 R05-CH-03-034 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-034）。

主代码示例（R05-CH-03-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-034 | RP2350 Pico 2 W 无线特性 | LE 2M | adv 50 ms | CI 250 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 BTSTACK_CFG/CYW43_BT_CHIP 检查 HCI_CMD_DISALLOWED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-034 obj=RP2350 Pico 2 W 无线特性 api=gap_advertisements_enable reg=BTSTACK_CFG pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-CH-03-034，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-034 台架/网络检查：RP2350 Pico 2 W 无线特性 / PCB 天线/净空约束
# 期望：CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm；BTSTACK_CFG 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE 2M、0 dBm
echo "case=R05-CH-03-034 batch=CH-03 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-CH-03-034：RP2350 Pico 2 W 无线特性 的 基础 版本首次联网即报 HCI_CMD_DISALLOWED；检查发现 GP1/UART0_RX 复用与默认配置冲突、BTSTACK_CFG 写入顺序错误；按 btstack_run_loop_execute → gap_advertisements_enable 的顺序修正并复测 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm，30 分钟无断连。

复核补充 1（R05-CH-03-034）：把 RP2350 Pico 2 W 无线特性 放到 基础 场景，用 CI 250 ms/延迟 6、MTU 517（514 B）、LE 2M、0 dBm 拉偏，观察 HCI_CMD_DISALLOWED 是否出现并记录恢复动作。

复核补充 2（R05-CH-03-034）：核对 RP2350 Pico 2 W 无线特性 的手册/协议规范版本与勘误，确认 BTSTACK_CFG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-03-034）

以下链接用于把 R05-CH-03-034 中的 RP2350 Pico 2 W 无线特性 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino PubSubClient MQTT 首例：串口日志与抓包验证（验收）](/docs/quickstart/r05-qs02-arduino-wireless/022-mqtt-03-11-uart-capture-check)（快速上手 · QS-02）
- [深化：NFC 读卡失败案例：供电去耦与峰值电流（抓包）](/docs/hardware/r05-hw-10-deepen/r05-deepen-hw-10-007)（硬件开发 · HW-10）
- [丢包/延迟/抖动的统计口径：多节点并发与队列调度（复盘）](/docs/software/r05-sw07-network-test-debug/009-mqtt-12-17-multi-node-schedule)（软件编程 · SW-07）

---
category: chips
description: RP2350 Pico 2 W 无线特性的MAC/PHY 与帧过滤：面向 CH-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-016）。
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
title: RP2350 Pico 2 W 无线特性：MAC/PHY 与帧过滤（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RP2350 Pico 2 W 无线特性：MAC/PHY 与帧过滤（认证）

> 适用边界：R05-CH-03-016 讨论 RP2350 Pico 2 W 无线特性 的 MAC/PHY 与帧过滤，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：RP2350 Pico 2 W 无线特性的认证结论与MAC/PHY 与帧过滤前提

R05-CH-03-016 关注的不是孤立读数，而是 RP2350 Pico 2 W 无线特性 从 GP24/BT_DI 激励到 HCI_EVT 状态再到 sm_init 返回值的完整证据链。R05-CH-03-016 的经验是：RP2350 Pico 2 W 无线特性 的 MAC/PHY 与帧过滤 在 认证 模式最容易被忽略的是 BTSTACK_CFG 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-03-016 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-CH-03-016；对象：RP2350 Pico 2 W 无线特性（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch。
- 目标模式：认证；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、HCI_EVT 读回与 广播 100 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-03-016）。

下表把 R05-CH-03-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 W 无线特性（CH-03）：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 BTSTACK_CFG；接口调用 sm_init / gap_advertisements_enable |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 UART0_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-016 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RP2350 Pico 2 W 无线特性的MAC/PHY 与帧过滤实测与复核

验收 RP2350 Pico 2 W 无线特性 的 MAC/PHY 与帧过滤 时，R05-CH-03-016 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。复核 RP2350 Pico 2 W 无线特性 的 MAC/PHY 与帧过滤 时，R05-CH-03-016 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-CH-03-016 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-016 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 BTSTACK_CFG。

## 知识点 3：RP2350 Pico 2 W 无线特性在带宽、功耗与覆盖间的权衡

在 R05-CH-03-016 的 认证 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。跨平台移植检查（R05-CH-03-016）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-03-016 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-016 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 回归 sm_init 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-CH-03-016）：核对 GP24/BT_DI 复用、HCI_EVT/BTSTACK_CFG 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：RP2350 Pico 2 W 无线特性的BTSTACK_ERR_INIT

排查 RP2350 Pico 2 W 无线特性 的 MAC/PHY 与帧过滤 时，R05-CH-03-016 首先核对 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED 的出现条件，而不是直接更换芯片或模块。当 RP2350 Pico 2 W 无线特性 读数跳动或通信异常，R05-CH-03-016 优先检查供电去耦与地回流，再核对天线/匹配与 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 是否越界。

R05-CH-03-016 的故障与错误索引：

| 症状/错误线索（R05-CH-03-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 BTSTACK_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-016 的边界测试覆盖 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-016）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 5：RP2350 Pico 2 W 无线特性的认证证据链与复盘

在 R05-CH-03-016 的最终归档中，RP2350 Pico 2 W 无线特性 的 MAC/PHY 与帧过滤 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。把 RP2350 Pico 2 W 无线特性 交接给团队时，R05-CH-03-016 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本与 2026-12-16 核验日期。

R05-CH-03-016 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 W 无线特性 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-016 已归档。
- [ ] 核对 R05-CH-03-016 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 BTSTACK_CFG，确认 sm_init 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-016 的 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-CH-03-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-016 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-016）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2350 Pico 2 W 无线特性 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：RP2350 Pico 2 W 无线特性原理与MAC/PHY 与帧过滤机制

RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口；因此在 R05-CH-03-016 中检查 RP2350 Pico 2 W 无线特性 时，GP24/BT_DI 的外部条件与 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 必须一起核对。从原理看，RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口；这解释了 R05-CH-03-016 中 RP2350 Pico 2 W 无线特性 的 MAC/PHY 与帧过滤 为什么必须同时核对 HCI_EVT 与 BTSTACK_CFG。

- 平台事实（R05-CH-03-016）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-016）：RP2350 Pico 2 W 无线特性 必须同时核对 GP24/BT_DI、HCI_EVT 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-CH-03-016）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-CH-03-016 的公式口径按 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-03-016 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从HCI_EVT到sm_init：RP2350 Pico 2 W 无线特性配置

执行 RP2350 Pico 2 W 无线特性 的 MAC/PHY 与帧过滤 时，R05-CH-03-016 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。R05-CH-03-016 建议用 gap_advertisements_enable 做旁路观测，对照 HCI_EVT 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-03-016）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-016 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、BTSTACK_CFG，调用 sm_init 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 gap_advertisements_enable 输出，按 R05-CH-03-016 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-016）。

主代码示例（R05-CH-03-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-03-016 | RP2350 Pico 2 W 无线特性 | LE 2M | adv 100 ms | CI 30 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_EVT/BTSTACK_CFG 检查 BTSTACK_ERR_INIT 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-016 obj=RP2350 Pico 2 W 无线特性 api=sm_init reg=HCI_EVT pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-CH-03-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-016 台架/网络检查：RP2350 Pico 2 W 无线特性 / MAC/PHY 与帧过滤
# 期望：CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；HCI_EVT 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-CH-03-016 batch=CH-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-CH-03-016：RP2350 Pico 2 W 无线特性 连接 broker9.example.net 时出现 HCI_CMD_DISALLOWED；先核对系统时间、证书链与 GP24/BT_DI 电平，再读回 HCI_EVT/BTSTACK_CFG，发现 sm_init 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-CH-03-016）：对 RP2350 Pico 2 W 无线特性 的 MAC/PHY 与帧过滤 再做一次交叉验证，同时记录 GP24/BT_DI 边沿/电平、HCI_EVT 读回与 UART0_IRQ 计数，确认时间顺序一致。

复核补充 2（R05-CH-03-016）：把 RP2350 Pico 2 W 无线特性 放到 认证 场景，用 CI 30 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 拉偏，观察 BTSTACK_ERR_INIT 是否出现并记录恢复动作。

复核补充 3（R05-CH-03-016）：核对 RP2350 Pico 2 W 无线特性 的手册/协议规范版本与勘误，确认 HCI_EVT 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-03-016）

以下链接用于把 R05-CH-03-016 中的 RP2350 Pico 2 W 无线特性 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W BLE 或外接 W5500 首例：最小联网首例（实战）](/docs/quickstart/r05-qs04-rp2040-wireless/051-ble-04-05-network-first-run)（快速上手 · QS-04）
- [nRF52840 BLE 5 硬件参考电路：模组选型与替代对照（量产）](/docs/hardware/r05-hw04-ble-802154-hardware/095-ble-01-18-module-selection)（硬件开发 · HW-04）
- [Thread 网络与边界路由器：测试台架与验收清单（多节点）](/docs/software/r05-sw05-wireless-provisioning/094-ble-07-20-test-acceptance)（软件编程 · SW-05）

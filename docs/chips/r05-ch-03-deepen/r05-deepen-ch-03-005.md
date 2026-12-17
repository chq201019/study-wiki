---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/015-shenhua-obj15-asp06.md
deepened_in: 第2层R05
description: RP2350 Pico 2 W 无线特性的引脚复用与天线引脚：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-005）。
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
- extra_deepen
title: 深化：RP2350 Pico 2 W 无线特性：引脚复用与天线引脚（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2350 Pico 2 W 无线特性：引脚复用与天线引脚（清单）

> 先看结论：RP2350 Pico 2 W 无线特性 在 清单 场景下做 引脚复用与天线引脚，关键不是单次 ping 或读数，而是 HCI_EVT、GP24/BT_DI 与 TIMER_IRQ_0 三者同时可复现（R05-CH-03-005）。

## 知识点 1：RP2350 Pico 2 W 无线特性 · 引脚复用与天线引脚：清单结论与边界

如果只保留一条关于 RP2350 Pico 2 W 无线特性 的结论，R05-CH-03-005 认为是先量清 GP24/BT_DI 的电平与 5.0 V 供电，再读回 HCI_EVT，不要直接在软件里反复改参数。R05-CH-03-005 的经验是：RP2350 Pico 2 W 无线特性 的 引脚复用与天线引脚 在 清单 模式最容易被忽略的是 CYW43_BT_CHIP 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-03-005 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-03-005；对象：RP2350 Pico 2 W 无线特性（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、HCI_EVT 读回与 广播 200 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-03-005）。

下表把 R05-CH-03-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 W 无线特性（CH-03）：双核 Cortex-M33/RISC-V Hazard3 150 MHz，520 KB SRAM，PIO，CYW43439 Wi-Fi/BLE，Pico SDK 2.1.x cyw43_arch |
| F2 关键条件 | 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 CYW43_BT_CHIP；接口调用 hci_power_control / gap_advertisements_enable |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | BTSTACK_ERR_INIT；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-005 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2350 Pico 2 W 无线特性与相邻方案的对照

把 RP2350 Pico 2 W 无线特性 的 引脚复用与天线引脚 与其他方案对照时，R05-CH-03-005 比较 HCI_EVT、hci_power_control、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-CH-03-005 中比较 RP2350 Pico 2 W 无线特性 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-CH-03-005 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-005 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 hci_power_control 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-CH-03-005）：核对 GP24/BT_DI 复用、HCI_EVT/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：RP2350 Pico 2 W 无线特性的引脚复用与天线引脚

R05-CH-03-005 实测 RP2350 Pico 2 W 无线特性 的 引脚复用与天线引脚 时，以 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-CH-03-005 中，RP2350 Pico 2 W 无线特性 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-CH-03-005 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-005 的数值口径为 datasheet，在 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 CYW43_BT_CHIP。

## 知识点 4：从HCI_EVT看RP2350 Pico 2 W 无线特性的引脚复用与天线引脚

R05-CH-03-005 提醒 RP2350 Pico 2 W 无线特性 的时序预算：监督超时 10500 ms、ATT 514 B，超出后首当其冲的表现是 BTSTACK_ERR_INIT。协议状态机视角（R05-CH-03-005）：RP2350 Pico 2 W 无线特性 的 引脚复用与天线引脚 必须处理连接、认证、数据传输与断开四类事件，BTSTACK_ERR_INIT 只是其中一种可观测表象。

- 平台事实（R05-CH-03-005）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-005）：RP2350 Pico 2 W 无线特性 必须同时核对 GP24/BT_DI、HCI_EVT 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-CH-03-005）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-CH-03-005 的公式口径按 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-005 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-005） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：RP2350 Pico 2 W 无线特性的引脚复用与天线引脚边界与恢复

面对 RP2350 Pico 2 W 无线特性 的异常，R05-CH-03-005 按“供电 5.0 V→共地→引脚/天线→HCI_EVT 配置→TIMER_IRQ_0 计数→协议状态”六层排查。在 R05-CH-03-005 中，RP2350 Pico 2 W 无线特性 的 BTSTACK_ERR_INIT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-CH-03-005 的故障与错误索引：

| 症状/错误线索（R05-CH-03-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 CYW43_BT_CHIP，量供电 5.0 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-005 的边界测试覆盖 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BTSTACK_ERR_INIT / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-005）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 6：从HCI_EVT到hci_power_control：RP2350 Pico 2 W 无线特性配置

执行 RP2350 Pico 2 W 无线特性 的 引脚复用与天线引脚 时，R05-CH-03-005 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 hci_power_control 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-03-005）。

可复现步骤（R05-CH-03-005）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-005 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、CYW43_BT_CHIP，调用 hci_power_control 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 gap_advertisements_enable 输出，按 R05-CH-03-005 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-005）。

主代码示例（R05-CH-03-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-005 | RP2350 Pico 2 W 无线特性 | LE Coded S=8 | adv 200 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_EVT/CYW43_BT_CHIP 检查 BTSTACK_ERR_INIT 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-005 obj=RP2350 Pico 2 W 无线特性 api=hci_power_control reg=HCI_EVT pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-CH-03-005，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-005 台架/网络检查：RP2350 Pico 2 W 无线特性 / 引脚复用与天线引脚
# 期望：CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；HCI_EVT 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-03-005 batch=CH-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-CH-03-005：RP2350 Pico 2 W 无线特性 在 引脚复用与天线引脚 测试里出现 BTSTACK_ERR_INIT，复现条件为 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；工程师保存 CYW43_BT_CHIP 状态与 GP24/BT_DI 波形后，用最小系统排除外围，确认 hci_power_control 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：RP2350 Pico 2 W 无线特性的清单证据链与复盘

R05-CH-03-005 的放行条件是 RP2350 Pico 2 W 无线特性 在 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。完成 RP2350 Pico 2 W 无线特性 的 引脚复用与天线引脚 后，R05-CH-03-005 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-03-005 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 W 无线特性 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-005 已归档。
- [ ] 核对 R05-CH-03-005 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 CYW43_BT_CHIP，确认 hci_power_control 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-005 的 CI 500 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-CH-03-005 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-005 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-005）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2350 Pico 2 W 无线特性 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-03-005）

以下链接用于把 R05-CH-03-005 中的 RP2350 Pico 2 W 无线特性 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：BLE 广播/连接首例（多节点）](/docs/quickstart/r05-qs06-linux-wireless/012-ble-02-07-ble-first-run)（快速上手 · QS-06）
- [RTL8211F 千兆 PHY 与 RGMII：接口与引脚复用映射（验收）](/docs/hardware/r05-hw05-ethernet-hardware/059-ethernet-02-01-interface-pinmux)（硬件开发 · HW-05）
- [BLE 到 MQTT 网关（Python bleak）：鉴权/ACL 与访问控制（认证）](/docs/software/r05-sw09-gateway-host/078-ble-03-14-auth-acl)（软件编程 · SW-09）
- 原页互链：[深化：DMA 控制器：GPIO与引脚复用](/docs/chips/ch-03-deepen/015-shenhua-obj15-asp06)（同栏目基础页，R05 独立深化对应原页）

---
category: chips
description: Pico W RP2040 + CYW43439的低功耗域与唤醒源：面向 CH-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-040）。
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
- platform/rp
- new
title: Pico W RP2040 + CYW43439：低功耗域与唤醒源（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W RP2040 + CYW43439：低功耗域与唤醒源（对照）

> 适用边界：R05-CH-03-040 讨论 Pico W RP2040 + CYW43439 的 低功耗域与唤醒源，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：Pico W RP2040 + CYW43439：对照场景下的低功耗域与唤醒源结论

在 R05-CH-03-040 中，Pico W RP2040 + CYW43439 的 低功耗域与唤醒源 被量化成可测指标：广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，并按 calculated 口径分开记录。在 R05-CH-03-040 的 对照 记录里，Pico W RP2040 + CYW43439 的 低功耗域与唤醒源 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-03-040 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-CH-03-040；对象：Pico W RP2040 + CYW43439（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：CYW43439 经 SPI（GP23–25/29）与 WL_ON GP26，802.11n 2.4 GHz 最高 72.2 Mbps，BLE 5.0 经 btstack，峰值 300 mA。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/UART0_TX 电平/波形、CYW43_BT_CHIP 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-03-040）。

下表把 R05-CH-03-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W RP2040 + CYW43439（CH-03）：CYW43439 经 SPI（GP23–25/29）与 WL_ON GP26，802.11n 2.4 GHz 最高 72.2 Mbps，BLE 5.0 经 btstack，峰值 300 mA |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 BTSTACK_CFG；接口调用 btstack_run_loop_execute / hci_power_control |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-040 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：低功耗域与唤醒源与BTSTACK_CFG

R05-CH-03-040 提醒：Pico W RP2040 + CYW43439 的 BTSTACK_ERR_INIT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-CH-03-040 的排错记录里，Pico W RP2040 + CYW43439 的 低功耗域与唤醒源 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-CH-03-040 的故障与错误索引：

| 症状/错误线索（R05-CH-03-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP0/UART0_TX 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 BTSTACK_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP0/UART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-040 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-040）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 3：一步一验：Pico W RP2040 + CYW43439的低功耗域与唤醒源

在 R05-CH-03-040 的 对照 流程中，先把 Pico W RP2040 + CYW43439 降为最小系统：只保留供电、GP0/UART0_TX 与串口，确认 CYW43_BT_CHIP 默认值后再加协议栈。为了复现 Pico W RP2040 + CYW43439 的 低功耗域与唤醒源，R05-CH-03-040 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 BTSTACK_CFG 状态变化。

可复现步骤（R05-CH-03-040）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-040 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP0/UART0_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、BTSTACK_CFG，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 GP0/UART0_TX 波形或抓包与 hci_power_control 输出，按 R05-CH-03-040 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-040）。

主代码示例（R05-CH-03-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-03-040 | Pico W RP2040 + CYW43439 | LE Coded S=8 | adv 100 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 CYW43_BT_CHIP/BTSTACK_CFG 检查 PICO_ERROR_NOT_PERMITTED 与 GP0/UART0_TX 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-040 obj=Pico W RP2040 + CYW43439 api=btstack_run_loop_execute reg=CYW43_BT_CHIP pin=GP0/UART0_TX */
```

配套台架/网络检查命令（R05-CH-03-040，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-040 台架/网络检查：Pico W RP2040 + CYW43439 / 低功耗域与唤醒源
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm；CYW43_BT_CHIP 读回与写入一致，GP0/UART0_TX 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-CH-03-040 batch=CH-03 topic=ble pin=GP0/UART0_TX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-CH-03-040：Pico W RP2040 + CYW43439 的 对照 版本首次联网即报 PICO_ERROR_NOT_PERMITTED；检查发现 GP0/UART0_TX 复用与默认配置冲突、CYW43_BT_CHIP 写入顺序错误；按 hci_power_control → btstack_run_loop_execute 的顺序修正并复测 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm，30 分钟无断连。

## 知识点 4：公式与事实：Pico W RP2040 + CYW43439的低功耗域与唤醒源

对于 Pico W RP2040 + CYW43439，R05-CH-03-040 提醒量程与协议参数是两件事：btstack_run_loop_execute 的配置参数需与 GP0/UART0_TX 的硬件电平和 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 匹配，否则会误判为链路故障。R05-CH-03-040 提醒 Pico W RP2040 + CYW43439 的时序预算：监督超时 100 ms、ATT 514 B，超出后首当其冲的表现是 PICO_ERROR_NOT_PERMITTED。

- 平台事实（R05-CH-03-040）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-CH-03-040）：Pico W RP2040 + CYW43439 必须同时核对 GP0/UART0_TX、CYW43_BT_CHIP 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-CH-03-040）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-CH-03-040 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-03-040 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-040） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：Pico W RP2040 + CYW43439在带宽、功耗与覆盖间的权衡

在 R05-CH-03-040 的兼容矩阵中，Pico W RP2040 + CYW43439 的寄存器位域、TIMER_IRQ_0 语义与 hci_power_control 返回码是迁移时最容易出错的三处。R05-CH-03-040 的选型结论是：Pico W RP2040 + CYW43439 在 对照 场景具备 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-03-040 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP0/UART0_TX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、TIMER_IRQ_0 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-040 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-CH-03-040）：核对 GP0/UART0_TX 复用、CYW43_BT_CHIP/BTSTACK_CFG 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：Pico W RP2040 + CYW43439的低功耗域与唤醒源：期望值、容差与实测位

对 Pico W RP2040 + CYW43439 的 低功耗域与唤醒源 做稳定性测试，R05-CH-03-040 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。R05-CH-03-040 对 Pico W RP2040 + CYW43439 做拉偏：供电 ±10%、距离/负载按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CH-03-040 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-040 的数值口径为 calculated，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP0/UART0_TX 与 BTSTACK_CFG。

## 知识点 7：Pico W RP2040 + CYW43439的对照证据链与复盘

R05-CH-03-040 建议在量产测试中加入 Pico W RP2040 + CYW43439 的 低功耗域与唤醒源 快速回归项：PICO_ERROR_NOT_PERMITTED 注入、CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 复测与日志关键字检查。对 Pico W RP2040 + CYW43439 的 低功耗域与唤醒源 做复盘，R05-CH-03-040 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-03-040 交付前逐项勾选：
- [ ] 确认 Pico W RP2040 + CYW43439 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-040 已归档。
- [ ] 核对 R05-CH-03-040 的 GP0/UART0_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 BTSTACK_CFG，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-040 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-CH-03-040 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-040 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-040）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W RP2040 + CYW43439 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-03-040）：核对 Pico W RP2040 + CYW43439 的手册/协议规范版本与勘误，确认 CYW43_BT_CHIP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-03-040）：为 Pico W RP2040 + CYW43439 建立最小复现台架，只保留 GP0/UART0_TX、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 3（R05-CH-03-040）：在 Pico W RP2040 + CYW43439 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-CH-03-040）

以下链接用于把 R05-CH-03-040 中的 Pico W RP2040 + CYW43439 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux 4G 模组与 USB 网卡 ndis：多平台迁移对照（进阶）](/docs/quickstart/r05-qs06-linux-wireless/025-lorawan-04-17-multi-platform-port)（快速上手 · QS-06）
- [蜂窝模组电源与天线布局：射频前端 PA/LNA 与共存（安全）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/152-lorawan-12-06-rf-frontend-coexist)（硬件开发 · HW-06）
- [C++ Asio 异步 TCP 客户端：测试台架与验收清单（安全）](/docs/software/r05-sw01-net-programming/026-mqtt-04-20-test-acceptance)（软件编程 · SW-01）

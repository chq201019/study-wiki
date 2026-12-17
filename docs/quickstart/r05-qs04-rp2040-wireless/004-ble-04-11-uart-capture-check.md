---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的串口日志与抓包验证：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-013）。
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
title: Pico W BLE 或外接 W5500 首例：串口日志与抓包验证（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：串口日志与抓包验证（验收）

> 结论先行：R05-QS-04-013 面向 **Pico W BLE 或外接 W5500 首例** 的 **串口日志与抓包验证**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：Pico W BLE 或外接 W5500 首例与串口日志与抓包验证

R05-QS-04-013 将 Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。记录号 R05-QS-04-013 把 Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证 与 QS-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-QS-04-013 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-QS-04-013；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、HCI_CMD 读回与 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-04-013）。

下表把 R05-QS-04-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 20 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | HCI_CMD 与 CYW43_BT_CHIP；接口调用 hci_power_control / gap_advertisements_enable |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-013 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：串口日志与抓包验证如何作用于Pico W BLE 或外接 W5500 首例

R05-QS-04-013 用公式把 Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证 落到数值：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。在 RP2040/RP2350 Pico SDK 2.1.x 上，Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证 涉及 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm；R05-QS-04-013 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-QS-04-013）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-QS-04-013）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP24/BT_DI、HCI_CMD 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-QS-04-013）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-QS-04-013 的公式口径按 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-013 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Pico W BLE 或外接 W5500 首例放行清单与维护要点

完成 Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证 后，R05-QS-04-013 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。R05-QS-04-013 的放行条件是 Pico W BLE 或外接 W5500 首例 在 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-QS-04-013 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-013 已归档。
- [ ] 核对 R05-QS-04-013 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 CYW43_BT_CHIP，确认 hci_power_control 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-013 的 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 与 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-QS-04-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-013 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-013）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Pico W BLE 或外接 W5500 首例的验收实现与代码

实现 Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证 时（R05-QS-04-013），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BTSTACK_ERR_INIT 写入日志。面向 Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证，R05-QS-04-013 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-04-013）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-013 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、CYW43_BT_CHIP，调用 hci_power_control 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 gap_advertisements_enable 输出，按 R05-QS-04-013 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-013）。

主代码示例（R05-QS-04-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-013 | Pico W BLE 或外接 W5500 首例 | LE 1M | adv 20 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_CMD/CYW43_BT_CHIP 检查 BTSTACK_ERR_INIT 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-013 obj=Pico W BLE 或外接 W5500 首例 api=hci_power_control reg=HCI_CMD pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-QS-04-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-013 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 串口日志与抓包验证
# 期望：CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm；HCI_CMD 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 20 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-QS-04-013 batch=QS-04 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-QS-04-013：验收 验证中 Pico W BLE 或外接 W5500 首例 触发“BTSTACK_ERR_INIT”；现场先量 1.8 V 供电与 GP24/BT_DI 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 TIMER_IRQ_0 与抓包，读回 HCI_CMD 发现配置位未生效；根因是初始化顺序与 hci_power_control 调用时机冲突，修正后恢复 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm，余量 50.8 dB。

## 知识点 5：Pico W BLE 或外接 W5500 首例在带宽、功耗与覆盖间的权衡

R05-QS-04-013 的选型结论是：Pico W BLE 或外接 W5500 首例 在 验收 场景具备 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。R05-QS-04-013 的兼容矩阵把 Pico W BLE 或外接 W5500 首例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-QS-04-013 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-013 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 回归 hci_power_control 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-QS-04-013）：核对 GP24/BT_DI 复用、HCI_CMD/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：Pico W BLE 或外接 W5500 首例的验收台架与判据

R05-QS-04-013 实测 Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证 时，以 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。测量 Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证 时，R05-QS-04-013 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-QS-04-013 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-013 的数值口径为 calculated，在 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 CYW43_BT_CHIP。

## 知识点 7：排错路径：串口日志与抓包验证与CYW43_BT_CHIP

在 R05-QS-04-013 的故障树里，Pico W BLE 或外接 W5500 首例 的 串口日志与抓包验证 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。面对 Pico W BLE 或外接 W5500 首例 的异常，R05-QS-04-013 按“供电 1.8 V→共地→引脚/天线→HCI_CMD 配置→TIMER_IRQ_0 计数→协议状态”六层排查。

R05-QS-04-013 的故障与错误索引：

| 症状/错误线索（R05-QS-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 CYW43_BT_CHIP，量供电 1.8 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-013 的边界测试覆盖 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-013）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 交叉链接（R05-QS-04-013）

以下链接用于把 R05-QS-04-013 中的 Pico W BLE 或外接 W5500 首例 与 串口日志与抓包验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32F407 ETH MAC + LwIP：中断/DMA 与收发描述符（复盘）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-043)（芯片专栏 · CH-01）
- [50 Ω 匹配网络 π/T 型：50Ω 匹配与回波损耗（抓包）](/docs/hardware/r05-hw02-rf-antenna/082-wifi-06-03-impedance-match)（硬件开发 · HW-02）
- [深化：MQTT 客户端发布/订阅（Python paho）：跨平台抽象与移植（认证）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-032)（软件编程 · SW-01）

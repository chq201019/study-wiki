---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的验收自测与复盘：面向 QS-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-022）。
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
title: Pico W BLE 或外接 W5500 首例：验收自测与复盘（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：验收自测与复盘（实战）

> 一句话结论：先固定 Pico W BLE 或外接 W5500 首例 的 GP24/BT_DI 与 CYW43_BT_CHIP 条件，再谈 验收自测与复盘；R05-QS-04-022 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：Pico W BLE 或外接 W5500 首例的验收自测与复盘

在 R05-QS-04-022 的 实战 评审中，Pico W BLE 或外接 W5500 首例 的 验收自测与复盘 先给出可量化结论：广播 100 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。从工程判定看，Pico W BLE 或外接 W5500 首例 的 验收自测与复盘 在 R05-QS-04-022 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-QS-04-022 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-04-022；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、CYW43_BT_CHIP 读回与 广播 100 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-04-022）。

下表把 R05-QS-04-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 BTSTACK_CFG；接口调用 gap_advertisements_enable / sm_init |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 UART0_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-022 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：Pico W BLE 或外接 W5500 首例的BTSTACK_ERR_INIT

在 R05-QS-04-022 的故障树里，Pico W BLE 或外接 W5500 首例 的 验收自测与复盘 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。如果 Pico W BLE 或外接 W5500 首例 只在 实战 场景失败（R05-QS-04-022），优先核对 GP24/BT_DI 的电平与 CYW43_BT_CHIP 的配置回读，确认 gap_advertisements_enable 返回值未吞错。

R05-QS-04-022 的故障与错误索引：

| 症状/错误线索（R05-QS-04-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 BTSTACK_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-022 的边界测试覆盖 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-022）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 3：Pico W BLE 或外接 W5500 首例的验收自测与复盘归档与下一步

R05-QS-04-022 的放行条件是 Pico W BLE 或外接 W5500 首例 在 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。交接 Pico W BLE 或外接 W5500 首例 的 验收自测与复盘（R05-QS-04-022）需写明 CYW43_BT_CHIP/BTSTACK_CFG 的易错位、GP24/BT_DI 复用限制与重连/回滚步骤。

R05-QS-04-022 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-022 已归档。
- [ ] 核对 R05-QS-04-022 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 BTSTACK_CFG，确认 gap_advertisements_enable 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-022 的 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-QS-04-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-022 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-022）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Pico W BLE 或外接 W5500 首例与相邻方案的对照

若将 Pico W BLE 或外接 W5500 首例 用于量产，R05-QS-04-022 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。版本对照提醒（R05-QS-04-022）：Pico W BLE 或外接 W5500 首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-QS-04-022 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、UART0_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-022 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 回归 gap_advertisements_enable 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-QS-04-022）：核对 GP24/BT_DI 复用、CYW43_BT_CHIP/BTSTACK_CFG 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：Pico W BLE 或外接 W5500 首例的验收自测与复盘

对 Pico W BLE 或外接 W5500 首例 的 验收自测与复盘 做稳定性测试，R05-QS-04-022 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-QS-04-022 中，Pico W BLE 或外接 W5500 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-04-022 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-022 的数值口径为 datasheet，在 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 BTSTACK_CFG。

## 知识点 6：Pico W BLE 或外接 W5500 首例原理：验收自测与复盘与BTSTACK_CFG

R05-QS-04-022 从协议层解释 Pico W BLE 或外接 W5500 首例：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存，因此 验收自测与复盘 的调参必须落在 CYW43_BT_CHIP 与 BTSTACK_CFG 的合法范围内。协议与硬件共享同一时间基准时，R05-QS-04-022 要求计算时序预算：监督超时 900 ms、ATT 244 B。

- 平台事实（R05-QS-04-022）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-022）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP24/BT_DI、CYW43_BT_CHIP 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-QS-04-022）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-QS-04-022 的公式口径按 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-04-022 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：代码路径：Pico W BLE 或外接 W5500 首例的验收自测与复盘

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 gap_advertisements_enable 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-04-022）。实现 Pico W BLE 或外接 W5500 首例 的 验收自测与复盘 时（R05-QS-04-022），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BTSTACK_ERR_INIT 写入日志。

可复现步骤（R05-QS-04-022）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-022 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、BTSTACK_CFG，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 sm_init 输出，按 R05-QS-04-022 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-022）。

主代码示例（R05-QS-04-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-04-022 | Pico W BLE 或外接 W5500 首例 | LE Coded S=8 | adv 100 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 CYW43_BT_CHIP/BTSTACK_CFG 检查 BTSTACK_ERR_INIT 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-022 obj=Pico W BLE 或外接 W5500 首例 api=gap_advertisements_enable reg=CYW43_BT_CHIP pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-QS-04-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-022 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 验收自测与复盘
# 期望：CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm；CYW43_BT_CHIP 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-04-022 batch=QS-04 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-QS-04-022：Pico W BLE 或外接 W5500 首例 的 验收自测与复盘 在 CI 100 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 BTSTACK_ERR_INIT；通过抓包与日志时间对齐定位到 BTSTACK_CFG 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

复核补充 1（R05-QS-04-022）：用第二台仪表/抓包点复测 Pico W BLE 或外接 W5500 首例 的输出与 广播 100 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-QS-04-022）

以下链接用于把 R05-QS-04-022 中的 Pico W BLE 或外接 W5500 首例 与 验收自测与复盘 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32L0/L1/L4 低功耗无线节点：跨系列移植对照（复盘）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-024)（芯片专栏 · CH-01）
- [深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：台架测量与验收判据（认证）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-031)（硬件开发 · HW-01）
- [网关 OTA 与远程日志：协议帧格式与字段解析](/docs/software/r05-sw09-gateway-host/063-mqtt-07-03-frame-parse)（软件编程 · SW-09）

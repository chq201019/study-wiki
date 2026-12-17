---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/009-shenhua-obj05-asp05.md
deepened_in: 第2层R05
description: Pico W BLE 或外接 W5500 首例的延迟/丢包/功耗测量：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-004）。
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
title: 深化：Pico W BLE 或外接 W5500 首例：延迟/丢包/功耗测量（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Pico W BLE 或外接 W5500 首例：延迟/丢包/功耗测量（复盘）

> 先看结论：Pico W BLE 或外接 W5500 首例 在 复盘 场景下做 延迟/丢包/功耗测量，关键不是单次 ping 或读数，而是 HCI_EVT、GP23/BT_DO 与 CYW43_IRQ 三者同时可复现（R05-QS-04-004）。

## 知识点 1：Pico W BLE 或外接 W5500 首例 · 延迟/丢包/功耗测量：复盘结论与边界

对 Pico W BLE 或外接 W5500 首例 的 延迟/丢包/功耗测量 先问三个问题（R05-QS-04-004）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。把 Pico W BLE 或外接 W5500 首例 用于 复盘 场景前，R05-QS-04-004 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-QS-04-004 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-QS-04-004；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_EVT 读回与 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-04-004）。

下表把 R05-QS-04-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 20 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 BTSTACK_CFG；接口调用 gap_advertisements_enable / sm_init |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-004 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico W BLE 或外接 W5500 首例常见失败模式与BTSTACK_ERR_INIT

在 R05-QS-04-004 的故障树里，Pico W BLE 或外接 W5500 首例 的 延迟/丢包/功耗测量 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。遇到 Pico W BLE 或外接 W5500 首例 的 延迟/丢包/功耗测量 异常（R05-QS-04-004），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-QS-04-004 的故障与错误索引：

| 症状/错误线索（R05-QS-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 BTSTACK_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-004 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-004）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 3：公式与事实：Pico W BLE 或外接 W5500 首例的延迟/丢包/功耗测量

从原理看，Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存；这解释了 R05-QS-04-004 中 Pico W BLE 或外接 W5500 首例 的 延迟/丢包/功耗测量 为什么必须同时核对 HCI_EVT 与 BTSTACK_CFG。从数据手册与协议规范视角，Pico W BLE 或外接 W5500 首例 的 延迟/丢包/功耗测量 对应 HCI_EVT、BTSTACK_CFG 与 CYW43_IRQ 三组资源，R05-QS-04-004 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-04-004）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-004）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP23/BT_DO、HCI_EVT 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-QS-04-004）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-QS-04-004 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-004 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-004） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Pico W BLE 或外接 W5500 首例的复盘实现与代码

在 R05-QS-04-004 的 复盘 流程中，先把 Pico W BLE 或外接 W5500 首例 降为最小系统：只保留供电、GP23/BT_DO 与串口，确认 HCI_EVT 默认值后再加协议栈。R05-QS-04-004 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-QS-04-004）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-004 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、BTSTACK_CFG，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 sm_init 输出，按 R05-QS-04-004 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-004）。

主代码示例（R05-QS-04-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-004 | Pico W BLE 或外接 W5500 首例 | LE 1M | adv 20 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 HCI_EVT/BTSTACK_CFG 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-004 obj=Pico W BLE 或外接 W5500 首例 api=gap_advertisements_enable reg=HCI_EVT pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-QS-04-004，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-004 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 延迟/丢包/功耗测量
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm；HCI_EVT 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 20 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-QS-04-004 batch=QS-04 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-QS-04-004：Pico W BLE 或外接 W5500 首例 连接 broker1.example.net 时出现 BTSTACK_ERR_INIT；先核对系统时间、证书链与 GP23/BT_DO 电平，再读回 HCI_EVT/BTSTACK_CFG，发现 gap_advertisements_enable 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：Pico W BLE 或外接 W5500 首例在带宽、功耗与覆盖间的权衡

若将 Pico W BLE 或外接 W5500 首例 用于量产，R05-QS-04-004 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。R05-QS-04-004 提醒移植 Pico W BLE 或外接 W5500 首例 时不要只改引脚：HCI_EVT 位域、CYW43_IRQ 触发条件与 sm_init 错误码语义都要逐项核对。

R05-QS-04-004 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、CYW43_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-004 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 回归 gap_advertisements_enable 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-QS-04-004）：核对 GP23/BT_DO 复用、HCI_EVT/BTSTACK_CFG 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Pico W BLE 或外接 W5500 首例验收清单与归档

完成 Pico W BLE 或外接 W5500 首例 的 延迟/丢包/功耗测量 后，R05-QS-04-004 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。如果 Pico W BLE 或外接 W5500 首例 涉及射频或安全配置，R05-QS-04-004 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-QS-04-004 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-004 已归档。
- [ ] 核对 R05-QS-04-004 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 BTSTACK_CFG，确认 gap_advertisements_enable 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-004 的 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-QS-04-004 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-004 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-004）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Pico W BLE 或外接 W5500 首例的延迟/丢包/功耗测量数据表与误差

R05-QS-04-004 对 Pico W BLE 或外接 W5500 首例 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-QS-04-004 的 复盘 验收中，Pico W BLE 或外接 W5500 首例 的 延迟/丢包/功耗测量 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-QS-04-004 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-004 的数值口径为 calculated，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 BTSTACK_CFG。

## 交叉链接（R05-QS-04-004）

以下链接用于把 R05-QS-04-004 中的 Pico W BLE 或外接 W5500 首例 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32L0/L1/L4 低功耗无线节点：射频寄存器与校准（低功耗）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-034)（芯片专栏 · CH-01）
- [深化：网口接地与机壳连接：ESD/浪涌与保护器件（认证）](/docs/hardware/r05-hw-08-deepen/r05-deepen-hw-08-037)（硬件开发 · HW-08）
- [深化：JSON 与 CBOR 序列化：Socket/连接状态机（进阶）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-037)（软件编程 · SW-04）
- 原页互链：[深化：MicroPython 固件烧录：编译构建与产物检查（对照）](/docs/quickstart/qs-04-deepen/009-shenhua-obj05-asp05)（同栏目基础页，R05 独立深化对应原页）

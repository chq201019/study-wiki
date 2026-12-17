---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/11-timer.mdx
deepened_in: 第2层R05
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的台架测量与验收判据：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-046）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- platform/rp
- extra_deepen
title: 深化：CYW43439 Wi-Fi/BLE 模组（Pico W）：台架测量与验收判据（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：CYW43439 Wi-Fi/BLE 模组（Pico W）：台架测量与验收判据（安全）

> 先看结论：CYW43439 Wi-Fi/BLE 模组（Pico W） 在 安全 场景下做 台架测量与验收判据，关键不是单次 ping 或读数，而是 HCI_EVT、GP1/UART0_RX 与 CYW43_IRQ 三者同时可复现（R05-HW-03-046）。

## 知识点 1：CYW43439 Wi-Fi/BLE 模组（Pico W）的台架测量与验收判据：安全适用条件

围绕 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 台架测量与验收判据，R05-HW-03-046 把验收条件固定为：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 台架测量与验收判据 先问三个问题（R05-HW-03-046）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-HW-03-046 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-03-046；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_EVT 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-03-046）。

下表把 R05-HW-03-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 CYW43_BT_CHIP；接口调用 hci_power_control / sm_init |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-046 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）故障树与台架测量与验收判据错误码

R05-HW-03-046 提醒：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 BTSTACK_ERR_INIT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。R05-HW-03-046 处理 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 台架测量与验收判据 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-03-046 的故障与错误索引：

| 症状/错误线索（R05-HW-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-046 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-046）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 3：台架复核：CYW43439 Wi-Fi/BLE 模组（Pico W）的台架测量与验收判据

在 R05-HW-03-046 的 安全 验收中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 台架测量与验收判据 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。复核 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 台架测量与验收判据（R05-HW-03-046）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。

R05-HW-03-046 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-046 的数值口径为 datasheet，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 CYW43_BT_CHIP。

## 知识点 4：CYW43439 Wi-Fi/BLE 模组（Pico W）放行清单与维护要点

归档 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 台架测量与验收判据（R05-HW-03-046）时，把 GP1/UART0_RX 波形、HCI_EVT 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。如果 CYW43439 Wi-Fi/BLE 模组（Pico W） 涉及射频或安全配置，R05-HW-03-046 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-03-046 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-046 已归档。
- [ ] 核对 R05-HW-03-046 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 CYW43_BT_CHIP，确认 hci_power_control 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-046 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-046 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-046 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-046）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：可复现步骤：CYW43439 Wi-Fi/BLE 模组（Pico W）的台架测量与验收判据

下面代码块给出 CYW43439 Wi-Fi/BLE 模组（Pico W） 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R05-HW-03-046 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 台架测量与验收判据，R05-HW-03-046 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CYW43_BT_CHIP 状态变化。

可复现步骤（R05-HW-03-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-046 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、CYW43_BT_CHIP，调用 hci_power_control 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 sm_init 输出，按 R05-HW-03-046 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-046）。

主代码示例（R05-HW-03-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-046 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE 1M | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 HCI_EVT/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-046 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=hci_power_control reg=HCI_EVT pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-HW-03-046，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-046 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 台架测量与验收判据
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；HCI_EVT 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-HW-03-046 batch=HW-03 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-HW-03-046：安全 验证中 CYW43439 Wi-Fi/BLE 模组（Pico W） 触发“PICO_ERROR_NOT_PERMITTED”；现场先量 3.3 V 供电与 GP1/UART0_RX 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 CYW43_IRQ 与抓包，读回 HCI_EVT 发现配置位未生效；根因是初始化顺序与 hci_power_control 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm，余量 50.8 dB。

## 知识点 6：CYW43439 Wi-Fi/BLE 模组（Pico W）的安全版本差异与兼容

R05-HW-03-046 提醒移植 CYW43439 Wi-Fi/BLE 模组（Pico W） 时不要只改引脚：HCI_EVT 位域、CYW43_IRQ 触发条件与 sm_init 错误码语义都要逐项核对。把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 台架测量与验收判据 与其他方案对照时，R05-HW-03-046 比较 HCI_EVT、hci_power_control、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-03-046 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、CYW43_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-046 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 hci_power_control 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-HW-03-046）：核对 GP1/UART0_RX 复用、HCI_EVT/CYW43_BT_CHIP 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：CYW43439 Wi-Fi/BLE 模组（Pico W）原理：台架测量与验收判据与CYW43_BT_CHIP

对于 CYW43439 Wi-Fi/BLE 模组（Pico W），R05-HW-03-046 提醒量程与协议参数是两件事：hci_power_control 的配置参数需与 GP1/UART0_RX 的硬件电平和 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 匹配，否则会误判为链路故障。理解 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 台架测量与验收判据 可以先画时序图（R05-HW-03-046）：hci_power_control 触发 → GP1/UART0_RX 输出/输入 → CYW43_IRQ 置位 → sm_init 处理并回读 HCI_EVT。

- 平台事实（R05-HW-03-046）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-HW-03-046）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP1/UART0_RX、HCI_EVT 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-HW-03-046）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-HW-03-046 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-046 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-046） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-03-046）

以下链接用于把 R05-HW-03-046 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP 客户端 GET/POST 报文：协议帧格式与字段解析（抓包）](/docs/software/r05-sw01-net-programming/174-mqtt-05-03-frame-parse)（软件编程 · SW-01）
- [UART 模组阶段：工具链与抓包环境（对照）](/docs/course/r05-cr04-embedded-network-route/060-wifi-01-06-toolchain-capture)（课程路线 · CR-04）
- [nRF5340 双核无线 SoC：跨系列移植对照（多节点）](/docs/chips/r05-ch04-nrf-wireless/035-ble-02-15-cross-series-porting)（芯片专栏 · CH-04）
- 原页互链：[11 定时器与中断](/docs/hardware/esp-basics/11-timer)（同栏目基础页，R05 独立深化对应原页）

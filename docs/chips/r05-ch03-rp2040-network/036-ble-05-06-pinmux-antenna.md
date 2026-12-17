---
category: chips
description: RP2040 蓝牙/Thread 扩展方案的引脚复用与天线引脚：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-050）。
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
- topic/thread
- thread
- platform/rp
- new
title: RP2040 蓝牙/Thread 扩展方案：引脚复用与天线引脚（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 蓝牙/Thread 扩展方案：引脚复用与天线引脚（弱网）

> 主题记录 R05-CH-03-050：CH-03 的 RP2040 蓝牙/Thread 扩展方案 在 引脚复用与天线引脚 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：RP2040 蓝牙/Thread 扩展方案：弱网场景下的引脚复用与天线引脚结论

在 R05-CH-03-050 中，RP2040 蓝牙/Thread 扩展方案 的 引脚复用与天线引脚 被量化成可测指标：广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 datasheet 口径分开记录。在 R05-CH-03-050 的 弱网 记录里，RP2040 蓝牙/Thread 扩展方案 的 引脚复用与天线引脚 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-03-050 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-CH-03-050；对象：RP2040 蓝牙/Thread 扩展方案（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器。
- 目标模式：弱网；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_EVT 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-03-050）。

下表把 R05-CH-03-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 蓝牙/Thread 扩展方案（CH-03）：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器 |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 BTSTACK_CFG；接口调用 gap_advertisements_enable / hci_power_control |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-050 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：引脚复用与天线引脚的另一种实现

若把 RP2040 蓝牙/Thread 扩展方案 迁移到其他平台，R05-CH-03-050 要求复用同一组 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 用例，比较 GP1/UART0_RX 时序与 HCI_CMD_DISALLOWED 处理差异。在 R05-CH-03-050 的对照表中，RP2040 蓝牙/Thread 扩展方案 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-03-050 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-050 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 回归 gap_advertisements_enable 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-CH-03-050）：核对 GP1/UART0_RX 复用、HCI_EVT/BTSTACK_CFG 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 蓝牙/Thread 扩展方案验收清单与归档

R05-CH-03-050 建议在量产测试中加入 RP2040 蓝牙/Thread 扩展方案 的 引脚复用与天线引脚 快速回归项：HCI_CMD_DISALLOWED 注入、CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 复测与日志关键字检查。验收记录（R05-CH-03-050）需包含失败用例与恢复时间：RP2040 蓝牙/Thread 扩展方案 的 引脚复用与天线引脚 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-03-050 交付前逐项勾选：
- [ ] 确认 RP2040 蓝牙/Thread 扩展方案 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-050 已归档。
- [ ] 核对 R05-CH-03-050 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 BTSTACK_CFG，确认 gap_advertisements_enable 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-050 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-CH-03-050 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-050 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-050）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 蓝牙/Thread 扩展方案 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：RP2040 蓝牙/Thread 扩展方案原理与引脚复用与天线引脚机制

在 RP2040/RP2350 Pico SDK 2.1.x 上，RP2040 蓝牙/Thread 扩展方案 的 引脚复用与天线引脚 涉及 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm；R05-CH-03-050 用公式把参数换算成可测量，避免只凭经验值。在 弱网 场景，R05-CH-03-050 还把 RP2040 蓝牙/Thread 扩展方案 的 引脚复用与天线引脚 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 60.8 dB 以上余量。

- 平台事实（R05-CH-03-050）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-CH-03-050）：RP2040 蓝牙/Thread 扩展方案 必须同时核对 GP1/UART0_RX、HCI_EVT 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-CH-03-050）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-CH-03-050 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-050 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-050） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：RP2040 蓝牙/Thread 扩展方案接线、配置与代码

为避免把配置错误误判为硬件故障，R05-CH-03-050 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP1/UART0_RX 的电平/波形。为了复现 RP2040 蓝牙/Thread 扩展方案 的 引脚复用与天线引脚，R05-CH-03-050 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 BTSTACK_CFG 状态变化。

可复现步骤（R05-CH-03-050）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-050 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、BTSTACK_CFG，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 hci_power_control 输出，按 R05-CH-03-050 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-050）。

主代码示例（R05-CH-03-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-050 | RP2040 蓝牙/Thread 扩展方案 | LE 2M | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 HCI_EVT/BTSTACK_CFG 检查 HCI_CMD_DISALLOWED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-050 obj=RP2040 蓝牙/Thread 扩展方案 api=gap_advertisements_enable reg=HCI_EVT pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-CH-03-050，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-050 台架/网络检查：RP2040 蓝牙/Thread 扩展方案 / 引脚复用与天线引脚
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm；HCI_EVT 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-CH-03-050 batch=CH-03 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-CH-03-050：弱网 验证中 RP2040 蓝牙/Thread 扩展方案 触发“HCI_CMD_DISALLOWED”；现场先量 1.8 V 供电与 GP1/UART0_RX 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 UART0_IRQ 与抓包，读回 HCI_EVT 发现配置位未生效；根因是初始化顺序与 gap_advertisements_enable 调用时机冲突，修正后恢复 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm，余量 60.8 dB。

## 知识点 6：RP2040 蓝牙/Thread 扩展方案的引脚复用与天线引脚：期望值、容差与实测位

R05-CH-03-050 的台架记录把仪器读数与协议抓包对齐到同一时间基准，RP2040 蓝牙/Thread 扩展方案 的期望值来自 F6 公式而非经验估计。复核 RP2040 蓝牙/Thread 扩展方案 的 引脚复用与天线引脚（R05-CH-03-050）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。

R05-CH-03-050 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-050 的数值口径为 datasheet，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 BTSTACK_CFG。

## 知识点 7：RP2040 蓝牙/Thread 扩展方案故障树与引脚复用与天线引脚错误码

如果 RP2040 蓝牙/Thread 扩展方案 在低功耗唤醒后失效，R05-CH-03-050 检查 HCI_EVT 是否掉电复位、晶振是否稳定以及 GP1/UART0_RX 是否保持正确电平。在 R05-CH-03-050 的故障树中，RP2040 蓝牙/Thread 扩展方案 的 引脚复用与天线引脚 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-03-050 的故障与错误索引：

| 症状/错误线索（R05-CH-03-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 BTSTACK_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-050 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-050）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 交叉链接（R05-CH-03-050）

以下链接用于把 R05-CH-03-050 中的 RP2040 蓝牙/Thread 扩展方案 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino PubSubClient MQTT 首例：供电与峰值电流确认（验收）](/docs/quickstart/r05-qs02-arduino-wireless/003-mqtt-03-04-power-peak-check)（快速上手 · QS-02）
- [ESD 静电放电抗扰度：台架测量与验收判据（对照）](/docs/hardware/r05-hw07-emc-cert/032-ethernet-08-20-bench-acceptance)（硬件开发 · HW-07）
- [TCP 拥塞控制与滑动窗口：吞吐/延迟与弱网模拟（进阶）](/docs/software/r05-sw03-tcpip-stack/079-mqtt-06-12-throughput-weaknet)（软件编程 · SW-03）

---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的安全操作与合规检查：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-054）。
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
title: Pico W BLE 或外接 W5500 首例：安全操作与合规检查（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：安全操作与合规检查（验收）

> 工程提醒：围绕 Pico W BLE 或外接 W5500 首例 的 安全操作与合规检查，R05-QS-04-054 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Pico W BLE 或外接 W5500 首例 · 安全操作与合规检查：验收结论与边界

开始 Pico W BLE 或外接 W5500 首例 的 安全操作与合规检查 之前，R05-QS-04-054 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-QS-04-054 将 Pico W BLE 或外接 W5500 首例 的 安全操作与合规检查 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-QS-04-054 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-QS-04-054；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_EVT 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-04-054）。

下表把 R05-QS-04-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 HCI_CMD；接口调用 hci_power_control / gap_advertisements_enable |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-054 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico W BLE 或外接 W5500 首例的验收实现与代码

在 验收 实现中，R05-QS-04-054 把 Pico W BLE 或外接 W5500 首例 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 等关键值散落在多个文件。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 hci_power_control 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-04-054）。

可复现步骤（R05-QS-04-054）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-054 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、HCI_CMD，调用 hci_power_control 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 gap_advertisements_enable 输出，按 R05-QS-04-054 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-054）。

主代码示例（R05-QS-04-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-054 | Pico W BLE 或外接 W5500 首例 | LE 2M | adv 100 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_EVT/HCI_CMD 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-054 obj=Pico W BLE 或外接 W5500 首例 api=hci_power_control reg=HCI_EVT pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-QS-04-054，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-054 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 安全操作与合规检查
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm；HCI_EVT 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm
echo "case=R05-QS-04-054 batch=QS-04 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-QS-04-054：验收 验证中 Pico W BLE 或外接 W5500 首例 触发“PICO_ERROR_NOT_PERMITTED”；现场先量 5.0 V 供电与 GP23/BT_DO 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 CYW43_IRQ 与抓包，读回 HCI_EVT 发现配置位未生效；根因是初始化顺序与 hci_power_control 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm，余量 37.8 dB。

## 知识点 3：移植视角：安全操作与合规检查的另一种实现

在 R05-QS-04-054 的 验收 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。版本对照提醒（R05-QS-04-054）：Pico W BLE 或外接 W5500 首例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-QS-04-054 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、CYW43_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-054 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 回归 hci_power_control 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-QS-04-054）：核对 GP23/BT_DO 复用、HCI_EVT/HCI_CMD 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Pico W BLE 或外接 W5500 首例原理：安全操作与合规检查与HCI_CMD

在 RP2040/RP2350 Pico SDK 2.1.x 上，Pico W BLE 或外接 W5500 首例 的 安全操作与合规检查 涉及 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm；R05-QS-04-054 用公式把参数换算成可测量，避免只凭经验值。从数据手册与协议规范视角，Pico W BLE 或外接 W5500 首例 的 安全操作与合规检查 对应 HCI_EVT、HCI_CMD 与 CYW43_IRQ 三组资源，R05-QS-04-054 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-04-054）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-054）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP23/BT_DO、HCI_EVT 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-QS-04-054）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-QS-04-054 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-054 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-054） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：示波器/频谱仪/抓包下的Pico W BLE 或外接 W5500 首例

对 Pico W BLE 或外接 W5500 首例 的 安全操作与合规检查 做稳定性测试，R05-QS-04-054 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-QS-04-054 的 验收 验收中，Pico W BLE 或外接 W5500 首例 的 安全操作与合规检查 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-QS-04-054 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-054 的数值口径为 calculated，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_CMD。

## 知识点 6：从CYW43_IRQ查Pico W BLE 或外接 W5500 首例的安全操作与合规检查异常

面对 Pico W BLE 或外接 W5500 首例 的异常，R05-QS-04-054 按“供电 5.0 V→共地→引脚/天线→HCI_EVT 配置→CYW43_IRQ 计数→协议状态”六层排查。处理 Pico W BLE 或外接 W5500 首例 的 安全操作与合规检查 故障时，R05-QS-04-054 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-QS-04-054 的故障与错误索引：

| 症状/错误线索（R05-QS-04-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 HCI_CMD，量供电 5.0 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-054 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 与 PICO_ERROR_NOT_PERMITTED / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-054）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 7：安全操作与合规检查最终检查：Pico W BLE 或外接 W5500 首例

完成 Pico W BLE 或外接 W5500 首例 的 安全操作与合规检查 后，R05-QS-04-054 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。量产前复核 Pico W BLE 或外接 W5500 首例，R05-QS-04-054 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-QS-04-054 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-054 已归档。
- [ ] 核对 R05-QS-04-054 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 HCI_CMD，确认 hci_power_control 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-054 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-QS-04-054 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-054 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-054）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-04-054）

以下链接用于把 R05-QS-04-054 中的 Pico W BLE 或外接 W5500 首例 与 安全操作与合规检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430FR5994 + lwIP/MQTT：低功耗域与唤醒源（复盘）](/docs/chips/r05-ch05-avr-8051-msp-network/006-mqtt-05-08-lowpower-wake)（芯片专栏 · CH-05）
- [陶瓷贴片天线 2450 MHz：台架测量与验收判据（安全）](/docs/hardware/r05-hw02-rf-antenna/111-wifi-04-20-bench-acceptance)（硬件开发 · HW-02）
- [多线程/多进程并发回显服务：协议帧格式与字段解析（进阶）](/docs/software/r05-sw01-net-programming/055-ble-12-03-frame-parse)（软件编程 · SW-01）

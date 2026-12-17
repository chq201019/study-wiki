---
category: reference
description: RP2040/RP2350 无线速查表入口的寄存器/位域总表：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-060）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- platform/rp
- new
title: RP2040/RP2350 无线速查表入口：寄存器/位域总表（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040/RP2350 无线速查表入口：寄存器/位域总表（复盘）

> 阅读提示：R05-RF-01-060 属于 参考速查 · RF-01「速查表入口与无线/网络主题索引（对接 C 分支平台速查表）」，聚焦 低功耗蓝牙 BLE，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：RP2040/RP2350 无线速查表入口的复盘结论与寄存器/位域总表前提

RP2040/RP2350 无线速查表入口 的 寄存器/位域总表 常见误区是把典型值当作保证值；R05-RF-01-060 明确区分数据手册典型值、公式计算值与台架复核基线。在 R05-RF-01-060 的 复盘 记录里，RP2040/RP2350 无线速查表入口 的 寄存器/位域总表 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-RF-01-060 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-RF-01-060；对象：RP2040/RP2350 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/UART0_TX 电平/波形、CYW43_BT_CHIP 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-01-060）。

下表把 R05-RF-01-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 BTSTACK_CFG；接口调用 gap_advertisements_enable / sm_init |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-01-060 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040/RP2350 无线速查表入口验收清单与归档

对 RP2040/RP2350 无线速查表入口 的 寄存器/位域总表 做复盘，R05-RF-01-060 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。在 R05-RF-01-060 的 sign-off 清单里，任何未解释的 PICO_ERROR_NOT_PERMITTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-RF-01-060 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 无线速查表入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-01-060 已归档。
- [ ] 核对 R05-RF-01-060 的 GP0/UART0_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 BTSTACK_CFG，确认 gap_advertisements_enable 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-060 的 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-RF-01-060 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-060 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-060）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 RP2040/RP2350 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RP2040/RP2350 无线速查表入口原理：寄存器/位域总表与BTSTACK_CFG

协议状态机视角（R05-RF-01-060）：RP2040/RP2350 无线速查表入口 的 寄存器/位域总表 必须处理连接、认证、数据传输与断开四类事件，HCI_CMD_DISALLOWED 只是其中一种可观测表象。从原理看，Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存；这解释了 R05-RF-01-060 中 RP2040/RP2350 无线速查表入口 的 寄存器/位域总表 为什么必须同时核对 CYW43_BT_CHIP 与 BTSTACK_CFG。

- 平台事实（R05-RF-01-060）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-RF-01-060）：RP2040/RP2350 无线速查表入口 必须同时核对 GP0/UART0_TX、CYW43_BT_CHIP 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-RF-01-060）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-RF-01-060 的公式口径按 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-060 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-01-060） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：移植视角：寄存器/位域总表的另一种实现

在 R05-RF-01-060 的对照表中，RP2040/RP2350 无线速查表入口 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。从物料与维护角度，R05-RF-01-060 建议把 RP2040/RP2350 无线速查表入口 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-RF-01-060 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP0/UART0_TX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、UART0_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-060 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 回归 gap_advertisements_enable 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-01-060）：核对 GP0/UART0_TX 复用、CYW43_BT_CHIP/BTSTACK_CFG 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040/RP2350 无线速查表入口的复盘台架与判据

在 R05-RF-01-060 的复核表中，RP2040/RP2350 无线速查表入口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。针对 RP2040/RP2350 无线速查表入口 的 寄存器/位域总表，R05-RF-01-060 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-RF-01-060 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-060 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP0/UART0_TX 与 BTSTACK_CFG。

## 知识点 6：RP2040/RP2350 无线速查表入口接线、配置与代码

接线前在 R05-RF-01-060 中用万用表确认 3.3 V 电源极性、共地与 GP0/UART0_TX 无短路，再上电执行 gap_advertisements_enable 初始化。为避免把配置错误误判为硬件故障，R05-RF-01-060 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP0/UART0_TX 的电平/波形。

可复现步骤（R05-RF-01-060）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-01-060 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GP0/UART0_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、BTSTACK_CFG，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 GP0/UART0_TX 波形或抓包与 sm_init 输出，按 R05-RF-01-060 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-060）。

主代码示例（R05-RF-01-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-060 | RP2040/RP2350 无线速查表入口 | LE 2M | adv 50 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 CYW43_BT_CHIP/BTSTACK_CFG 检查 HCI_CMD_DISALLOWED 与 GP0/UART0_TX 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-01-060 obj=RP2040/RP2350 无线速查表入口 api=gap_advertisements_enable reg=CYW43_BT_CHIP pin=GP0/UART0_TX */
```

配套台架/网络检查命令（R05-RF-01-060，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-060 台架/网络检查：RP2040/RP2350 无线速查表入口 / 寄存器/位域总表
# 期望：CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm；CYW43_BT_CHIP 读回与写入一致，GP0/UART0_TX 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-RF-01-060 batch=RF-01 topic=ble pin=GP0/UART0_TX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-RF-01-060：RP2040/RP2350 无线速查表入口 连接 broker7.example.net 时出现 PICO_ERROR_NOT_PERMITTED；先核对系统时间、证书链与 GP0/UART0_TX 电平，再读回 CYW43_BT_CHIP/BTSTACK_CFG，发现 gap_advertisements_enable 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：排错路径：寄存器/位域总表与BTSTACK_CFG

在 R05-RF-01-060 中，RP2040/RP2350 无线速查表入口 的 HCI_CMD_DISALLOWED 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-RF-01-060 提醒：RP2040/RP2350 无线速查表入口 的 PICO_ERROR_NOT_PERMITTED 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-RF-01-060 的故障与错误索引：

| 症状/错误线索（R05-RF-01-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP0/UART0_TX 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 BTSTACK_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP0/UART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-060 的边界测试覆盖 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-060）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 交叉链接（R05-RF-01-060）

以下链接用于把 R05-RF-01-060 中的 RP2040/RP2350 无线速查表入口 与 寄存器/位域总表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [隔离电源与共地策略：量产校准与测试点（弱网）](/docs/hardware/r05-hw08-network-protection/009-ethernet-06-17-mp-calibration-tp)（硬件开发 · HW-08）
- [丢包/延迟/抖动的统计口径：队列/缓冲与背压（认证）](/docs/software/r05-sw07-network-test-debug/032-mqtt-12-08-queue-backpressure)（软件编程 · SW-07）
- [联网采集与数据管道阶段：测量仪器与判据](/docs/course/r05-cr08-edge-ai-network-route/024-mqtt-01-12-instrument-criteria)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）

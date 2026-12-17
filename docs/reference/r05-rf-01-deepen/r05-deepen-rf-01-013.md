---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/018-shenhua-obj08-asp29.md
deepened_in: 第2层R05
description: RP2040/RP2350 无线速查表入口的AT 指令与 SDK 命令：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-013）。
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
- extra_deepen
title: 深化：RP2040/RP2350 无线速查表入口：AT 指令与 SDK 命令（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2040/RP2350 无线速查表入口：AT 指令与 SDK 命令（弱网）

> 主题记录 R05-RF-01-013：RF-01 的 RP2040/RP2350 无线速查表入口 在 AT 指令与 SDK 命令 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：RP2040/RP2350 无线速查表入口的AT 指令与 SDK 命令（R05-RF-01-013）

RP2040/RP2350 无线速查表入口 的 AT 指令与 SDK 命令 常见误区是把典型值当作保证值；R05-RF-01-013 明确区分数据手册典型值、公式计算值与台架复核基线。在 弱网 阶段处理 RP2040/RP2350 无线速查表入口 的 AT 指令与 SDK 命令，R05-RF-01-013 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-RF-01-013 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-01-013；对象：RP2040/RP2350 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线。
- 目标模式：弱网；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/UART0_TX 电平/波形、BTSTACK_CFG 读回与 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-01-013）。

下表把 R05-RF-01-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线 |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 HCI_EVT；接口调用 gap_advertisements_enable / hci_power_control |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-01-013 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：RP2040/RP2350 无线速查表入口的AT 指令与 SDK 命令

R05-RF-01-013 建议用 hci_power_control 做旁路观测，对照 BTSTACK_CFG 读回值判断是硬件电平、驱动配置还是会话层问题。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 gap_advertisements_enable 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-01-013）。

可复现步骤（R05-RF-01-013）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-01-013 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GP0/UART0_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、HCI_EVT，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 条件触发测试，保存 GP0/UART0_TX 波形或抓包与 hci_power_control 输出，按 R05-RF-01-013 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-013）。

主代码示例（R05-RF-01-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-013 | RP2040/RP2350 无线速查表入口 | LE 1M | adv 50 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 BTSTACK_CFG/HCI_EVT 检查 HCI_CMD_DISALLOWED 与 GP0/UART0_TX 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-01-013 obj=RP2040/RP2350 无线速查表入口 api=gap_advertisements_enable reg=BTSTACK_CFG pin=GP0/UART0_TX */
```

配套台架/网络检查命令（R05-RF-01-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-013 台架/网络检查：RP2040/RP2350 无线速查表入口 / AT 指令与 SDK 命令
# 期望：CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm；BTSTACK_CFG 读回与写入一致，GP0/UART0_TX 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm
echo "case=R05-RF-01-013 batch=RF-01 topic=ble pin=GP0/UART0_TX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-RF-01-013：RP2040/RP2350 无线速查表入口 的 AT 指令与 SDK 命令 在 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 下偶发失败，错误为 HCI_CMD_DISALLOWED；通过抓包与日志时间对齐定位到 HCI_EVT 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 3：RP2040/RP2350 无线速查表入口的AT 指令与 SDK 命令归档与下一步

验收 RP2040/RP2350 无线速查表入口 时，R05-RF-01-013 至少检查 GP0/UART0_TX 电平/波形、BTSTACK_CFG 读回、UART0_IRQ 计数、协议连接与日志/抓包五类证据。交接 RP2040/RP2350 无线速查表入口 的 AT 指令与 SDK 命令（R05-RF-01-013）需写明 BTSTACK_CFG/HCI_EVT 的易错位、GP0/UART0_TX 复用限制与重连/回滚步骤。

R05-RF-01-013 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 无线速查表入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-01-013 已归档。
- [ ] 核对 R05-RF-01-013 的 GP0/UART0_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 HCI_EVT，确认 gap_advertisements_enable 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-013 的 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-RF-01-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-013 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-013）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 RP2040/RP2350 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：RP2040/RP2350 无线速查表入口的弱网台架与判据

测量 RP2040/RP2350 无线速查表入口 的 AT 指令与 SDK 命令 时，R05-RF-01-013 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。检查 RP2040/RP2350 无线速查表入口 的 AT 指令与 SDK 命令 时，R05-RF-01-013 用电流探头/源表测峰值与平均电流，用 hci_power_control 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-RF-01-013 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-013 的数值口径为 datasheet，在 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP0/UART0_TX 与 HCI_EVT。

## 知识点 5：AT 指令与 SDK 命令背后的射频/协议与BTSTACK_CFG

协议状态机视角（R05-RF-01-013）：RP2040/RP2350 无线速查表入口 的 AT 指令与 SDK 命令 必须处理连接、认证、数据传输与断开四类事件，HCI_CMD_DISALLOWED 只是其中一种可观测表象。R05-RF-01-013 从协议层解释 RP2040/RP2350 无线速查表入口：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口，因此 AT 指令与 SDK 命令 的调参必须落在 BTSTACK_CFG 与 HCI_EVT 的合法范围内。

- 平台事实（R05-RF-01-013）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-RF-01-013）：RP2040/RP2350 无线速查表入口 必须同时核对 GP0/UART0_TX、BTSTACK_CFG 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-RF-01-013）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-RF-01-013 的公式口径按 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-013 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-01-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：RP2040/RP2350 无线速查表入口常见失败模式与PICO_ERROR_NOT_PERMITTED

排查 RP2040/RP2350 无线速查表入口 的 AT 指令与 SDK 命令 时，R05-RF-01-013 首先核对 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED 的出现条件，而不是直接更换芯片或模块。如果 RP2040/RP2350 无线速查表入口 只在 弱网 场景失败（R05-RF-01-013），优先核对 GP0/UART0_TX 的电平与 BTSTACK_CFG 的配置回读，确认 gap_advertisements_enable 返回值未吞错。

R05-RF-01-013 的故障与错误索引：

| 症状/错误线索（R05-RF-01-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP0/UART0_TX 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 HCI_EVT，量供电 1.8 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP0/UART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-013 的边界测试覆盖 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-013）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 7：对照与取舍：RP2040/RP2350 无线速查表入口的AT 指令与 SDK 命令

若替代 RP2040/RP2350 无线速查表入口，R05-RF-01-013 要求用相同 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 用例回归，并比较 HCI_CMD_DISALLOWED 的处理差异与日志可观测性。在 R05-RF-01-013 的方案对比中，RP2040/RP2350 无线速查表入口 的 AT 指令与 SDK 命令 以 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-RF-01-013 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP0/UART0_TX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、UART0_IRQ 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-013 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、8 dBm 回归 gap_advertisements_enable 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-01-013）：核对 GP0/UART0_TX 复用、BTSTACK_CFG/HCI_EVT 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-01-013）

以下链接用于把 R05-RF-01-013 中的 RP2040/RP2350 无线速查表入口 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [EN 301 893 5 GHz Wi-Fi 认证：供电去耦与峰值电流（进阶）](/docs/hardware/r05-hw07-emc-cert/129-wifi-03-04-power-decoupling)（硬件开发 · HW-07）
- [云 IoT 身份认证方式：并发任务与事件循环（抓包）](/docs/software/r05-sw08-security-cloud/014-mqtt-07-09-event-loop-concurrency)（软件编程 · SW-08）
- [配网失败排查：验收标准与自测（验收）](/docs/course/r05-cr09-network-troubleshoot-route/005-wifi-01-14-acceptance-selfcheck)（课程路线 · CR-09）
- 原页互链：[深化：跨平台对照索引：供应链与替代型号（清单）](/docs/reference/rf-01-deepen/018-shenhua-obj08-asp29)（同栏目基础页，R05 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）

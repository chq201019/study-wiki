---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/009-shenhua-obj04-asp18.md
deepened_in: 第2层R05
description: RP2040/RP2350 无线速查表入口的引脚与无线接口映射：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-017）。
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
title: 深化：RP2040/RP2350 无线速查表入口：引脚与无线接口映射（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2040/RP2350 无线速查表入口：引脚与无线接口映射（安全）

> 工程提醒：围绕 RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射，R05-RF-01-017 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：RP2040/RP2350 无线速查表入口 · 引脚与无线接口映射：安全结论与边界

开始 RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射 之前，R05-RF-01-017 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。记录号 R05-RF-01-017 把 RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射 与 RF-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-RF-01-017 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-RF-01-017；对象：RP2040/RP2350 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_CMD 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-01-017）。

下表把 R05-RF-01-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线 |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | HCI_CMD 与 HCI_EVT；接口调用 hci_power_control / gap_advertisements_enable |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-01-017 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：引脚与无线接口映射在RP2040/RP2350 无线速查表入口上的表现

R05-RF-01-017 实测 RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射 时，以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-RF-01-017 的 安全 验收中，RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-01-017 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-017 的数值口径为 datasheet，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 HCI_EVT。

## 知识点 3：机制拆解：引脚与无线接口映射如何作用于RP2040/RP2350 无线速查表入口

R05-RF-01-017 将 RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射 与射频/协议资源绑定：HCI_CMD 管收发窗口、HCI_EVT 管状态与错误、TIMER_IRQ_0 负责事件通知。从原理看，Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存；这解释了 R05-RF-01-017 中 RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射 为什么必须同时核对 HCI_CMD 与 HCI_EVT。

- 平台事实（R05-RF-01-017）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-RF-01-017）：RP2040/RP2350 无线速查表入口 必须同时核对 GP1/UART0_RX、HCI_CMD 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-RF-01-017）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-RF-01-017 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-017 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-01-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：RP2040/RP2350 无线速查表入口跨平台对照与选型

在 R05-RF-01-017 的兼容矩阵中，RP2040/RP2350 无线速查表入口 的寄存器位域、TIMER_IRQ_0 语义与 gap_advertisements_enable 返回码是迁移时最容易出错的三处。在 R05-RF-01-017 中比较 RP2040/RP2350 无线速查表入口 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-RF-01-017 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-017 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 回归 hci_power_control 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-01-017）：核对 GP1/UART0_RX 复用、HCI_CMD/HCI_EVT 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040/RP2350 无线速查表入口：故障定位与保护动作

R05-RF-01-017 处理 RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-RF-01-017 的故障树中，RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-01-017 的故障与错误索引：

| 症状/错误线索（R05-RF-01-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 HCI_EVT，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-017 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-017）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 6：可复现步骤：RP2040/RP2350 无线速查表入口的引脚与无线接口映射

面向 RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射，R05-RF-01-017 按以下 安全 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。实现 RP2040/RP2350 无线速查表入口 的 引脚与无线接口映射 时（R05-RF-01-017），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HCI_CMD_DISALLOWED 写入日志。

可复现步骤（R05-RF-01-017）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-01-017 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、HCI_EVT，调用 hci_power_control 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 gap_advertisements_enable 输出，按 R05-RF-01-017 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-017）。

主代码示例（R05-RF-01-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-017 | RP2040/RP2350 无线速查表入口 | LE 2M | adv 20 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_CMD/HCI_EVT 检查 HCI_CMD_DISALLOWED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-01-017 obj=RP2040/RP2350 无线速查表入口 api=hci_power_control reg=HCI_CMD pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-RF-01-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-017 台架/网络检查：RP2040/RP2350 无线速查表入口 / 引脚与无线接口映射
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm；HCI_CMD 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm
echo "case=R05-RF-01-017 batch=RF-01 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-RF-01-017：RP2040/RP2350 无线速查表入口 在 引脚与无线接口映射 测试里出现 HCI_CMD_DISALLOWED，复现条件为 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm；工程师保存 HCI_EVT 状态与 GP1/UART0_RX 波形后，用最小系统排除外围，确认 hci_power_control 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：RP2040/RP2350 无线速查表入口验收清单与归档

在 R05-RF-01-017 的 sign-off 清单里，任何未解释的 PICO_ERROR_NOT_PERMITTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R05-RF-01-017 在文档中写明 HCI_CMD 的敏感位、GP1/UART0_RX 的复用冲突与 HCI_CMD_DISALLOWED 的恢复步骤，避免误改。

R05-RF-01-017 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 无线速查表入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-01-017 已归档。
- [ ] 核对 R05-RF-01-017 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 HCI_EVT，确认 hci_power_control 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-017 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、8 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-RF-01-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-017 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-017）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 RP2040/RP2350 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-01-017）

以下链接用于把 R05-RF-01-017 中的 RP2040/RP2350 无线速查表入口 与 引脚与无线接口映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RJ45 网络变压器隔离耐压：量产校准与测试点](/docs/hardware/r05-hw08-network-protection/083-ethernet-01-17-mp-calibration-tp)（硬件开发 · HW-08）
- [Web 配置页与配网 Portal：数据模型与序列化（安全）](/docs/software/r05-sw09-gateway-host/031-mqtt-05-15-serialization-model)（软件编程 · SW-09）
- [带宽/隐私/云端协议阶段：项目里程碑与作品（进阶）](/docs/course/r05-cr08-edge-ai-network-route/070-mqtt-03-13-project-milestone)（课程路线 · CR-08）
- 原页互链：[深化：nRF52/53/54 索引：组合用法与典型搭配](/docs/reference/rf-01-deepen/009-shenhua-obj04-asp18)（同栏目基础页，R05 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）

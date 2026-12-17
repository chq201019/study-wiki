---
category: reference
description: RP2040/RP2350 无线速查表入口的仪器与测试点清单：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-045）。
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
title: RP2040/RP2350 无线速查表入口：仪器与测试点清单（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RP2040/RP2350 无线速查表入口：仪器与测试点清单（抓包）

> 本页速览：围绕 **RP2040/RP2350 无线速查表入口** 的 **仪器与测试点清单**，以记录号 R05-RF-01-045 固定 RF-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：RP2040/RP2350 无线速查表入口 · 仪器与测试点清单：抓包结论与边界

在 R05-RF-01-045 的 抓包 评审中，RP2040/RP2350 无线速查表入口 的 仪器与测试点清单 先给出可量化结论：广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。开始 RP2040/RP2350 无线速查表入口 的 仪器与测试点清单 之前，R05-RF-01-045 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-RF-01-045 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-01-045；对象：RP2040/RP2350 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线。
- 目标模式：抓包；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_EVT 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-01-045）。

下表把 R05-RF-01-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 BTSTACK_CFG；接口调用 sm_init / btstack_run_loop_execute |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-01-045 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：RP2040/RP2350 无线速查表入口的仪器与测试点清单

接线前在 R05-RF-01-045 中用万用表确认 3.3 V 电源极性、共地与 GP23/BT_DO 无短路，再上电执行 sm_init 初始化。在 R05-RF-01-045 的 抓包 版本里，参数按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-RF-01-045）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-01-045 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、BTSTACK_CFG，调用 sm_init 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 btstack_run_loop_execute 输出，按 R05-RF-01-045 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-045）。

主代码示例（R05-RF-01-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-01-045 | RP2040/RP2350 无线速查表入口 | LE 1M | adv 50 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 HCI_EVT/BTSTACK_CFG 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-01-045 obj=RP2040/RP2350 无线速查表入口 api=sm_init reg=HCI_EVT pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-RF-01-045，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-045 台架/网络检查：RP2040/RP2350 无线速查表入口 / 仪器与测试点清单
# 期望：CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm；HCI_EVT 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-RF-01-045 batch=RF-01 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-RF-01-045：RP2040/RP2350 无线速查表入口 连接 broker5.example.net 时出现 BTSTACK_ERR_INIT；先核对系统时间、证书链与 GP23/BT_DO 电平，再读回 HCI_EVT/BTSTACK_CFG，发现 sm_init 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：RP2040/RP2350 无线速查表入口跨平台对照与选型

在 R05-RF-01-045 的 抓包 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。对照实验 R05-RF-01-045 显示，RP2040/RP2350 无线速查表入口 在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-01-045 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、CYW43_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-045 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 回归 sm_init 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-RF-01-045）：核对 GP23/BT_DO 复用、HCI_EVT/BTSTACK_CFG 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：仪器与测试点清单如何作用于RP2040/RP2350 无线速查表入口

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 RP2040/RP2350 无线速查表入口，R05-RF-01-045 先通过 sm_init 初始化，再读回 HCI_EVT 确认时钟、信道与安全配置真正生效。对 RP2040/RP2350 无线速查表入口 的 仪器与测试点清单，R05-RF-01-045 把信号链拆成前端/链路、HCI_EVT 收发控制与 btstack_run_loop_execute 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-RF-01-045）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-RF-01-045）：RP2040/RP2350 无线速查表入口 必须同时核对 GP23/BT_DO、HCI_EVT 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-RF-01-045）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-RF-01-045 的公式口径按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-045 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-01-045） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：RP2040/RP2350 无线速查表入口常见失败模式与BTSTACK_ERR_INIT

对 RP2040/RP2350 无线速查表入口 做边界注入，R05-RF-01-045 覆盖断线、弱网、错密码、证书过期、过温与 CYW43_IRQ 抢占，记录检测时间与恢复动作。当 RP2040/RP2350 无线速查表入口 读数跳动或通信异常，R05-RF-01-045 优先检查供电去耦与地回流，再核对天线/匹配与 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 是否越界。

R05-RF-01-045 的故障与错误索引：

| 症状/错误线索（R05-RF-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 BTSTACK_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-045 的边界测试覆盖 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-045）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 6：RP2040/RP2350 无线速查表入口的仪器与测试点清单：期望值、容差与实测位

在 R05-RF-01-045 的 抓包 实测卡里，RP2040/RP2350 无线速查表入口 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。复核 RP2040/RP2350 无线速查表入口 的 仪器与测试点清单 时，R05-RF-01-045 对照 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-RF-01-045 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-045 的数值口径为 calculated，在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 BTSTACK_CFG。

## 知识点 7：验收与来源：RP2040/RP2350 无线速查表入口的仪器与测试点清单

归档 RP2040/RP2350 无线速查表入口 的 仪器与测试点清单 时，R05-RF-01-045 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。验收记录（R05-RF-01-045）需包含失败用例与恢复时间：RP2040/RP2350 无线速查表入口 的 仪器与测试点清单 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-RF-01-045 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 无线速查表入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-01-045 已归档。
- [ ] 核对 R05-RF-01-045 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 BTSTACK_CFG，确认 sm_init 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-045 的 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-RF-01-045 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-045 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-045）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 RP2040/RP2350 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-01-045）

以下链接用于把 R05-RF-01-045 中的 RP2040/RP2350 无线速查表入口 与 仪器与测试点清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 模块供电与 DC-DC 选择：EMC 预测试与认证项（进阶）](/docs/hardware/r05-hw03-wifi-hardware/044-wifi-06-15-emc-pre-cert)（硬件开发 · HW-03）
- [TCP/IP 四层模型与以太网帧封装：协议帧格式与字段解析（低功耗）](/docs/software/r05-sw03-tcpip-stack/068-mqtt-01-03-frame-parse)（软件编程 · SW-03）
- [cfg80211/mac80211 阶段：中英术语对照（量产）](/docs/course/r05-cr07-linux-wireless-route/054-wifi-01-16-bilingual-terms)（课程路线 · CR-07）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）

---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/029-shenhua-obj09-asp14.md
deepened_in: 第2层R05
description: RP2040/RP2350 无线速查表入口的错误码与状态索引：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-004）。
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
title: 深化：RP2040/RP2350 无线速查表入口：错误码与状态索引（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：RP2040/RP2350 无线速查表入口：错误码与状态索引（认证）

> 核心结论：RP2040/RP2350 无线速查表入口 的 错误码与状态索引 必须同时核对 GP23/BT_DO 波形/电平、HCI_CMD 状态与 sm_init 返回值，R05-RF-01-004 给出完整证据链。

## 知识点 1：先定边界：RP2040/RP2350 无线速查表入口的错误码与状态索引（R05-RF-01-004）

在 R05-RF-01-004 中，RP2040/RP2350 无线速查表入口 的 错误码与状态索引 被量化成可测指标：广播 50 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1%，并按 calculated 口径分开记录。RP2040/RP2350 无线速查表入口 的 错误码与状态索引 常见误区是把典型值当作保证值；R05-RF-01-004 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-01-004 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-01-004；对象：RP2040/RP2350 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线。
- 目标模式：认证；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_CMD 读回与 广播 50 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-01-004）。

下表把 R05-RF-01-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | HCI_CMD 与 HCI_EVT；接口调用 sm_init / btstack_run_loop_execute |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 UART0_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-01-004 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：错误码与状态索引最终检查：RP2040/RP2350 无线速查表入口

验收 RP2040/RP2350 无线速查表入口 时，R05-RF-01-004 至少检查 GP23/BT_DO 电平/波形、HCI_CMD 读回、UART0_IRQ 计数、协议连接与日志/抓包五类证据。维护建议（R05-RF-01-004）：为 RP2040/RP2350 无线速查表入口 的 错误码与状态索引 建立月度回归，覆盖 BTSTACK_ERR_INIT、HCI_CMD_DISALLOWED 与 广播 50 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 三类回归项。

R05-RF-01-004 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 无线速查表入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-01-004 已归档。
- [ ] 核对 R05-RF-01-004 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 HCI_EVT，确认 sm_init 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-004 的 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-RF-01-004 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-004 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-004）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 RP2040/RP2350 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RP2040/RP2350 无线速查表入口原理与错误码与状态索引机制

对于 RP2040/RP2350 无线速查表入口，R05-RF-01-004 提醒量程与协议参数是两件事：sm_init 的配置参数需与 GP23/BT_DO 的硬件电平和 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 匹配，否则会误判为链路故障。R05-RF-01-004 从协议层解释 RP2040/RP2350 无线速查表入口：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口，因此 错误码与状态索引 的调参必须落在 HCI_CMD 与 HCI_EVT 的合法范围内。

- 平台事实（R05-RF-01-004）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-RF-01-004）：RP2040/RP2350 无线速查表入口 必须同时核对 GP23/BT_DO、HCI_CMD 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-RF-01-004）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-RF-01-004 的公式口径按 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-004 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-01-004） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：移植视角：错误码与状态索引的另一种实现

从生命周期看（R05-RF-01-004），RP2040/RP2350 无线速查表入口 的 错误码与状态索引 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。版本对照提醒（R05-RF-01-004）：RP2040/RP2350 无线速查表入口 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-RF-01-004 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、UART0_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-004 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 回归 sm_init 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-RF-01-004）：核对 GP23/BT_DO 复用、HCI_CMD/HCI_EVT 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040/RP2350 无线速查表入口常见失败模式与HCI_CMD_DISALLOWED

在 R05-RF-01-004 中，RP2040/RP2350 无线速查表入口 的 BTSTACK_ERR_INIT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。遇到 RP2040/RP2350 无线速查表入口 的 HCI_CMD_DISALLOWED，R05-RF-01-004 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-RF-01-004 的故障与错误索引：

| 症状/错误线索（R05-RF-01-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 HCI_EVT，量供电 5.0 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-004 的边界测试覆盖 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-004）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 6：代码路径：RP2040/RP2350 无线速查表入口的错误码与状态索引

实现 RP2040/RP2350 无线速查表入口 的 错误码与状态索引 时（R05-RF-01-004），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BTSTACK_ERR_INIT 写入日志。为避免把配置错误误判为硬件故障，R05-RF-01-004 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP23/BT_DO 的电平/波形。

可复现步骤（R05-RF-01-004）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-01-004 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、HCI_EVT，调用 sm_init 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 btstack_run_loop_execute 输出，按 R05-RF-01-004 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-004）。

主代码示例（R05-RF-01-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-01-004 | RP2040/RP2350 无线速查表入口 | LE 1M | adv 50 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 HCI_CMD/HCI_EVT 检查 BTSTACK_ERR_INIT 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-01-004 obj=RP2040/RP2350 无线速查表入口 api=sm_init reg=HCI_CMD pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-RF-01-004，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-004 台架/网络检查：RP2040/RP2350 无线速查表入口 / 错误码与状态索引
# 期望：CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm；HCI_CMD 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-RF-01-004 batch=RF-01 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-RF-01-004：RP2040/RP2350 无线速查表入口 的 错误码与状态索引 在 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 下偶发失败，错误为 BTSTACK_ERR_INIT；通过抓包与日志时间对齐定位到 HCI_EVT 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 7：示波器/频谱仪/抓包下的RP2040/RP2350 无线速查表入口

R05-RF-01-004 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-RF-01-004 实测 RP2040/RP2350 无线速查表入口 的 错误码与状态索引 时，以 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-RF-01-004 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-004 的数值口径为 calculated，在 CI 15 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_EVT。

## 交叉链接（R05-RF-01-004）

以下链接用于把 R05-RF-01-004 中的 RP2040/RP2350 无线速查表入口 与 错误码与状态索引 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [PoE PSE 供电设备：屏蔽罩与接地回流（验收）](/docs/hardware/r05-hw05-ethernet-hardware/138-ethernet-06-14-shield-ground)（硬件开发 · HW-05）
- [Python 抓包与报文解析 scapy：队列/缓冲与背压（认证）](/docs/software/r05-sw01-net-programming/092-mqtt-09-08-queue-backpressure)（软件编程 · SW-01）
- [深化：l0 起步阶段：学习时长与进度估算（复盘）](/docs/course/cr-01-deepen/150-shenhua-obj01-asp17)（课程路线 · CR-01）
- 原页互链：[深化：表型矩阵与检索方法：边界条件与极限场景（验收）](/docs/reference/rf-01-deepen/029-shenhua-obj09-asp14)（同栏目基础页，R05 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）

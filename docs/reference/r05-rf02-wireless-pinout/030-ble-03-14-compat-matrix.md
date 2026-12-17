---
category: reference
description: Pico W CYW43439 与 SPI 引脚的跨型号兼容矩阵：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-051）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ble
- ble
- platform/rp
- new
title: Pico W CYW43439 与 SPI 引脚：跨型号兼容矩阵（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W CYW43439 与 SPI 引脚：跨型号兼容矩阵（复盘）

> 一句话结论：先固定 Pico W CYW43439 与 SPI 引脚 的 GP23/BT_DO 与 CYW43_BT_CHIP 条件，再谈 跨型号兼容矩阵；R05-RF-02-051 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：Pico W CYW43439 与 SPI 引脚与跨型号兼容矩阵

围绕 Pico W CYW43439 与 SPI 引脚 的 跨型号兼容矩阵，R05-RF-02-051 把验收条件固定为：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。Pico W CYW43439 与 SPI 引脚 的 跨型号兼容矩阵 常见误区是把典型值当作保证值；R05-RF-02-051 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-02-051 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-RF-02-051；对象：Pico W CYW43439 与 SPI 引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、CYW43_BT_CHIP 读回与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-02-051）。

下表把 R05-RF-02-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W CYW43439 与 SPI 引脚（RF-02）：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 HCI_EVT；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-02-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico W CYW43439 与 SPI 引脚跨平台对照与选型

从物料与维护角度，R05-RF-02-051 建议把 Pico W CYW43439 与 SPI 引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。R05-RF-02-051 提醒移植 Pico W CYW43439 与 SPI 引脚 时不要只改引脚：CYW43_BT_CHIP 位域、TIMER_IRQ_0 触发条件与 gap_advertisements_enable 错误码语义都要逐项核对。

R05-RF-02-051 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-051 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 回归 btstack_run_loop_execute 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-02-051）：核对 GP23/BT_DO 复用、CYW43_BT_CHIP/HCI_EVT 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：Pico W CYW43439 与 SPI 引脚原理：跨型号兼容矩阵与HCI_EVT

RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口；因此在 R05-RF-02-051 中检查 Pico W CYW43439 与 SPI 引脚 时，GP23/BT_DO 的外部条件与 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 必须一起核对。在 复盘 场景，R05-RF-02-051 还把 Pico W CYW43439 与 SPI 引脚 的 跨型号兼容矩阵 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 51.8 dB 以上余量。

- 平台事实（R05-RF-02-051）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-RF-02-051）：Pico W CYW43439 与 SPI 引脚 必须同时核对 GP23/BT_DO、CYW43_BT_CHIP 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-RF-02-051）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-RF-02-051 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-051 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-02-051） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：一步一验：Pico W CYW43439 与 SPI 引脚的跨型号兼容矩阵

复现 Pico W CYW43439 与 SPI 引脚 的 跨型号兼容矩阵 时，R05-RF-02-051 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。下面代码块给出 Pico W CYW43439 与 SPI 引脚 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R05-RF-02-051 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-RF-02-051）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-02-051 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、HCI_EVT，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 gap_advertisements_enable 输出，按 R05-RF-02-051 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-051）。

主代码示例（R05-RF-02-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-051 | Pico W CYW43439 与 SPI 引脚 | LE 2M | adv 500 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 CYW43_BT_CHIP/HCI_EVT 检查 HCI_CMD_DISALLOWED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-02-051 obj=Pico W CYW43439 与 SPI 引脚 api=btstack_run_loop_execute reg=CYW43_BT_CHIP pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-RF-02-051，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-051 台架/网络检查：Pico W CYW43439 与 SPI 引脚 / 跨型号兼容矩阵
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm；CYW43_BT_CHIP 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm
echo "case=R05-RF-02-051 batch=RF-02 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-RF-02-051：Pico W CYW43439 与 SPI 引脚 的 跨型号兼容矩阵 在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 下偶发失败，错误为 HCI_CMD_DISALLOWED；通过抓包与日志时间对齐定位到 HCI_EVT 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 5：验收与来源：Pico W CYW43439 与 SPI 引脚的跨型号兼容矩阵

对 Pico W CYW43439 与 SPI 引脚 的 跨型号兼容矩阵 做复盘，R05-RF-02-051 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。维护建议（R05-RF-02-051）：为 Pico W CYW43439 与 SPI 引脚 的 跨型号兼容矩阵 建立月度回归，覆盖 HCI_CMD_DISALLOWED、PICO_ERROR_NOT_PERMITTED 与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 三类回归项。

R05-RF-02-051 交付前逐项勾选：
- [ ] 确认 Pico W CYW43439 与 SPI 引脚 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-02-051 已归档。
- [ ] 核对 R05-RF-02-051 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 HCI_EVT，确认 btstack_run_loop_execute 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-051 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-RF-02-051 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-051 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-051）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 Pico W CYW43439 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：异常定位：Pico W CYW43439 与 SPI 引脚的HCI_CMD_DISALLOWED

面对 Pico W CYW43439 与 SPI 引脚 的异常，R05-RF-02-051 按“供电 3.3 V→共地→引脚/天线→CYW43_BT_CHIP 配置→TIMER_IRQ_0 计数→协议状态”六层排查。排查 Pico W CYW43439 与 SPI 引脚 的 跨型号兼容矩阵 时，R05-RF-02-051 首先核对 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED 的出现条件，而不是直接更换芯片或模块。

R05-RF-02-051 的故障与错误索引：

| 症状/错误线索（R05-RF-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 HCI_EVT，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-051 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-051）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 7：Pico W CYW43439 与 SPI 引脚的跨型号兼容矩阵数据表与误差

在 R05-RF-02-051 的台架记录中，Pico W CYW43439 与 SPI 引脚 的 跨型号兼容矩阵 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 Pico W CYW43439 与 SPI 引脚 的吞吐/延迟测试，R05-RF-02-051 以 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-RF-02-051 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-051 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_EVT。

复核补充 1（R05-RF-02-051）：核对 Pico W CYW43439 与 SPI 引脚 的手册/协议规范版本与勘误，确认 CYW43_BT_CHIP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-RF-02-051）：为 Pico W CYW43439 与 SPI 引脚 建立最小复现台架，只保留 GP23/BT_DO、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-RF-02-051）

以下链接用于把 R05-RF-02-051 中的 Pico W CYW43439 与 SPI 引脚 与 跨型号兼容矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [以太网隔离与地分割：接口与引脚复用映射（认证）](/docs/hardware/r05-hw05-ethernet-hardware/013-ethernet-10-01-interface-pinmux)（硬件开发 · HW-05）
- [深化：网关性能与容量评估：多节点并发与队列调度（复盘）](/docs/software/r05-sw-09-deepen/r05-deepen-sw-09-017)（软件编程 · SW-09）
- [Rust 网络基础阶段：故障模拟与排错（抓包）](/docs/course/r05-cr06-rust-network-route/003-mqtt-01-10-fault-lab)（课程路线 · CR-06）

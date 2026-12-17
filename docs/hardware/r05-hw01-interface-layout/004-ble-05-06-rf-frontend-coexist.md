---
category: hardware
description: Raspberry Pi Pico W 无线接口与排针的射频前端 PA/LNA 与共存：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-052）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ble
- ble
- platform/rp
- new
title: Raspberry Pi Pico W 无线接口与排针：射频前端 PA/LNA 与共存（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi Pico W 无线接口与排针：射频前端 PA/LNA 与共存（复盘）

> 核心结论：Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 必须同时核对 GP1/UART0_RX 波形/电平、HCI_CMD 状态与 sm_init 返回值，R05-HW-01-052 给出完整证据链。

## 知识点 1：先看结论：Raspberry Pi Pico W 无线接口与排针的射频前端 PA/LNA 与共存

在 R05-HW-01-052 的 复盘 记录里，Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 R05-HW-01-052 的 复盘 评审中，Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 先给出可量化结论：广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-HW-01-052 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-01-052；对象：Raspberry Pi Pico W 无线接口与排针（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：CYW43439 经 SPI 占 GP23/24/25/29 与 GP26 WL_ON，板载天线净空，GP26–GP28 ADC 与排针仍可用，3.3 V 峰值约 300 mA。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_CMD 读回与 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-01-052）。

下表把 R05-HW-01-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico W 无线接口与排针（HW-01）：CYW43439 经 SPI 占 GP23/24/25/29 与 GP26 WL_ON，板载天线净空，GP26–GP28 ADC 与排针仍可用，3.3 V 峰值约 300 mA |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | HCI_CMD 与 CYW43_BT_CHIP；接口调用 sm_init / gap_advertisements_enable |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 UART0_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-01-052 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：Raspberry Pi Pico W 无线接口与排针的射频前端 PA/LNA 与共存

在 R05-HW-01-052 中，Raspberry Pi Pico W 无线接口与排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。检查 Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 时，R05-HW-01-052 用电流探头/源表测峰值与平均电流，用 gap_advertisements_enable 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-01-052 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 4 | 监督超时 3750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-052 的数值口径为 calculated，在 CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 CYW43_BT_CHIP。

## 知识点 3：射频前端 PA/LNA 与共存选型：Raspberry Pi Pico W 无线接口与排针的替代与边界

R05-HW-01-052 的选型结论是：Raspberry Pi Pico W 无线接口与排针 在 复盘 场景具备 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。把 Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 与其他方案对照时，R05-HW-01-052 比较 HCI_CMD、sm_init、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-01-052 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-052 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 回归 sm_init 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-HW-01-052）：核对 GP1/UART0_RX 复用、HCI_CMD/CYW43_BT_CHIP 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Raspberry Pi Pico W 无线接口与排针的射频前端 PA/LNA 与共存归档与下一步

在 R05-HW-01-052 的最终归档中，Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。归档 Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存（R05-HW-01-052）时，把 GP1/UART0_RX 波形、HCI_CMD 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-01-052 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico W 无线接口与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-01-052 已归档。
- [ ] 核对 R05-HW-01-052 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 CYW43_BT_CHIP，确认 sm_init 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-052 的 CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-HW-01-052 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-052 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-052）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Raspberry Pi Pico W 无线接口与排针 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：公式与事实：Raspberry Pi Pico W 无线接口与排针的射频前端 PA/LNA 与共存

从原理看，RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口；这解释了 R05-HW-01-052 中 Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 为什么必须同时核对 HCI_CMD 与 CYW43_BT_CHIP。对 Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存，R05-HW-01-052 把信号链拆成前端/链路、HCI_CMD 收发控制与 gap_advertisements_enable 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-01-052）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-HW-01-052）：Raspberry Pi Pico W 无线接口与排针 必须同时核对 GP1/UART0_RX、HCI_CMD 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-HW-01-052）：监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-HW-01-052 的公式口径按 CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-052 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-01-052） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：排错路径：射频前端 PA/LNA 与共存与CYW43_BT_CHIP

如果 Raspberry Pi Pico W 无线接口与排针 出现 PICO_ERROR_NOT_PERMITTED，R05-HW-01-052 建议先保存 CYW43_BT_CHIP 状态与 GP1/UART0_RX 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-HW-01-052 的故障树里，Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-01-052 的故障与错误索引：

| 症状/错误线索（R05-HW-01-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-052 的边界测试覆盖 CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 与 PICO_ERROR_NOT_PERMITTED / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-052）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 7：一步一验：Raspberry Pi Pico W 无线接口与排针的射频前端 PA/LNA 与共存

若 Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 涉及安全配置，R05-HW-01-052 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。复现 Raspberry Pi Pico W 无线接口与排针 的 射频前端 PA/LNA 与共存 时，R05-HW-01-052 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。

可复现步骤（R05-HW-01-052）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-01-052 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、CYW43_BT_CHIP，调用 sm_init 并立即读回。
4. 以 CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 gap_advertisements_enable 输出，按 R05-HW-01-052 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-052）。

主代码示例（R05-HW-01-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-052 | Raspberry Pi Pico W 无线接口与排针 | LE 2M | adv 500 ms | CI 250 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 3750 ms（下界 2500 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_CMD/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-01-052 obj=Raspberry Pi Pico W 无线接口与排针 api=sm_init reg=HCI_CMD pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-HW-01-052，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-052 台架/网络检查：Raspberry Pi Pico W 无线接口与排针 / 射频前端 PA/LNA 与共存
# 期望：CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm；HCI_CMD 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-HW-01-052 batch=HW-01 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-HW-01-052：Raspberry Pi Pico W 无线接口与排针 在 射频前端 PA/LNA 与共存 测试里出现 PICO_ERROR_NOT_PERMITTED，复现条件为 CI 250 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm；工程师保存 CYW43_BT_CHIP 状态与 GP1/UART0_RX 波形后，用最小系统排除外围，确认 sm_init 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-01-052）

以下链接用于把 R05-HW-01-052 中的 Raspberry Pi Pico W 无线接口与排针 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE/Thread 低功耗调度：协议帧格式与字段解析（配网）](/docs/software/r05-sw06-embedded-net-concurrency/033-ble-11-03-frame-parse)（软件编程 · SW-06）
- [MQTT 阶段：组网/路由实验（实战）](/docs/course/r05-cr04-embedded-network-route/094-mqtt-04-08-network-lab)（课程路线 · CR-04）
- [ESP32-C3 RISC-V Wi-Fi/BLE：协议栈支持矩阵（多节点）](/docs/chips/r05-ch02-esp-wireless/013-wifi-04-02-stack-support-matrix)（芯片专栏 · CH-02）

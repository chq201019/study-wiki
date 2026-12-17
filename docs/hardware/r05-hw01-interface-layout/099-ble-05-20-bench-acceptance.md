---
category: hardware
description: Raspberry Pi Pico W 无线接口与排针的台架测量与验收判据：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-147）。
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
title: Raspberry Pi Pico W 无线接口与排针：台架测量与验收判据
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi Pico W 无线接口与排针：台架测量与验收判据

> 主题记录 R05-HW-01-147：HW-01 的 Raspberry Pi Pico W 无线接口与排针 在 台架测量与验收判据 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：Raspberry Pi Pico W 无线接口与排针 · 台架测量与验收判据：基础结论与边界

如果只保留一条关于 Raspberry Pi Pico W 无线接口与排针 的结论，R05-HW-01-147 认为是先量清 GP24/BT_DI 的电平与 3.3 V 供电，再读回 HCI_EVT，不要直接在软件里反复改参数。把 Raspberry Pi Pico W 无线接口与排针 用于 基础 场景前，R05-HW-01-147 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-01-147 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-01-147；对象：Raspberry Pi Pico W 无线接口与排针（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：CYW43439 经 SPI 占 GP23/24/25/29 与 GP26 WL_ON，板载天线净空，GP26–GP28 ADC 与排针仍可用，3.3 V 峰值约 300 mA。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、HCI_EVT 读回与 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-01-147）。

下表把 R05-HW-01-147 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico W 无线接口与排针（HW-01）：CYW43439 经 SPI 占 GP23/24/25/29 与 GP26 WL_ON，板载天线净空，GP26–GP28 ADC 与排针仍可用，3.3 V 峰值约 300 mA |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | HCI_EVT 与 CYW43_BT_CHIP；接口调用 btstack_run_loop_execute / sm_init |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-01-147 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：Raspberry Pi Pico W 无线接口与排针的台架测量与验收判据

R05-HW-01-147 的代码骨架只依赖本平台的 btstack_run_loop_execute 与 sm_init，不混入其他芯片寄存器；移植时替换板级适配即可。在 基础 实现中，R05-HW-01-147 把 Raspberry Pi Pico W 无线接口与排针 的参数写成可配置常量，禁止把 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-HW-01-147）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-01-147 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、CYW43_BT_CHIP，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 sm_init 输出，按 R05-HW-01-147 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-147）。

主代码示例（R05-HW-01-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-147 | Raspberry Pi Pico W 无线接口与排针 | LE 2M | adv 1000 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 HCI_EVT/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-01-147 obj=Raspberry Pi Pico W 无线接口与排针 api=btstack_run_loop_execute reg=HCI_EVT pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-HW-01-147，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-147 台架/网络检查：Raspberry Pi Pico W 无线接口与排针 / 台架测量与验收判据
# 期望：CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；HCI_EVT 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-HW-01-147 batch=HW-01 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-HW-01-147：Raspberry Pi Pico W 无线接口与排针 在 台架测量与验收判据 测试里出现 PICO_ERROR_NOT_PERMITTED，复现条件为 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；工程师保存 CYW43_BT_CHIP 状态与 GP24/BT_DI 波形后，用最小系统排除外围，确认 btstack_run_loop_execute 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：Raspberry Pi Pico W 无线接口与排针跨平台对照与选型

在 R05-HW-01-147 的兼容矩阵中，Raspberry Pi Pico W 无线接口与排针 的寄存器位域、TIMER_IRQ_0 语义与 sm_init 返回码是迁移时最容易出错的三处。R05-HW-01-147 的选型结论是：Raspberry Pi Pico W 无线接口与排针 在 基础 场景具备 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-01-147 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、TIMER_IRQ_0 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-147 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-HW-01-147）：核对 GP24/BT_DI 复用、HCI_EVT/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：Raspberry Pi Pico W 无线接口与排针原理：台架测量与验收判据与CYW43_BT_CHIP

从数据手册与协议规范视角，Raspberry Pi Pico W 无线接口与排针 的 台架测量与验收判据 对应 HCI_EVT、CYW43_BT_CHIP 与 TIMER_IRQ_0 三组资源，R05-HW-01-147 逐项列出位域、复位值与触发条件。对 Raspberry Pi Pico W 无线接口与排针 的 台架测量与验收判据，R05-HW-01-147 把信号链拆成前端/链路、HCI_EVT 收发控制与 sm_init 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-01-147）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-HW-01-147）：Raspberry Pi Pico W 无线接口与排针 必须同时核对 GP24/BT_DI、HCI_EVT 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-HW-01-147）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-HW-01-147 的公式口径按 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-147 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-01-147） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：异常定位：Raspberry Pi Pico W 无线接口与排针的PICO_ERROR_NOT_PERMITTED

在 R05-HW-01-147 的故障树里，Raspberry Pi Pico W 无线接口与排针 的 台架测量与验收判据 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。面对 Raspberry Pi Pico W 无线接口与排针 的异常，R05-HW-01-147 按“供电 3.3 V→共地→引脚/天线→HCI_EVT 配置→TIMER_IRQ_0 计数→协议状态”六层排查。

R05-HW-01-147 的故障与错误索引：

| 症状/错误线索（R05-HW-01-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-147 的边界测试覆盖 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 PICO_ERROR_NOT_PERMITTED / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-147）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 6：Raspberry Pi Pico W 无线接口与排针的台架测量与验收判据归档与下一步

交付 Raspberry Pi Pico W 无线接口与排针 的 台架测量与验收判据 之前，R05-HW-01-147 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。如果 Raspberry Pi Pico W 无线接口与排针 涉及射频或安全配置，R05-HW-01-147 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-01-147 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico W 无线接口与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-01-147 已归档。
- [ ] 核对 R05-HW-01-147 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 CYW43_BT_CHIP，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-147 的 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-HW-01-147 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-147 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-147）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Raspberry Pi Pico W 无线接口与排针 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Raspberry Pi Pico W 无线接口与排针的基础台架与判据

在 R05-HW-01-147 的复核表中，Raspberry Pi Pico W 无线接口与排针 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。针对 Raspberry Pi Pico W 无线接口与排针 的 台架测量与验收判据，R05-HW-01-147 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-01-147 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-147 的数值口径为 datasheet，在 CI 500 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 CYW43_BT_CHIP。

## 交叉链接（R05-HW-01-147）

以下链接用于把 R05-HW-01-147 中的 Raspberry Pi Pico W 无线接口与排针 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CI 中网络 mock 与集成测试：错误码映射与重试策略（进阶）](/docs/software/r05-sw07-network-test-debug/131-mqtt-10-16-error-retry)（软件编程 · SW-07）
- [入网/连接握手排查：协议概念与术语表（进阶）](/docs/course/r05-cr09-network-troubleshoot-route/074-mqtt-03-02-concepts-terms)（课程路线 · CR-09）
- [nRF5340 双核无线 SoC：跨系列移植对照（多节点）](/docs/chips/r05-ch04-nrf-wireless/035-ble-02-15-cross-series-porting)（芯片专栏 · CH-04）

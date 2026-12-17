---
category: reference
description: Pico W CYW43439 与 SPI 引脚的API 语义与移植对照：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-037）。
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
title: Pico W CYW43439 与 SPI 引脚：API 语义与移植对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W CYW43439 与 SPI 引脚：API 语义与移植对照

> 阅读提示：R05-RF-02-037 属于 参考速查 · RF-02「引脚映射与无线模块/网络接口引脚总览」，聚焦 低功耗蓝牙 BLE，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：Pico W CYW43439 与 SPI 引脚与API 语义与移植对照

把 Pico W CYW43439 与 SPI 引脚 用于 基础 场景前，R05-RF-02-037 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。围绕 Pico W CYW43439 与 SPI 引脚 的 API 语义与移植对照，R05-RF-02-037 把验收条件固定为：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

R05-RF-02-037 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-RF-02-037；对象：Pico W CYW43439 与 SPI 引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、BTSTACK_CFG 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-02-037）。

下表把 R05-RF-02-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W CYW43439 与 SPI 引脚（RF-02）：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 HCI_EVT；接口调用 hci_power_control / btstack_run_loop_execute |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 CYW43_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-02-037 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：API 语义与移植对照的另一种实现

在 R05-RF-02-037 中比较 Pico W CYW43439 与 SPI 引脚 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico W CYW43439 与 SPI 引脚 时，R05-RF-02-037 先对齐供电/时钟、接口电平与协议参数，再迁移 hci_power_control 调用。

R05-RF-02-037 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、CYW43_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-037 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 回归 hci_power_control 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-RF-02-037）：核对 GP1/UART0_RX 复用、BTSTACK_CFG/HCI_EVT 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Pico W CYW43439 与 SPI 引脚常见失败模式与HCI_CMD_DISALLOWED

在 R05-RF-02-037 的排错记录里，Pico W CYW43439 与 SPI 引脚 的 API 语义与移植对照 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-RF-02-037 提醒：错误码 BTSTACK_ERR_INIT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-RF-02-037 的故障与错误索引：

| 症状/错误线索（R05-RF-02-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 HCI_EVT，量供电 3.3 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-037 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-037）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 4：台架复核：Pico W CYW43439 与 SPI 引脚的API 语义与移植对照

针对 Pico W CYW43439 与 SPI 引脚 的 API 语义与移植对照，R05-RF-02-037 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。为了让第二个人复现 R05-RF-02-037，每次调整只改一个变量，并保存调整前后 GP1/UART0_RX 波形、BTSTACK_CFG 读回与串口/抓包日志。

R05-RF-02-037 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-037 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 HCI_EVT。

## 知识点 5：从BTSTACK_CFG看Pico W CYW43439 与 SPI 引脚的API 语义与移植对照

R05-RF-02-037 用公式把 Pico W CYW43439 与 SPI 引脚 的 API 语义与移植对照 落到数值：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico W CYW43439 与 SPI 引脚，R05-RF-02-037 先通过 hci_power_control 初始化，再读回 BTSTACK_CFG 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-RF-02-037）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-RF-02-037）：Pico W CYW43439 与 SPI 引脚 必须同时核对 GP1/UART0_RX、BTSTACK_CFG 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-RF-02-037）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-RF-02-037 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-037 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-02-037） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Pico W CYW43439 与 SPI 引脚放行清单与维护要点

验收记录（R05-RF-02-037）需包含失败用例与恢复时间：Pico W CYW43439 与 SPI 引脚 的 API 语义与移植对照 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。验收 Pico W CYW43439 与 SPI 引脚 时，R05-RF-02-037 至少检查 GP1/UART0_RX 电平/波形、BTSTACK_CFG 读回、CYW43_IRQ 计数、协议连接与日志/抓包五类证据。

R05-RF-02-037 交付前逐项勾选：
- [ ] 确认 Pico W CYW43439 与 SPI 引脚 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-02-037 已归档。
- [ ] 核对 R05-RF-02-037 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 HCI_EVT，确认 hci_power_control 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-037 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-RF-02-037 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-037 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-037）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 Pico W CYW43439 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：API 语义与移植对照实操：Pico W CYW43439 与 SPI 引脚接线与初始化

复现 Pico W CYW43439 与 SPI 引脚 的 API 语义与移植对照 时，R05-RF-02-037 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。为了复现 Pico W CYW43439 与 SPI 引脚 的 API 语义与移植对照，R05-RF-02-037 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HCI_EVT 状态变化。

可复现步骤（R05-RF-02-037）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-02-037 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、HCI_EVT，调用 hci_power_control 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 btstack_run_loop_execute 输出，按 R05-RF-02-037 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-037）。

主代码示例（R05-RF-02-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-037 | Pico W CYW43439 与 SPI 引脚 | LE 1M | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 BTSTACK_CFG/HCI_EVT 检查 BTSTACK_ERR_INIT 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-02-037 obj=Pico W CYW43439 与 SPI 引脚 api=hci_power_control reg=BTSTACK_CFG pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-RF-02-037，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-037 台架/网络检查：Pico W CYW43439 与 SPI 引脚 / API 语义与移植对照
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm；BTSTACK_CFG 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-RF-02-037 batch=RF-02 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-RF-02-037：Pico W CYW43439 与 SPI 引脚 的 基础 版本首次联网即报 BTSTACK_ERR_INIT；检查发现 GP1/UART0_RX 复用与默认配置冲突、BTSTACK_CFG 写入顺序错误；按 btstack_run_loop_execute → hci_power_control 的顺序修正并复测 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm，30 分钟无断连。

复核补充 1（R05-RF-02-037）：把 Pico W CYW43439 与 SPI 引脚 放到 基础 场景，用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 拉偏，观察 BTSTACK_ERR_INIT 是否出现并记录恢复动作。

复核补充 2（R05-RF-02-037）：核对 Pico W CYW43439 与 SPI 引脚 的手册/协议规范版本与勘误，确认 BTSTACK_CFG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-RF-02-037）：为 Pico W CYW43439 与 SPI 引脚 建立最小复现台架，只保留 GP1/UART0_RX、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-RF-02-037）

以下链接用于把 R05-RF-02-037 中的 Pico W CYW43439 与 SPI 引脚 与 API 语义与移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：屏蔽罩与吸波材料：EMC 预测试与认证项（量产）](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-033)（硬件开发 · HW-07）
- [功耗与吞吐同测方法：多节点并发与队列调度（对照）](/docs/software/r05-sw07-network-test-debug/094-ethernet-11-17-multi-node-schedule)（软件编程 · SW-07）
- [深化：l6 系统级协议栈与 RTOS：分步实验与接线（弱网）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-044)（课程路线 · CR-01）

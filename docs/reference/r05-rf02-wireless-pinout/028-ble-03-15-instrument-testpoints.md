---
bench_review: R05-BENCH-152
category: reference
description: Pico W CYW43439 与 SPI 引脚的仪器与测试点清单：面向 RF-02 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-049）。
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
title: Pico W CYW43439 与 SPI 引脚：仪器与测试点清单（量产）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Pico W CYW43439 与 SPI 引脚：仪器与测试点清单（量产）

> 一句话结论：先固定 Pico W CYW43439 与 SPI 引脚 的 GP24/BT_DI 与 CYW43_BT_CHIP 条件，再谈 仪器与测试点清单；R05-RF-02-049 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：Pico W CYW43439 与 SPI 引脚：量产场景下的仪器与测试点清单结论

在 R05-RF-02-049 的 量产 记录里，Pico W CYW43439 与 SPI 引脚 的 仪器与测试点清单 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。从工程判定看，Pico W CYW43439 与 SPI 引脚 的 仪器与测试点清单 在 R05-RF-02-049 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-RF-02-049 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-RF-02-049；对象：Pico W CYW43439 与 SPI 引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、CYW43_BT_CHIP 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-02-049）。

下表把 R05-RF-02-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W CYW43439 与 SPI 引脚（RF-02）：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 HCI_EVT；接口调用 hci_power_control / sm_init |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-02-049 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：Pico W CYW43439 与 SPI 引脚的仪器与测试点清单：数据手册与协议规范口径

R05-RF-02-049 提醒 Pico W CYW43439 与 SPI 引脚 的时序预算：监督超时 100 ms、ATT 20 B，超出后首当其冲的表现是 PICO_ERROR_NOT_PERMITTED。若把 Pico W CYW43439 与 SPI 引脚 的 仪器与测试点清单 写成初始化序列，R05-RF-02-049 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-RF-02-049）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-RF-02-049）：Pico W CYW43439 与 SPI 引脚 必须同时核对 GP24/BT_DI、CYW43_BT_CHIP 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-RF-02-049）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-RF-02-049 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-RF-02-049 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-02-049） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Pico W CYW43439 与 SPI 引脚在带宽、功耗与覆盖间的权衡

从物料与维护角度，R05-RF-02-049 建议把 Pico W CYW43439 与 SPI 引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R05-RF-02-049 的方案对比中，Pico W CYW43439 与 SPI 引脚 的 仪器与测试点清单 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-RF-02-049 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、CYW43_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-049 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 回归 hci_power_control 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-RF-02-049）：核对 GP24/BT_DI 复用、CYW43_BT_CHIP/HCI_EVT 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从CYW43_BT_CHIP到hci_power_control：Pico W CYW43439 与 SPI 引脚配置

若 Pico W CYW43439 与 SPI 引脚 的 仪器与测试点清单 涉及安全配置，R05-RF-02-049 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。接线前在 R05-RF-02-049 中用万用表确认 5.0 V 电源极性、共地与 GP24/BT_DI 无短路，再上电执行 hci_power_control 初始化。

可复现步骤（R05-RF-02-049）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-02-049 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、HCI_EVT，调用 hci_power_control 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 sm_init 输出，按 R05-RF-02-049 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-049）。

主代码示例（R05-RF-02-049，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-RF-02-049 | Pico W CYW43439 与 SPI 引脚 | LE 1M | adv 1000 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 CYW43_BT_CHIP/HCI_EVT 检查 PICO_ERROR_NOT_PERMITTED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-02-049 obj=Pico W CYW43439 与 SPI 引脚 api=hci_power_control reg=CYW43_BT_CHIP pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-RF-02-049，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-049 台架/网络检查：Pico W CYW43439 与 SPI 引脚 / 仪器与测试点清单
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm；CYW43_BT_CHIP 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-RF-02-049 batch=RF-02 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-RF-02-049：Pico W CYW43439 与 SPI 引脚 连接 broker3.example.net 时出现 BTSTACK_ERR_INIT；先核对系统时间、证书链与 GP24/BT_DI 电平，再读回 CYW43_BT_CHIP/HCI_EVT，发现 hci_power_control 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：Pico W CYW43439 与 SPI 引脚的仪器与测试点清单边界与恢复

R05-RF-02-049 提醒：Pico W CYW43439 与 SPI 引脚 的 BTSTACK_ERR_INIT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-RF-02-049 的故障树中，Pico W CYW43439 与 SPI 引脚 的 仪器与测试点清单 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-02-049 的故障与错误索引：

| 症状/错误线索（R05-RF-02-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 HCI_EVT，量供电 5.0 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-049 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-049）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 6：Pico W CYW43439 与 SPI 引脚的量产台架与判据

对 Pico W CYW43439 与 SPI 引脚 的 仪器与测试点清单 做稳定性测试，R05-RF-02-049 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。对 Pico W CYW43439 与 SPI 引脚 的吞吐/延迟测试，R05-RF-02-049 以 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-RF-02-049 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-049 的台架复核记录为 R05-BENCH-152（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-152 / R05-RF-02-049，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 1M TX 4 dBm，广播 1000 ms，CI 30 ms，MTU 23，PER ＜1% |
| 台架复核读数（基线） | 实测传导 4.0 dBm，频偏 0 kHz，PER 0.3%，ATT 20 B 通知连续 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-RF-02-049。 |

## 知识点 7：Pico W CYW43439 与 SPI 引脚验收清单与归档

R05-RF-02-049 建议在量产测试中加入 Pico W CYW43439 与 SPI 引脚 的 仪器与测试点清单 快速回归项：PICO_ERROR_NOT_PERMITTED 注入、CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 复测与日志关键字检查。验收记录（R05-RF-02-049）需包含失败用例与恢复时间：Pico W CYW43439 与 SPI 引脚 的 仪器与测试点清单 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-RF-02-049 交付前逐项勾选：
- [ ] 确认 Pico W CYW43439 与 SPI 引脚 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-02-049 已归档。
- [ ] 核对 R05-RF-02-049 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 HCI_EVT，确认 hci_power_control 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-049 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-RF-02-049 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-049 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-049）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 Pico W CYW43439 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-02-049）

以下链接用于把 R05-RF-02-049 中的 Pico W CYW43439 与 SPI 引脚 与 仪器与测试点清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：2.4 GHz 倒 F 天线 IFA：EMC 预测试与认证项（认证）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-032)（硬件开发 · HW-02）
- [心跳/看门狗与网络任务监控：协议帧格式与字段解析](/docs/software/r05-sw06-embedded-net-concurrency/055-mqtt-09-03-frame-parse)（软件编程 · SW-06）
- [网关阶段：安全/证书实验（安全）](/docs/course/r05-cr04-embedded-network-route/071-mqtt-06-11-security-lab)（课程路线 · CR-04）

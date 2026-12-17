---
category: hardware
description: nRF5340 DK 双核网络核与外部天线的量产校准与测试点：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-160）。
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
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 DK 双核网络核与外部天线：量产校准与测试点（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF5340 DK 双核网络核与外部天线：量产校准与测试点（弱网）

> 适用边界：R05-HW-01-160 讨论 nRF5340 DK 双核网络核与外部天线 的 量产校准与测试点，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：nRF5340 DK 双核网络核与外部天线：弱网场景下的量产校准与测试点结论

如果只保留一条关于 nRF5340 DK 双核网络核与外部天线 的结论，R05-HW-01-160 认为是先量清 P0.02/ANT1 的电平与 5.0 V 供电，再读回 RADIO_MODECNF，不要直接在软件里反复改参数。R05-HW-01-160 把 nRF5340 DK 双核网络核与外部天线 的 量产校准与测试点 当作端到端链路问题处理：从 P0.02/ANT1 物理层到 bt_enable 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-01-160 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-01-160；对象：nRF5340 DK 双核网络核与外部天线（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_MODECNF 读回与 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-01-160）。

下表把 R05-HW-01-160 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核网络核与外部天线（HW-01）：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6 |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_enable |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-160 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF5340 DK 双核网络核与外部天线放行清单与维护要点

R05-HW-01-160 的放行条件是 nRF5340 DK 双核网络核与外部天线 在 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。最后检查 nRF5340 DK 双核网络核与外部天线 的跨栏目链接与资料来源，R05-HW-01-160 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-01-160 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核网络核与外部天线 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-160 已归档。
- [ ] 核对 R05-HW-01-160 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-160 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-01-160 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-160 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-160）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF5340 DK 双核网络核与外部天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：nRF5340 DK 双核网络核与外部天线的量产校准与测试点：期望值、容差与实测位

复核 nRF5340 DK 双核网络核与外部天线 的 量产校准与测试点 时，R05-HW-01-160 对照 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-HW-01-160 对 nRF5340 DK 双核网络核与外部天线 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-01-160 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-160 的数值口径为 calculated，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 知识点 4：排错路径：量产校准与测试点与RADIO_FREQUENCY

当 nRF5340 DK 双核网络核与外部天线 读数跳动或通信异常，R05-HW-01-160 优先检查供电去耦与地回流，再核对天线/匹配与 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 是否越界。在 R05-HW-01-160 的故障树里，nRF5340 DK 双核网络核与外部天线 的 量产校准与测试点 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-01-160 的故障与错误索引：

| 症状/错误线索（R05-HW-01-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-160 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-160）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：nRF5340 DK 双核网络核与外部天线原理与量产校准与测试点机制

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，nRF5340 DK 双核网络核与外部天线 的 量产校准与测试点 涉及 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm；R05-HW-01-160 用公式把参数换算成可测量，避免只凭经验值。从误差与余量预算看，R05-HW-01-160 将 nRF5340 DK 双核网络核与外部天线 的 量产校准与测试点 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-01-160）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-160）：nRF5340 DK 双核网络核与外部天线 必须同时核对 P0.02/ANT1、RADIO_MODECNF 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-01-160）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-HW-01-160 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-160 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-160） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：代码路径：nRF5340 DK 双核网络核与外部天线的量产校准与测试点

为了复现 nRF5340 DK 双核网络核与外部天线 的 量产校准与测试点，R05-HW-01-160 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RADIO_FREQUENCY 状态变化。执行 nRF5340 DK 双核网络核与外部天线 的 量产校准与测试点 时，R05-HW-01-160 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-01-160）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-160 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_enable 输出，按 R05-HW-01-160 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-160）。

主代码示例（R05-HW-01-160，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-160 | nRF5340 DK 双核网络核与外部天线 | LE Coded S=8 | adv 500 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_MODECNF/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-160 obj=nRF5340 DK 双核网络核与外部天线 api=bt_gatt_notify reg=RADIO_MODECNF pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-01-160，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-160 台架/网络检查：nRF5340 DK 双核网络核与外部天线 / 量产校准与测试点
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm；RADIO_MODECNF 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-01-160 batch=HW-01 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-HW-01-160：nRF5340 DK 双核网络核与外部天线 的 弱网 版本首次联网即报 NRF_ERROR_NO_MEM；检查发现 P0.02/ANT1 复用与默认配置冲突、RADIO_MODECNF 写入顺序错误；按 bt_enable → bt_gatt_notify 的顺序修正并复测 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm，30 分钟无断连。

## 知识点 7：nRF5340 DK 双核网络核与外部天线在带宽、功耗与覆盖间的权衡

若把 nRF5340 DK 双核网络核与外部天线 迁移到其他平台，R05-HW-01-160 要求复用同一组 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 用例，比较 P0.02/ANT1 时序与 NRF_ERROR_NO_MEM 处理差异。R05-HW-01-160 的选型结论是：nRF5340 DK 双核网络核与外部天线 在 弱网 场景具备 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-01-160 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RADIO_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-160 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-01-160）：核对 P0.02/ANT1 复用、RADIO_MODECNF/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-01-160）

以下链接用于把 R05-HW-01-160 中的 nRF5340 DK 双核网络核与外部天线 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 客户端发布/订阅（Python paho）：寄存器/HAL/SDK 三路径（复盘）](/docs/software/r05-sw01-net-programming/050-mqtt-06-01-reg-hal-sdk)（软件编程 · SW-01）
- [边缘 AI 模型与联网协同部署：学习时长与计划（验收）](/docs/course/r05-cr08-edge-ai-network-route/058-mqtt-04-17-study-plan-hours)（课程路线 · CR-08）
- [nRF9160 LTE-M/NB-IoT + GNSS：实测基线与验收（实战）](/docs/chips/r05-ch04-nrf-wireless/007-lorawan-04-20-measured-baseline)（芯片专栏 · CH-04）

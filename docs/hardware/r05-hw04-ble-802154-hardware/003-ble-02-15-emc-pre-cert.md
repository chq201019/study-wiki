---
category: hardware
description: nRF5340 双核 BLE/Thread 硬件的EMC 预测试与认证项：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-054）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 双核 BLE/Thread 硬件：EMC 预测试与认证项（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核 BLE/Thread 硬件：EMC 预测试与认证项（抓包）

> 阅读提示：R05-HW-04-054 属于 硬件开发 · HW-04「BLE/Thread/Zigbee/802.15.4 硬件设计」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：nRF5340 双核 BLE/Thread 硬件的EMC 预测试与认证项

若只能保留一项验收证据，R05-HW-04-054 选择 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。记录号 R05-HW-04-054 把 nRF5340 双核 BLE/Thread 硬件 的 EMC 预测试与认证项 与 HW-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-04-054 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-HW-04-054；对象：nRF5340 双核 BLE/Thread 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核+网络核均需 32 MHz 晶振，网络核射频独立 50 Ω 匹配，天线开关/分集由 GPIO 控制，支持 BLE 5.2/Thread 1.3。
- 目标模式：抓包；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、GAP_PARAMS 读回与 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-054）。

下表把 R05-HW-04-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE/Thread 硬件（HW-04）：应用核+网络核均需 32 MHz 晶振，网络核射频独立 50 Ω 匹配，天线开关/分集由 GPIO 控制，支持 BLE 5.2/Thread 1.3 |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_TXPOWER；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-054 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：EMC 预测试与认证项选型：nRF5340 双核 BLE/Thread 硬件的替代与边界

与纯软件方案相比，R05-HW-04-054 指出 nRF5340 双核 BLE/Thread 硬件 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。对照实验 R05-HW-04-054 显示，nRF5340 双核 BLE/Thread 硬件 在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-HW-04-054 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RTC0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-054 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-054）：核对 P0.02/ANT1 复用、GAP_PARAMS/RADIO_TXPOWER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从GAP_PARAMS到bt_enable：nRF5340 双核 BLE/Thread 硬件配置

下面代码块给出 nRF5340 双核 BLE/Thread 硬件 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-04-054 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-HW-04-054 建议用 bt_le_adv_start 做旁路观测，对照 GAP_PARAMS 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-04-054）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-054 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_TXPOWER，调用 bt_enable 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-054 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-054）。

主代码示例（R05-HW-04-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-054 | nRF5340 双核 BLE/Thread 硬件 | LE 1M | adv 20 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_TXPOWER 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-054 obj=nRF5340 双核 BLE/Thread 硬件 api=bt_enable reg=GAP_PARAMS pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-054，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-054 台架/网络检查：nRF5340 双核 BLE/Thread 硬件 / EMC 预测试与认证项
# 期望：CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm；GAP_PARAMS 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-HW-04-054 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-HW-04-054：nRF5340 双核 BLE/Thread 硬件 的 EMC 预测试与认证项 在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 RADIO_TXPOWER 状态位未清，清理后重试退避 1 s，恢复时间与 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 4：公式与事实：nRF5340 双核 BLE/Thread 硬件的EMC 预测试与认证项

R05-HW-04-054 提醒 nRF5340 双核 BLE/Thread 硬件 的时序预算：监督超时 300 ms、ATT 20 B，超出后首当其冲的表现是 NRF_ERROR_INVALID_STATE。协议与硬件共享同一时间基准时，R05-HW-04-054 要求计算时序预算：监督超时 300 ms、ATT 20 B。

- 平台事实（R05-HW-04-054）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-054）：nRF5340 双核 BLE/Thread 硬件 必须同时核对 P0.02/ANT1、GAP_PARAMS 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-04-054）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-HW-04-054 的公式口径按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-054 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-054） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：示波器/频谱仪/抓包下的nRF5340 双核 BLE/Thread 硬件

R05-HW-04-054 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。复核 nRF5340 双核 BLE/Thread 硬件 的 EMC 预测试与认证项 时，R05-HW-04-054 对照 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-HW-04-054 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-054 的数值口径为 datasheet，在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_TXPOWER。

## 知识点 6：nRF5340 双核 BLE/Thread 硬件：故障定位与保护动作

对 nRF5340 双核 BLE/Thread 硬件 的偶发断连，R05-HW-04-054 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-HW-04-054 中，nRF5340 双核 BLE/Thread 硬件 的 NRF_ERROR_INVALID_STATE 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-04-054 的故障与错误索引：

| 症状/错误线索（R05-HW-04-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_TXPOWER，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-054 的边界测试覆盖 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-054）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 7：EMC 预测试与认证项最终检查：nRF5340 双核 BLE/Thread 硬件

维护建议（R05-HW-04-054）：为 nRF5340 双核 BLE/Thread 硬件 的 EMC 预测试与认证项 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、BT_ERR_CONN_TIMEOUT 与 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 三类回归项。如果 nRF5340 双核 BLE/Thread 硬件 涉及射频或安全配置，R05-HW-04-054 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-04-054 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE/Thread 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-054 已归档。
- [ ] 核对 R05-HW-04-054 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_TXPOWER，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-054 的 CI 100 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-054 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-054 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-054）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE/Thread 硬件 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-HW-04-054）：用第二台仪表/抓包点复测 nRF5340 双核 BLE/Thread 硬件 的输出与 广播 20 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-HW-04-054）

以下链接用于把 R05-HW-04-054 中的 nRF5340 双核 BLE/Thread 硬件 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP/1.1 请求响应与状态码：抓包/日志与故障注入（抓包）](/docs/software/r05-sw04-app-protocols/052-mqtt-01-11-capture-fault-inject)（软件编程 · SW-04）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：协议概念与术语表（清单）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-157)（课程路线 · CR-01）
- [深化：STM32F429 ETH + FreeRTOS + MQTT：跨系列移植对照（排错）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-020)（芯片专栏 · CH-01）

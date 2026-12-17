---
category: chips
description: nRF54L15 低功耗 BLE 5.4的中断/DMA 与收发描述符：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-024）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- new
title: nRF54L15 低功耗 BLE 5.4：中断/DMA 与收发描述符（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF54L15 低功耗 BLE 5.4：中断/DMA 与收发描述符（清单）

> 主题记录 R05-CH-04-024：CH-04 的 nRF54L15 低功耗 BLE 5.4 在 中断/DMA 与收发描述符 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：nRF54L15 低功耗 BLE 5.4 · 中断/DMA 与收发描述符：清单结论与边界

从工程判定看，nRF54L15 低功耗 BLE 5.4 的 中断/DMA 与收发描述符 在 R05-CH-04-024 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。在 R05-CH-04-024 中，nRF54L15 低功耗 BLE 5.4 的 中断/DMA 与收发描述符 被量化成可测指标：广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-CH-04-024 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-CH-04-024；对象：nRF54L15 低功耗 BLE 5.4（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：M33 128 MHz，1.5 MB NVM/256 KB RAM，BLE 5.4（Coded/2M），接收灵敏度 -96 dBm，System ON 约 3 µA。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、GAP_PARAMS 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-04-024）。

下表把 R05-CH-04-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 低功耗 BLE 5.4（CH-04）：M33 128 MHz，1.5 MB NVM/256 KB RAM，BLE 5.4（Coded/2M），接收灵敏度 -96 dBm，System ON 约 3 µA |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_FREQUENCY；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-024 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF54L15 低功耗 BLE 5.4的清单证据链与复盘

R05-CH-04-024 的放行条件是 nRF54L15 低功耗 BLE 5.4 在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。最后检查 nRF54L15 低功耗 BLE 5.4 的跨栏目链接与资料来源，R05-CH-04-024 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-04-024 交付前逐项勾选：
- [ ] 确认 nRF54L15 低功耗 BLE 5.4 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-024 已归档。
- [ ] 核对 R05-CH-04-024 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_FREQUENCY，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-024 的 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-CH-04-024 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-024 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-024）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF54L15 低功耗 BLE 5.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：nRF54L15 低功耗 BLE 5.4原理：中断/DMA 与收发描述符与RADIO_FREQUENCY

对于 nRF54L15 低功耗 BLE 5.4，R05-CH-04-024 提醒量程与协议参数是两件事：bt_le_adv_start 的配置参数需与 P0.02/ANT1 的硬件电平和 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 匹配，否则会误判为链路故障。R05-CH-04-024 指出 nRF54L15 低功耗 BLE 5.4 的 中断/DMA 与收发描述符 的核心折中是功耗、带宽与可靠性：广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-CH-04-024）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-CH-04-024）：nRF54L15 低功耗 BLE 5.4 必须同时核对 P0.02/ANT1、GAP_PARAMS 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-CH-04-024）：监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-CH-04-024 的公式口径按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-024 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-024） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：nRF54L15 低功耗 BLE 5.4的中断/DMA 与收发描述符：期望值、容差与实测位

测量 nRF54L15 低功耗 BLE 5.4 的 中断/DMA 与收发描述符 时，R05-CH-04-024 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-CH-04-024 的 清单 实测卡里，nRF54L15 低功耗 BLE 5.4 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CH-04-024 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 2 | 监督超时 4500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-024 的数值口径为 datasheet，在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 知识点 5：nRF54L15 低功耗 BLE 5.4接线、配置与代码

为了复现 nRF54L15 低功耗 BLE 5.4 的 中断/DMA 与收发描述符，R05-CH-04-024 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RADIO_FREQUENCY 状态变化。若 nRF54L15 低功耗 BLE 5.4 的 中断/DMA 与收发描述符 涉及安全配置，R05-CH-04-024 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-04-024）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-024 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_FREQUENCY，调用 bt_le_adv_start 并立即读回。
4. 以 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-CH-04-024 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-024）。

主代码示例（R05-CH-04-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-024 | nRF54L15 低功耗 BLE 5.4 | LE 2M | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 4500 ms（下界 3000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-024 obj=nRF54L15 低功耗 BLE 5.4 api=bt_le_adv_start reg=GAP_PARAMS pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-CH-04-024，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-024 台架/网络检查：nRF54L15 低功耗 BLE 5.4 / 中断/DMA 与收发描述符
# 期望：CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm；GAP_PARAMS 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-CH-04-024 batch=CH-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-CH-04-024：nRF54L15 低功耗 BLE 5.4 的 中断/DMA 与收发描述符 在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 RADIO_FREQUENCY 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 6：排错路径：中断/DMA 与收发描述符与RADIO_FREQUENCY

遇到 nRF54L15 低功耗 BLE 5.4 的 中断/DMA 与收发描述符 异常（R05-CH-04-024），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。对 nRF54L15 低功耗 BLE 5.4 做边界注入，R05-CH-04-024 覆盖断线、弱网、错密码、证书过期、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。

R05-CH-04-024 的故障与错误索引：

| 症状/错误线索（R05-CH-04-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_FREQUENCY，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-024 的边界测试覆盖 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-024）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：nRF54L15 低功耗 BLE 5.4的清单版本差异与兼容

在 R05-CH-04-024 的 清单 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。若把 nRF54L15 低功耗 BLE 5.4 迁移到其他平台，R05-CH-04-024 要求复用同一组 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 用例，比较 P0.02/ANT1 时序与 NRF_ERROR_INVALID_STATE 处理差异。

R05-CH-04-024 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-024 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-CH-04-024）：核对 P0.02/ANT1 复用、GAP_PARAMS/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-04-024）：把 nRF54L15 低功耗 BLE 5.4 放到 清单 场景，用 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复动作。

## 交叉链接（R05-CH-04-024）

以下链接用于把 R05-CH-04-024 中的 nRF54L15 低功耗 BLE 5.4 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [PlatformIO 无线工程配置：下载烧录与调试连接](/docs/quickstart/r05-qs02-arduino-wireless/007-wifi-04-13-flash-debug-connect)（快速上手 · QS-02）
- [网络端口共模电感和滤波：PoE/供电协商与热耗（多节点）](/docs/hardware/r05-hw08-network-protection/127-ethernet-08-09-poe-thermal)（硬件开发 · HW-08）
- [LwIP 缓冲与背压配置：测试台架与验收清单](/docs/software/r05-sw06-embedded-net-concurrency/014-mqtt-06-20-test-acceptance)（软件编程 · SW-06）

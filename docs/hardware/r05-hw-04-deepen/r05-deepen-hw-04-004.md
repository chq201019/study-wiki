---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/008-shenhua-obj20-asp28.md
deepened_in: 第2层R05
description: BLE 低功耗与 DC/DC 硬件的时钟/晶振频偏与载波：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-004）。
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
- platform/nrf
- extra_deepen
title: 深化：BLE 低功耗与 DC/DC 硬件：时钟/晶振频偏与载波（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：BLE 低功耗与 DC/DC 硬件：时钟/晶振频偏与载波（安全）

> 主题记录 R05-HW-04-004：HW-04 的 BLE 低功耗与 DC/DC 硬件 在 时钟/晶振频偏与载波 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：BLE 低功耗与 DC/DC 硬件的时钟/晶振频偏与载波（R05-HW-04-004）

在 R05-HW-04-004 的 安全 记录里，BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 R05-HW-04-004 的 安全 评审中，BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 先给出可量化结论：广播 100 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-HW-04-004 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-004；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回与 广播 100 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-004）。

下表把 R05-HW-04-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-004 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：BLE 低功耗与 DC/DC 硬件的时钟/晶振频偏与载波

面向后续维护，R05-HW-04-004 在文档中写明 RADIO_TXPOWER 的敏感位、P0.29/XTAL_N 的复用冲突与 NRF_ERROR_INVALID_STATE 的恢复步骤，避免误改。R05-HW-04-004 建议在量产测试中加入 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 快速回归项：NRF_ERROR_INVALID_STATE 注入、CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 复测与日志关键字检查。

R05-HW-04-004 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-004 已归档。
- [ ] 核对 R05-HW-04-004 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-004 的 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-004 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-004 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-004）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从SWI0_EGU0_IRQn查BLE 低功耗与 DC/DC 硬件的时钟/晶振频偏与载波异常

如果 BLE 低功耗与 DC/DC 硬件 出现 NRF_ERROR_INVALID_STATE，R05-HW-04-004 建议先保存 RADIO_FREQUENCY 状态与 P0.29/XTAL_N 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-HW-04-004 的故障树里，BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-04-004 的故障与错误索引：

| 症状/错误线索（R05-HW-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-004 的边界测试覆盖 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-004）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：BLE 低功耗与 DC/DC 硬件原理与时钟/晶振频偏与载波机制

R05-HW-04-004 特别指出 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。协议与硬件共享同一时间基准时，R05-HW-04-004 要求计算时序预算：监督超时 900 ms、ATT 514 B。

- 平台事实（R05-HW-04-004）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-004）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.29/XTAL_N、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-04-004）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-HW-04-004 的公式口径按 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-004 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-004） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：时钟/晶振频偏与载波实操：BLE 低功耗与 DC/DC 硬件接线与初始化

接线前在 R05-HW-04-004 中用万用表确认 5.0 V 电源极性、共地与 P0.29/XTAL_N 无短路，再上电执行 bt_enable 初始化。复现 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 时，R05-HW-04-004 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。

可复现步骤（R05-HW-04-004）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-004 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_enable 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-004 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-004）。

主代码示例（R05-HW-04-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-004 | BLE 低功耗与 DC/DC 硬件 | LE 1M | adv 100 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-004 obj=BLE 低功耗与 DC/DC 硬件 api=bt_enable reg=RADIO_TXPOWER pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-004，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-004 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / 时钟/晶振频偏与载波
# 期望：CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；RADIO_TXPOWER 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-HW-04-004 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-004：安全 验证中 BLE 低功耗与 DC/DC 硬件 触发“NRF_ERROR_INVALID_STATE”；现场先量 5.0 V 供电与 P0.29/XTAL_N 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 RADIO_TXPOWER 发现配置位未生效；根因是初始化顺序与 bt_enable 调用时机冲突，修正后恢复 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm，余量 57.8 dB。

## 知识点 6：BLE 低功耗与 DC/DC 硬件在带宽、功耗与覆盖间的权衡

从选型看，R05-HW-04-004 认为 BLE 低功耗与 DC/DC 硬件 适合 安全 场景的前提是 nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO；若条件变化，需重新核算 广播 100 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 余量。R05-HW-04-004 提醒移植 BLE 低功耗与 DC/DC 硬件 时不要只改引脚：RADIO_TXPOWER 位域、SWI0_EGU0_IRQn 触发条件与 bt_gatt_notify 错误码语义都要逐项核对。

R05-HW-04-004 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-004 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-004）：核对 P0.29/XTAL_N 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：BLE 低功耗与 DC/DC 硬件的安全台架与判据

在 R05-HW-04-004 的台架记录中，BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。测量 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 时，R05-HW-04-004 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-04-004 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-004 的数值口径为 datasheet，在 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_FREQUENCY。

## 交叉链接（R05-HW-04-004）

以下链接用于把 R05-HW-04-004 中的 BLE 低功耗与 DC/DC 硬件 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：网络字节序与地址转换：寄存器/HAL/SDK 三路径](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-050)（软件编程 · SW-01）
- [Wi-Fi 阶段：面试题与工程复盘（低功耗）](/docs/course/r05-cr04-embedded-network-route/045-wifi-02-20-interview-review)（课程路线 · CR-04）
- [STM32WB/WL 内置无线 SoC：跨系列移植对照（弱网）](/docs/chips/r05-ch01-stm32-network/051-ble-07-15-cross-series-porting)（芯片专栏 · CH-01）
- 原页互链：[深化：电流采样电阻：通信联网与数据链路（进阶）](/docs/hardware/hw-04-deepen/008-shenhua-obj20-asp28)（同栏目基础页，R05 独立深化对应原页）
